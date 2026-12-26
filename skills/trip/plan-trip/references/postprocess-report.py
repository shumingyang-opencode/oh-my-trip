#!/usr/bin/env python3
"""Post-process archify chapter pages to enforce oh-my-trip report rules.

Archify's candidate formats have no fields to lock theme/style, hide its
toolbar/export controls, or inject a custom chapter header, so generated
pages are normalized here after `finalize`:

- force light theme (native pages: data-theme="light"; clear saved
  archify theme/style prefs; click the explainer's light choice if present)
- hide archify theme/style/export controls (dynamic/present controls stay)
- inject a fixed, small, hideable chapter bar (same template on every page)
  with chapter links and current-chapter highlight
- rename Semantic Lens kinds in the embedded i18n catalog to the legend
  labels rendered in that same file (lens otherwise shows archify's
  system-role words: 前端/後端/資料庫/雲端服務/外部系統)

Usage:
    python3 postprocess-report.py <report-dir> --title "東京 2/1-2/6"

<report-dir> contains chapter pages: index.html, day-<N>.html,
budget.html, todos.html, appendix.html (whichever exist).
Idempotent: re-running replaces the previously injected block.
"""

import argparse
import json
import re
import sys
from pathlib import Path

# Archify's Semantic Lens ("透鏡") labels node kinds from its bundled i18n
# catalog (前端/後端/資料庫/雲端服務/外部系統…), ignoring the diagram's own
# legend labels. Patch the embedded catalog per file from the legend pairs
# actually rendered in that file (data-legend-semantic-kind/label), so the
# lens shows the same domain words as the legend. The explainer board
# legend emits one artifact label meaning "clickable page"; show it as the
# domain concept it groups (the daily pages).
LENS_LABEL_FIXES = {
    "頁面（可點選進入）": "每日行程",
}

CHAPTER_LABELS = [
    ("index", "總覽"),
    ("lodging", "住宿"),
    ("budget", "預算"),
    ("todos", "待辦"),
    ("appendix", "附錄"),
]

CSS = """
/* trip-bar:start */
#trip-bar{position:fixed;top:0;left:0;right:0;height:44px;z-index:2147483000;background:#fffdf8;border-bottom:1px solid #e4ddcc;display:flex;align-items:center;gap:14px;padding:0 12px;font-family:Georgia,"Noto Serif TC","Songti TC",serif;color:#2b2620;box-shadow:0 1px 8px rgba(60,50,20,.08);transition:transform .25s ease}
#trip-bar.collapsed{transform:translateY(-105%)}
#trip-bar .tb-title{font-weight:700;font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#trip-bar nav{display:flex;gap:4px;align-items:center;overflow-x:auto;white-space:nowrap}
#trip-bar nav a{color:#5a5142;text-decoration:none;font-size:13px;padding:4px 8px;border-radius:999px}
#trip-bar nav a:hover{background:#f1ebdb}
#trip-bar nav a.current{background:#2b2620;color:#fffdf8}
#trip-bar .tb-hide{margin-left:auto;font-size:12px;border:1px solid #d8cfb8;background:#fffdf8;color:#5a5142;border-radius:999px;padding:3px 10px;cursor:pointer;white-space:nowrap}
#trip-bar-show{position:fixed;top:0;left:50%;transform:translateX(-50%);z-index:2147482999;background:#fffdf8;border:1px solid #d8cfb8;border-top:none;border-radius:0 0 10px 10px;font-size:11px;color:#5a5142;padding:2px 12px;cursor:pointer}
html[data-archify-artifact] body{padding-top:44px}
.toolbar{top:52px!important}
.theme-controls,.tool-menu.style-menu,.tool-menu.export-menu,#btn-theme,#btn-preset,.preset-wrap,#btn-export,.export-wrap{display:none!important}
/* trip-bar:end */
""".strip()

JS = """
<!-- trip-bar:start -->
<script>
(function(){
  try{localStorage.removeItem('archify-theme');localStorage.removeItem('archify-explainer-style');}catch(e){}
  function forceLight(){
    var root=document.documentElement;
    var light=document.querySelector('[data-theme-choice="light"]');
    if(light){try{light.click();}catch(e){}}
    var btn=document.getElementById('btn-theme');
    var isDark=root.getAttribute('data-theme')==='dark' || (btn && /深色/.test(btn.textContent||''));
    if(btn && isDark){try{btn.click();}catch(e){}}
    if(root.getAttribute('data-theme')==='dark'){root.setAttribute('data-theme','light');}
  }
  forceLight();
  setTimeout(forceLight,300);
  setTimeout(forceLight,1000);
  var bar=document.getElementById('trip-bar');
  var show=document.getElementById('trip-bar-show');
  var hide=document.getElementById('trip-bar-hide');
  if(bar&&show&&hide){
    hide.addEventListener('click',function(){bar.classList.add('collapsed');show.hidden=false;});
    show.addEventListener('click',function(){bar.classList.remove('collapsed');show.hidden=true;});
  }
})();
</script>
<!-- trip-bar:end -->
""".strip()


def chapter_of(filename: str):
    stem = filename[:-5] if filename.endswith(".html") else filename
    if stem == "index":
        return ("總覽", "index.html")
    m = re.fullmatch(r"day-(\d+)", stem)
    if m:
        return (f"Day {int(m.group(1))}", filename)
    for key, label in CHAPTER_LABELS:
        if stem == key:
            return (label, filename)
    return (stem, filename)


def chapter_sort_key(fname: str) -> tuple:
    if fname == "index.html":
        return (0, 0)
    m = re.fullmatch(r"day-(\d+)\.html", fname)
    if m:
        return (1, int(m.group(1)))
    return ({"lodging.html": 2, "budget.html": 3, "todos.html": 4, "appendix.html": 5}.get(fname, 9), 0)


def build_header(title: str, current_file: str, existing_files: list[str]) -> str:
    links = []
    for fname in sorted(existing_files, key=chapter_sort_key):
        label, _ = chapter_of(fname)
        cur = ' class="current" aria-current="page"' if fname == current_file else ""
        links.append(f'<a href="{fname}"{cur}>{label}</a>')
    # prev/next day links for day pages
    m = re.fullmatch(r"day-(\d+)\.html", current_file)
    extra = ""
    if m:
        n = int(m.group(1))
        prev_f, next_f = f"day-{n-1}.html", f"day-{n+1}.html"
        parts = []
        if prev_f in existing_files:
            parts.append(f'<a href="{prev_f}">← Day {n-1}</a>')
        if next_f in existing_files:
            parts.append(f'<a href="{next_f}">Day {n+1} →</a>')
        if parts:
            extra = '<span style="opacity:.35">｜</span>' + "".join(parts)
    return (
        "<!-- trip-bar:start -->"
        f'<div id="trip-bar" role="banner"><span class="tb-title">{title}</span>'
        f'<nav aria-label="章節">{"".join(links)}{extra}</nav>'
        '<button id="trip-bar-hide" type="button" class="tb-hide" aria-label="隱藏標題列">隱藏</button></div>'
        '<button id="trip-bar-show" type="button" hidden aria-label="顯示標題列">標題列</button>'
        "<!-- trip-bar:end -->"
    )


def patch_lens_labels(html: str) -> str:
    """Rename Semantic Lens kind labels to the diagram's legend labels."""
    pairs = {}
    for kind, label in re.findall(
        r'data-legend-semantic-kind="([^"]+)"[^>]*data-legend-label="([^"]+)"', html
    ):
        pairs[kind] = LENS_LABEL_FIXES.get(label, label)
    if not pairs:
        return html

    def repl(m: re.Match) -> str:
        raw = m.group(2)
        try:
            data = json.loads(raw)
        except Exception:
            return m.group(0)
        messages = data.get("messages")
        if not isinstance(messages, dict):
            return m.group(0)
        for kind, label in pairs.items():
            messages[f"viewer.kind.{kind}"] = label
        if "viewer.lens.title" in messages:
            messages["viewer.lens.title"] = "比較行程角色"
        if "viewer.lens.instruction" in messages:
            messages["viewer.lens.instruction"] = messages[
                "viewer.lens.instruction"
            ].replace("流量", "動線")
        dumped = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        return f'{m.group(1)}{dumped}</script>'

    html = re.sub(
        r'(<script id="archify-i18n-data" type="application/json">)(.*?)</script>',
        repl,
        html,
        count=1,
        flags=re.S,
    )
    # The lens dialog title/instruction are also server-rendered as static
    # markup, which the viewer does not refresh from the catalog on open.
    html = html.replace("比較系統角色", "比較行程角色")
    html = html.replace("它實際的流量", "它實際的動線")
    return html


def process(path: Path, title: str, existing_files: list[str]) -> str:
    html = path.read_text(encoding="utf-8", errors="ignore")
    orig = html
    html = patch_lens_labels(html)

    # Idempotent: strip previously injected blocks.
    html = re.sub(r"<!-- trip-bar:start -->.*?<!-- trip-bar:end -->", "", html, flags=re.S)
    html = re.sub(r"/\* trip-bar:start \*/.*?/\* trip-bar:end \*/", "", html, flags=re.S)

    # Force light on native viewer pages.
    html = html.replace('data-theme="dark"', 'data-theme="light"', 1)

    header = build_header(title, path.name, existing_files)
    style_block = f"<style>\n{CSS}\n</style>"
    if "</head>" in html:
        html = html.replace("</head>", style_block + "</head>", 1)
    else:
        html = style_block + html

    if "<body" in html:
        html = re.sub(r"(<body[^>]*>)", r"\1" + header, html, count=1)
    else:
        html = header + html

    if "</body>" in html:
        html = html.replace("</body>", JS + "</body>", 1)
    else:
        html += JS

    if html != orig:
        path.write_text(html, encoding="utf-8")
        return "updated"
    return "unchanged"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("report_dir", help="directory containing chapter .html pages")
    ap.add_argument("--title", required=True, help="short trip title shown in the fixed bar")
    args = ap.parse_args()

    report_dir = Path(args.report_dir)
    if not report_dir.is_dir():
        print(f"error: not a directory: {report_dir}", file=sys.stderr)
        return 1

    chapter_files = sorted(
        p.name
        for p in report_dir.glob("*.html")
        if p.name == "index.html"
        or p.name in ("lodging.html", "budget.html", "todos.html", "appendix.html")
        or re.fullmatch(r"day-\d+\.html", p.name)
    )
    if not chapter_files:
        print(f"error: no chapter pages found in {report_dir}", file=sys.stderr)
        return 1

    for fname in chapter_files:
        print(f"{fname}: {process(report_dir / fname, args.title, chapter_files)}")
    print(f"done: {len(chapter_files)} chapter page(s) in {report_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
