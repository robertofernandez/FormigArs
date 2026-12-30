"""Render the restricted Markdown roadmap to standalone HTML (stdlib only)."""
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs/roadmap/roadmap.md"
DEST = ROOT / "docs/roadmap/index.html"

STYLE = """
:root{color-scheme:light;--ink:#22352f;--accent:#276d5a;--muted:#65756e;
--line:#dce6e1;--paper:#f4f7f4}
*{box-sizing:border-box}body{font:16px/1.65 system-ui,sans-serif;margin:0;
background:var(--paper);color:var(--ink)}main{max-width:1040px;margin:auto;padding:40px 24px 70px}
h1{font-size:clamp(2rem,6vw,3.2rem);letter-spacing:-.05em;line-height:1.1}
h2{font-size:1.35rem;line-height:1.3;border-top:1px solid var(--line);padding-top:1.2em;margin-top:2em}
p,li{max-width:85ch}li{margin:.4em 0}li:last-child{color:var(--accent)}
table{border-collapse:collapse;width:100%;background:white;border:1px solid var(--line)}
th,td{text-align:left;padding:.65em .8em;border-bottom:1px solid var(--line);vertical-align:top}
th{background:#e0ede6;color:#214b3a}td:first-child{font-weight:700;color:var(--accent)}
.table-wrap{overflow:auto}a{color:var(--accent)}footer{margin-top:3em;font-size:.9em;color:var(--muted)}
@media(max-width:640px){main{padding:22px 14px}th,td{padding:.5em}.table-wrap{font-size:.85rem}}
@media print{body{background:white}main{padding:0}h2{break-after:avoid}table{break-inside:avoid}}
"""


def render(lines: list[str]) -> str:
    """Supports headings, paragraphs, bullet lists, and simple pipe tables."""
    result = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if re.match(r"^#{1,6} ", line):
            prefix, title = line.split(" ", 1)
            level = len(prefix)
            result.append(f"<h{level}>{escape(title)}</h{level}>")
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [cell.strip() for cell in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                    rows.append(cells)
                i += 1
            result.append('<div class="table-wrap"><table><thead><tr>')
            result.extend(f"<th>{escape(cell)}</th>" for cell in rows[0])
            result.append("</tr></thead><tbody>")
            for row in rows[1:]:
                result.append("<tr>" + "".join(f"<td>{escape(cell)}</td>" for cell in row) + "</tr>")
            result.append("</tbody></table></div>")
            continue
        elif line.startswith("- "):
            result.append("<ul>")
            while i < len(lines) and lines[i].strip().startswith("- "):
                result.append(f"<li>{escape(lines[i].strip()[2:])}</li>")
                i += 1
            result.append("</ul>")
            continue
        else:
            result.append(f"<p>{escape(line)}</p>")
        i += 1
    return "\n".join(result)


def main() -> None:
    content = render(SOURCE.read_text(encoding="utf-8").splitlines())
    DEST.write_text(
        '<!doctype html>\n<html lang="es"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>FormigArs · Roadmap</title><style>' + STYLE +
        '</style></head><body><main>' + content +
        '<footer>Fuente: <a href="roadmap.md">roadmap.md</a>. '
        'Regenerar con python tools/render_roadmap.py desde la raíz del repositorio.'
        '</footer></main></body></html>\n',
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
