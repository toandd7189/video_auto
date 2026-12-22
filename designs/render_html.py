"""Rebuild the HTML version of the standard workflow and implementation options."""

from pathlib import Path
import re

import markdown


root = Path(__file__).parent
source = root / "quy-trinh-video-tu-dong-3-phuong-an.md"
target = root / "quy-trinh-video-tu-dong-3-phuong-an.html"
old = target.read_text(encoding="utf-8")
style = re.search(r"<style>.*?</style>", old, flags=re.S).group()

md = markdown.Markdown(
    extensions=["tables", "fenced_code", "toc"],
    extension_configs={"toc": {"permalink": True, "toc_depth": "1-3"}},
)
body = md.convert(source.read_text(encoding="utf-8"))
body = re.sub(r"(<table>.*?</table>)", r'<div class="table-wrap">\1</div>', body, flags=re.S)

page = f'''<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light">
  <title>Quy trình chuẩn tự động hóa video và năm phương án</title>
  {style}
</head>
<body>
  <div class="layout">
    <aside class="sidebar" aria-label="Mục lục"><h2>Mục lục</h2>{md.toc}</aside>
    <main id="top">{body}</main>
  </div>
</body>
</html>
'''
target.write_text(page, encoding="utf-8")
