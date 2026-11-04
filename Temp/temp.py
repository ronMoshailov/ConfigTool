import subprocess

def draw_flow(transitions: list[dict], out_path: str = "flow.png"):
    lines = ['digraph flow {', '  rankdir=LR;',
             '  node [shape=circle, color="#1a8a1a", penwidth=2, fontname="Arial Bold"];']

    for t in transitions:
        lines.append(f'  "{t["from"]}" -> "{t["to"]}" [label="{t["length"]}"];')

    lines.append('}')
    subprocess.run(["dot", "-Tpng", "-o", out_path], input="\n".join(lines).encode(), check=True)


