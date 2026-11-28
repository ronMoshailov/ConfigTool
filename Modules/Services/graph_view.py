"""
Draws a directed graph (image_in -> image_out) in a PyQt6 window.
Layout is top-down: the root node is at the top, the nodes it leads to are
one row below, their targets one row below that, and so on.
Edges that go back to the root are not drawn; the source node gets a small
orange badge with the root's name instead.

Usage inside your class:
    from graph_view import GraphWindow

    def show_flow(self):
        data = self.get_model_data()
        self.flow_window = GraphWindow(data, title="Flow")   # root defaults to "A" / first name
        self.flow_window.show()

Controls:
    - Mouse wheel: zoom
    - Drag on empty background: pan
    - Drag a node: move it (edges follow)
"""
import math
from collections import defaultdict, deque

from PyQt6.QtCore import QPointF, Qt
from PyQt6.QtGui import QBrush, QColor, QFont, QPainter, QPainterPath, QPen, QPolygonF
from PyQt6.QtWidgets import (QGraphicsEllipseItem, QGraphicsItem, QGraphicsPathItem,
                             QGraphicsPolygonItem, QGraphicsScene,
                             QGraphicsSimpleTextItem, QGraphicsView, QMainWindow)

NODE_R = 30         # node radius
H_GAP = 130         # horizontal distance between nodes in a row
V_GAP = 150         # vertical distance between rows
ZIGZAG = 0.4        # in a row with edges inside it, every 2nd node is shifted down by this * V_GAP
PARALLEL = 8        # distance between two straight edges on the same pair (A->B and B->A)
ARROW = 12          # arrow head size

NODE_FILL = QColor("#4a90d9")
NODE_BORDER = QColor("#1f4e79")
EDGE_COLOR = QColor("#555555")
RETURN_COLOR = QColor("#e67e22")   # badge colour for "returns to root"
BADGE_R = 11


# ---------- helpers ----------

def _unit(p: QPointF) -> QPointF:
    length = math.hypot(p.x(), p.y()) or 1.0
    return QPointF(p.x() / length, p.y() / length)


def _perp(p: QPointF) -> QPointF:
    return QPointF(-p.y(), p.x())


def _as_list(data) -> list[dict]:
    # accepts a list of dicts or a dict like {0: {...}, 1: {...}}
    return list(data.values()) if isinstance(data, dict) else list(data)


def _layers(edges: list[tuple[str, str]], names: list[str], root: str) -> list[list[str]]:
    """BFS from root: row 0 = root, row 1 = what root leads to, etc.
    Nodes not reachable from root start new BFS runs in the rows below."""
    out = defaultdict(list)
    for u, v in edges:
        if v not in out[u]:
            out[u].append(v)

    level: dict[str, int] = {}
    start_level = 0
    for start in [root] + [n for n in names if n != root]:
        if start in level:
            continue
        level[start] = start_level
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for v in sorted(out[u]):
                if v not in level:
                    level[v] = level[u] + 1
                    queue.append(v)
        start_level = max(level.values()) + 1

    rows: list[list[str]] = [[] for _ in range(max(level.values()) + 1)]
    for n in names:
        rows[level[n]].append(n)

    # order each row by the average position of its parents in the row above (fewer crossings)
    incoming = defaultdict(list)
    for u, v in edges:
        incoming[v].append(u)
    for i in range(1, len(rows)):
        above = {n: k for k, n in enumerate(rows[i - 1])}

        def key(n):
            parents = [above[p] for p in incoming[n] if p in above]
            return (sum(parents) / len(parents) if parents else len(above), n)

        rows[i].sort(key=key)
    return rows


# ---------- graphics items ----------

class Node(QGraphicsEllipseItem):
    def __init__(self, name: str, pos: QPointF):
        super().__init__(-NODE_R, -NODE_R, 2 * NODE_R, 2 * NODE_R)
        self.name = name
        self.edges: list["Edge"] = []
        self.setPos(pos)
        self.setBrush(QBrush(NODE_FILL))
        self.setPen(QPen(NODE_BORDER, 2))
        self.setZValue(2)
        self.setFlags(QGraphicsItem.GraphicsItemFlag.ItemIsMovable
                      | QGraphicsItem.GraphicsItemFlag.ItemSendsGeometryChanges)
        self.setCursor(Qt.CursorShape.OpenHandCursor)

        label = QGraphicsSimpleTextItem(name, self)
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        label.setFont(font)
        label.setBrush(QBrush(Qt.GlobalColor.white))
        r = label.boundingRect()
        label.setPos(-r.width() / 2, -r.height() / 2)

    def add_return_badge(self, root: str):
        """Small orange circle on the node's top-right: 'this node returns to <root>'."""
        r = BADGE_R
        badge = QGraphicsEllipseItem(-r, -r, 2 * r, 2 * r, self)
        badge.setPos(NODE_R * 0.75, -NODE_R * 0.75)
        badge.setBrush(QBrush(RETURN_COLOR))
        badge.setPen(QPen(Qt.GlobalColor.white, 1.5))
        text = QGraphicsSimpleTextItem(root, badge)
        font = QFont()
        font.setPointSize(8)
        font.setBold(True)
        text.setFont(font)
        text.setBrush(QBrush(Qt.GlobalColor.white))
        tr = text.boundingRect()
        text.setPos(-tr.width() / 2, -tr.height() / 2)

    def itemChange(self, change, value):
        if change == QGraphicsItem.GraphicsItemChange.ItemPositionHasChanged:
            for edge in self.edges:
                edge.update_path()
        return super().itemChange(change, value)


class Edge(QGraphicsPathItem):
    def __init__(self, src: Node, dst: Node, offset: float):
        super().__init__()
        self.src, self.dst, self.offset = src, dst, offset
        self.setZValue(1)
        self.setPen(QPen(EDGE_COLOR, 2))

        self.arrow = QGraphicsPolygonItem(self)
        self.arrow.setBrush(QBrush(EDGE_COLOR))
        self.arrow.setPen(QPen(EDGE_COLOR, 1))

        src.edges.append(self)
        if dst is not src:
            dst.edges.append(self)
        self.update_path()

    def update_path(self):
        p1, p2 = self.src.pos(), self.dst.pos()
        path = QPainterPath()

        if self.src is self.dst:
            # a node pointing to itself cannot be a straight line: small loop above it
            k = 1 + self.offset / PARALLEL * 0.3
            start = p1 + QPointF(-NODE_R * 0.6, -NODE_R * 0.8)
            end = p1 + QPointF(NODE_R * 0.6, -NODE_R * 0.8)
            c1 = p1 + QPointF(-NODE_R * 1.5 * k, -NODE_R * 3 * k)
            c2 = p1 + QPointF(NODE_R * 1.5 * k, -NODE_R * 3 * k)
            path.moveTo(start)
            path.cubicTo(c1, c2, end)
            d = _unit(end - c2)
        else:
            # straight line, shifted sideways when the pair has more than one edge
            d = _unit(p2 - p1)
            shift = _perp(d) * self.offset
            along = math.sqrt(max(NODE_R ** 2 - self.offset ** 2, 0))
            start = p1 + shift + d * along
            end = p2 + shift - d * along
            path.moveTo(start)
            path.lineTo(end)

        self.setPath(path)

        base = end - d * ARROW
        side = _perp(d) * (ARROW / 2)
        self.arrow.setPolygon(QPolygonF([end, base + side, base - side]))


# ---------- view / window ----------

class GraphView(QGraphicsView):
    def __init__(self, scene: QGraphicsScene):
        super().__init__(scene)
        self.setRenderHint(QPainter.RenderHint.Antialiasing)
        self.setDragMode(QGraphicsView.DragMode.ScrollHandDrag)
        self.setTransformationAnchor(QGraphicsView.ViewportAnchor.AnchorUnderMouse)

    def wheelEvent(self, event):
        factor = 1.15 if event.angleDelta().y() > 0 else 1 / 1.15
        self.scale(factor, factor)


def build_scene(data, root: str | None = None) -> QGraphicsScene:
    items = _as_list(data)
    scene = QGraphicsScene()
    if not items:
        return scene

    all_edges = [(d["image_in"], d["image_out"]) for d in items]
    names = sorted({n for e in all_edges for n in e})
    if root not in names:
        root = "A" if "A" in names else names[0]

    # edges back to the root are not drawn; their source node gets a badge instead
    returns_to_root = {u for u, v in all_edges if v == root}
    edges = [(u, v) for u, v in all_edges if v != root]

    rows = _layers(edges, names, root)
    row_of = {n: i for i, row in enumerate(rows) for n in row}
    has_inner_edges = {row_of[u] for u, v in edges if u != v and row_of[u] == row_of[v]}

    # place nodes: rows top-down, each row centred
    nodes: dict[str, Node] = {}
    for i, row in enumerate(rows):
        width = (len(row) - 1) * H_GAP
        for k, name in enumerate(row):
            x = -width / 2 + k * H_GAP
            y = i * V_GAP
            if i in has_inner_edges and k % 2 == 1:
                y += ZIGZAG * V_GAP      # so a line between two nodes of the row doesn't cross the one between them
            nodes[name] = Node(name, QPointF(x, y))
            if name in returns_to_root:
                nodes[name].add_return_badge(root)
            scene.addItem(nodes[name])

    # legend at the top-left
    if returns_to_root:
        widest = max(len(r) for r in rows)
        legend_x = -(widest - 1) * H_GAP / 2 - NODE_R - 40
        dot = QGraphicsEllipseItem(-BADGE_R, -BADGE_R, 2 * BADGE_R, 2 * BADGE_R)
        dot.setBrush(QBrush(RETURN_COLOR))
        dot.setPen(QPen(Qt.PenStyle.NoPen))
        dot.setPos(legend_x, -V_GAP / 2)
        scene.addItem(dot)
        caption = QGraphicsSimpleTextItem(f"= חוזר ל-{root}")
        caption.setPos(legend_x + BADGE_R + 6, -V_GAP / 2 - caption.boundingRect().height() / 2)
        scene.addItem(caption)

    # edges: when a pair has several edges (A->B and B->A, or duplicates) they become parallel lines
    groups: dict[tuple, int] = defaultdict(int)
    for u, v in edges:
        groups[(u, v)] += 1
    seen: dict[tuple, int] = defaultdict(int)
    for u, v in edges:
        i = seen[(u, v)]
        seen[(u, v)] += 1
        if u == v:
            offset = PARALLEL * i
        elif (v, u) in groups:
            offset = PARALLEL * (i + 0.5)      # reverse edge gets the mirrored side
        else:
            offset = PARALLEL * (i - (groups[(u, v)] - 1) / 2)
        scene.addItem(Edge(nodes[u], nodes[v], offset))

    return scene


class GraphWindow(QMainWindow):
    def __init__(self, data, title: str = "Flow", root: str | None = None):
        super().__init__()
        self.setWindowTitle(title)
        self.scene = build_scene(data, root)
        self.view = GraphView(self.scene)
        self.setCentralWidget(self.view)
        self.resize(900, 700)