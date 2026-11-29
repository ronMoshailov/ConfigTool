"""
Draws the data as a top-down tree in a PyQt6 window.
Each item is an edge from image_out to image_in.

The graph is unfolded from the root: every time a node is reached it gets its
own copy, so arrows only go forward (down) and never back.
  - An edge back to the root adds a root node at the end of that branch
    (a leaf - it is not expanded again).
  - If a node leads to a node that is already on the current path (a loop),
    that node is drawn once more as a dashed leaf and not expanded again.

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
from collections import defaultdict
from dataclasses import dataclass, field

from PyQt6.QtCore import QPointF, Qt
from PyQt6.QtGui import QBrush, QColor, QFont, QPainter, QPainterPath, QPen, QPolygonF
from PyQt6.QtWidgets import (QGraphicsEllipseItem, QGraphicsItem, QGraphicsPathItem,
                             QGraphicsPolygonItem, QGraphicsScene,
                             QGraphicsSimpleTextItem, QGraphicsView, QMainWindow)

NODE_R = 30          # node radius
H_GAP = 90           # horizontal distance between neighbouring leaves
V_GAP = 120          # vertical distance between levels
ARROW = 12           # arrow head size
BADGE_R = 11         # radius of the circle in the legend
MAX_NODES = 3000     # safety limit: stop unfolding very large graphs

NODE_BORDER = QColor("#1f4e79")   # legend only
REPEAT_FILL = QColor("#e0e0e0")   # legend only
EDGE_COLOR = QColor("#555555")
MAX_COLORS = 30


def _palette(n: int = MAX_COLORS) -> list[QColor]:
    """n clearly different colours. Hues are spread around the wheel and visited in a
    jumping order (step 11 of 30) so neighbours in the list are far apart; brightness alternates."""
    colors = []
    for i in range(n):
        hue = int(((i * 11) % n) * 360 / n)
        sat = 170 if i % 3 else 120
        val = 225 if i % 2 == 0 else 165
        colors.append(QColor.fromHsv(hue, sat, val))
    return colors


def _text_color(fill: QColor) -> QColor:
    luminance = 0.299 * fill.red() + 0.587 * fill.green() + 0.114 * fill.blue()
    return QColor("#111111") if luminance > 150 else QColor(Qt.GlobalColor.white)


# ---------- tree building ----------

@dataclass
class TreeNode:
    name: str
    repeat: bool = False           # already on the path above it -> not expanded
    children: list["TreeNode"] = field(default_factory=list)
    x: float = 0.0
    y: float = 0.0


def _as_list(data) -> list[dict]:
    # accepts a list of dicts or a dict like {0: {...}, 1: {...}}
    return list(data.values()) if isinstance(data, dict) else list(data)


def _build_tree(edges: list[tuple[str, str]], root: str) -> tuple[TreeNode, bool]:
    out = defaultdict(set)
    for u, v in edges:
        out[u].add(v)

    count = 0
    truncated = False

    def expand(name: str, path: set[str]) -> TreeNode:
        nonlocal count, truncated
        count += 1
        node = TreeNode(name)
        for v in sorted(out[name]):
            if count >= MAX_NODES:
                truncated = True
                break
            if v == root:
                # back to the start: drawn as a regular root node at the end of the branch
                count += 1
                node.children.append(TreeNode(v))
            elif v in path:
                count += 1
                node.children.append(TreeNode(v, repeat=True))
            else:
                node.children.append(expand(v, path | {v}))
        return node

    return expand(root, {root}), truncated


def _layout(root: TreeNode):
    """Leaves get consecutive x positions, each parent is centred over its children."""
    next_x = 0.0

    def place(node: TreeNode, depth: int):
        nonlocal next_x
        node.y = depth * V_GAP
        if not node.children:
            node.x = next_x
            next_x += H_GAP
        else:
            for child in node.children:
                place(child, depth + 1)
            node.x = (node.children[0].x + node.children[-1].x) / 2

    place(root, 0)


# ---------- graphics items ----------

def _perp(p: QPointF) -> QPointF:
    return QPointF(-p.y(), p.x())


class Node(QGraphicsEllipseItem):
    def __init__(self, tree_node: TreeNode, color: QColor):
        super().__init__(-NODE_R, -NODE_R, 2 * NODE_R, 2 * NODE_R)
        self.edges: list["Edge"] = []
        self.setPos(QPointF(tree_node.x, tree_node.y))
        self.setZValue(2)
        self.setFlags(QGraphicsItem.GraphicsItemFlag.ItemIsMovable
                      | QGraphicsItem.GraphicsItemFlag.ItemSendsGeometryChanges)
        self.setCursor(Qt.CursorShape.OpenHandCursor)

        if tree_node.repeat:
            # same hue, pale fill, dashed border
            self.setBrush(QBrush(QColor.fromHsv(color.hue(), 55, 245)))
            self.setPen(QPen(color.darker(140), 2, Qt.PenStyle.DashLine))
            text_color = color.darker(170)
        else:
            self.setBrush(QBrush(color))
            self.setPen(QPen(color.darker(160), 2))
            text_color = _text_color(color)

        label = QGraphicsSimpleTextItem(tree_node.name, self)
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        label.setFont(font)
        label.setBrush(QBrush(text_color))
        r = label.boundingRect()
        label.setPos(-r.width() / 2, -r.height() / 2)

    def itemChange(self, change, value):
        if change == QGraphicsItem.GraphicsItemChange.ItemPositionHasChanged:
            for edge in self.edges:
                edge.update_path()
        return super().itemChange(change, value)


class Edge(QGraphicsPathItem):
    def __init__(self, src: Node, dst: Node):
        super().__init__()
        self.src, self.dst = src, dst
        self.setZValue(1)
        self.setPen(QPen(EDGE_COLOR, 2))
        self.arrow = QGraphicsPolygonItem(self)
        self.arrow.setBrush(QBrush(EDGE_COLOR))
        self.arrow.setPen(QPen(EDGE_COLOR, 1))
        src.edges.append(self)
        dst.edges.append(self)
        self.update_path()

    def update_path(self):
        """Right-angle edge shaped like the Hebrew letter 'ר':
        out of the parent's side, horizontally to above the child, then straight down.
        If the child is directly below, it is a single vertical line."""
        p1, p2 = self.src.pos(), self.dst.pos()
        dx, dy = p2.x() - p1.x(), p2.y() - p1.y()
        sy = 1 if dy >= 0 else -1          # normally down; up only if a node was dragged above
        end = QPointF(p2.x(), p2.y() - sy * NODE_R)

        path = QPainterPath()
        if abs(dx) < NODE_R:
            # (almost) directly below: one vertical line
            path.moveTo(QPointF(p2.x(), p1.y() + sy * NODE_R))
            path.lineTo(end)
        else:
            sx = 1 if dx > 0 else -1
            start = QPointF(p1.x() + sx * NODE_R, p1.y())
            corner = QPointF(p2.x(), p1.y())
            path.moveTo(start)
            path.lineTo(corner)
            path.lineTo(end)
        self.setPath(path)

        d = QPointF(0, sy)                 # the last segment is always vertical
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


def _add_legend(scene: QGraphicsScene, has_repeats: bool):
    x = -NODE_R - 60
    y = -V_GAP / 2
    if has_repeats:
        r = BADGE_R
        ring = QGraphicsEllipseItem(-r, -r, 2 * r, 2 * r)
        ring.setBrush(QBrush(REPEAT_FILL))
        ring.setPen(QPen(NODE_BORDER, 1.5, Qt.PenStyle.DashLine))
        ring.setPos(x, y)
        scene.addItem(ring)
        text = QGraphicsSimpleTextItem("= כבר הופיע במסלול (לולאה)")
        text.setPos(x + BADGE_R + 6, y - text.boundingRect().height() / 2)
        scene.addItem(text)


def build_scene(data, root: str | None = None) -> QGraphicsScene:
    items = _as_list(data)
    scene = QGraphicsScene()
    if not items:
        return scene

    # direction: from image_out to image_in
    edges = [(d["image_out"], d["image_in"]) for d in items]
    names = sorted({n for e in edges for n in e})
    if root not in names:
        root = "A" if "A" in names else names[0]

    palette = _palette()
    color_of = {name: palette[i % len(palette)] for i, name in enumerate(names)}

    tree, truncated = _build_tree(edges, root)
    _layout(tree)

    has_repeats = False
    stack = [(tree, None)]
    while stack:
        tree_node, parent_item = stack.pop()
        item = Node(tree_node, color_of[tree_node.name])
        scene.addItem(item)
        has_repeats |= tree_node.repeat
        if parent_item is not None:
            scene.addItem(Edge(parent_item, item))
        for child in tree_node.children:
            stack.append((child, item))

    _add_legend(scene, has_repeats)
    if truncated:
        warn = QGraphicsSimpleTextItem(f"הגרף גדול מדי - הוצגו רק {MAX_NODES} צמתים")
        warn.setBrush(QBrush(QColor("#c0392b")))
        warn.setPos(-NODE_R - 60, -V_GAP / 2 - 30)
        scene.addItem(warn)
    return scene


class GraphWindow(QMainWindow):
    def __init__(self, data, title: str = "Flow", root: str | None = None):
        super().__init__()
        self.setWindowTitle(title)
        self.scene = build_scene(data, root)
        self.view = GraphView(self.scene)
        self.setCentralWidget(self.view)
        self.resize(900, 700)