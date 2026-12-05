"""研究亮點示意圖產生器：依 pages.json highlights[].figure_spec 產生 640×360 的流程示意圖（SVG）。
設計原則：大字（≥15px）、色盲友善（Okabe-Ito）、步驟用編號與箭頭表示順序，不只靠顏色。"""
from html import escape

ACCENT = {"biomed": "#0072B2", "ecology": "#B06A00"}
GROUP_NAME = {"biomed": "生醫組", "ecology": "生態組"}


def _w(ch):
    return 1.0 if ord(ch) > 0x2E80 else 0.56


def wrap(text, max_em, max_lines=2):
    lines, cur, cw = [], "", 0.0
    tokens = []
    for part in text.split(" "):
        if any(ord(c) > 0x2E80 for c in part):
            tokens += list(part) + [" "]
        else:
            tokens += [part, " "]
    split = []
    for t in tokens:  # 超長英文字拆開
        if sum(_w(c) for c in t) > max_em and not any(ord(c) > 0x2E80 for c in t):
            split += list(t)
        else:
            split.append(t)
    for t in split:
        tw = sum(_w(c) for c in t)
        if t == " " and not cur:
            continue
        if cw + tw > max_em and cur:
            lines.append(cur.rstrip())
            cur, cw = ("" if t == " " else t), (0 if t == " " else tw)
        else:
            cur += t
            cw += tw
    if cur.strip():
        lines.append(cur.rstrip())
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1][:-1] + "…"
    return lines


def svg(spec, group):
    acc = ACCENT.get(group, "#1f4d3a")
    steps = spec["steps"]
    n = len(steps)
    gap = 26
    bw = (600 - gap * (n - 1)) / n
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360" role="img" '
           f'font-family="\'Noto Sans TC\',\'PingFang TC\',\'Microsoft JhengHei\',sans-serif">',
           '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
           '<path d="M0 0L10 5L0 10z" fill="#1d2320"/></marker></defs>',
           '<rect width="640" height="360" fill="#fbfaf6"/>',
           f'<rect x="0" y="0" width="640" height="8" fill="{acc}"/>',
           f'<text x="24" y="48" font-size="23" font-weight="700" fill="#1d2320">{escape(spec["title"])}</text>',
           f'<rect x="{640-24-74}" y="24" width="74" height="30" rx="15" fill="#fff" stroke="{acc}" stroke-width="2"/>',
           f'<text x="{640-24-37}" y="45" font-size="15" font-weight="700" text-anchor="middle" fill="{acc}">{GROUP_NAME.get(group,"")}</text>']
    top, bh = 92, 150
    em_sub = (bw - 16) / 15
    for i, (label, sub) in enumerate(steps):
        x = 20 + i * (bw + gap)
        out.append(f'<rect x="{x:.1f}" y="{top}" width="{bw:.1f}" height="{bh}" rx="14" fill="#fff" stroke="#1d2320" stroke-width="2"/>')
        out.append(f'<circle cx="{x+22:.1f}" cy="{top+22}" r="14" fill="{acc}"/>'
                   f'<text x="{x+22:.1f}" y="{top+28}" font-size="16" font-weight="700" text-anchor="middle" fill="#fff">{i+1}</text>')
        fs = 19 if sum(_w(c) for c in label) * 19 <= bw - 14 or n < 4 else 16
        lines = wrap(label, (bw - 14) / fs)
        ly = top + (70 if len(lines) == 1 else 58)
        for j, line in enumerate(lines):
            out.append(f'<text x="{x+bw/2:.1f}" y="{ly + j*(fs+5)}" font-size="{fs}" font-weight="700" text-anchor="middle" fill="#1d2320">{escape(line)}</text>')
        sy = top + 118
        for j, line in enumerate(wrap(sub, em_sub)):
            out.append(f'<text x="{x+bw/2:.1f}" y="{sy + j*19}" font-size="15" text-anchor="middle" fill="#52605a">{escape(line)}</text>')
        if i < n - 1:
            out.append(f'<line x1="{x+bw+3:.1f}" y1="{top+bh/2}" x2="{x+bw+gap-3:.1f}" y2="{top+bh/2}" stroke="#1d2320" stroke-width="3" marker-end="url(#a)"/>')
    fy = 270
    out.append(f'<rect x="20" y="{fy}" width="600" height="68" rx="14" fill="#fff" stroke="{acc}" stroke-width="3" stroke-dasharray="8 5"/>')
    out.append(f'<text x="40" y="{fy+42}" font-size="17" font-weight="700" fill="{acc}">發現</text>')
    for j, line in enumerate(wrap(spec["finding"], 28, 2)):
        out.append(f'<text x="92" y="{fy+ (42 if len(wrap(spec["finding"],28,2))==1 else 30+j*24)}" font-size="18" font-weight="700" fill="#1d2320">{escape(line)}</text>')
    out.append("</svg>")
    return "\n".join(out)
