"""Bangun rencana.html dari Rencana-Liburan-Bali-2-5-Januari-2027.md
Jalankan: python3 build_rencana.py"""
import markdown, re
src = open("Rencana-Liburan-Bali-2-5-Januari-2027.md", encoding="utf-8").read()
title = re.search(r"^# (.+)$", src, re.M).group(1)
body_md = re.sub(r"^# .+\n", "", src, count=1, flags=re.M)
body = markdown.markdown(body_md, extensions=["tables", "sane_lists"])
body = body.replace("<table>", '<div class="tbl"><table>').replace("</table>", "</table></div>")
body = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener noreferrer"', body)
html = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
<meta name="theme-color" content="#13161b" />
<link rel="manifest" href="manifest.webmanifest" />
<link rel="icon" type="image/png" href="icons/icon-192.png" />
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png" />
<meta name="mobile-web-app-capable" content="yes" />
<meta name="apple-mobile-web-app-capable" content="yes" />
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
<title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@700;800&display=swap" rel="stylesheet" />
<script>(function(){{var m="auto";try{{m=localStorage.getItem("bali_theme_v1")||"auto"}}catch(e){{}}var d=m==="auto"?(window.matchMedia&&matchMedia("(prefers-color-scheme: light)").matches?"light":"dark"):m;document.documentElement.dataset.theme=d;}})();</script>
<style>
*{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:#13161b;color:#e8eaed;font:15px/1.65 'Inter',-apple-system,BlinkMacSystemFont,sans-serif}}
.bar{{position:sticky;top:0;z-index:10;display:flex;align-items:center;gap:10px;padding:10px 14px;padding-top:max(10px,env(safe-area-inset-top));background:rgba(19,22,27,.92);backdrop-filter:blur(10px);border-bottom:1px solid #3c4043}}
.back{{display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:0 16px;border-radius:999px;background:#1a73e8;color:#fff;font-weight:700;font-size:13.5px;text-decoration:none}}
.back:active{{background:#1b66c9}}
.bar span{{font-size:12.5px;color:#9aa0a6;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
main{{max-width:860px;margin:0 auto;padding:20px 16px calc(48px + env(safe-area-inset-bottom))}}
h1,h2,h3{{font-family:'Plus Jakarta Sans','Inter',sans-serif;color:#fff;line-height:1.3}}
h1{{font-size:24px;font-weight:800;margin:6px 0 14px}}
h2{{font-size:19px;font-weight:800;margin:34px 0 10px;padding-top:6px;border-top:1px solid #2c2f34}}
h3{{font-size:16px;font-weight:700;margin:24px 0 8px;color:#8ab4f8}}
p,li{{color:#dfe3e8}}
li{{margin:4px 0}}
ul,ol{{padding-left:22px}}
a{{color:#8ab4f8;word-break:break-word}}
strong{{color:#fff}}
code{{background:#282a2e;padding:1px 6px;border-radius:6px;font-size:.92em}}
.tbl{{overflow-x:auto;margin:12px 0;border:1px solid #3c4043;border-radius:14px;-webkit-overflow-scrolling:touch}}
table{{border-collapse:collapse;width:100%;font-size:13.5px;min-width:520px}}
th{{background:#18191c;color:#9aa0a6;text-align:left;font-size:11.5px;text-transform:uppercase;letter-spacing:.04em}}
th,td{{padding:9px 12px;border-bottom:1px solid #2c2f34;vertical-align:top}}
tr:last-child td{{border-bottom:0}}
tbody tr:nth-child(odd){{background:#202124}}
tbody tr:nth-child(even){{background:#282a2e}}
hr{{border:0;border-top:1px solid #2c2f34;margin:24px 0}}
.bottom{{margin-top:36px;text-align:center}}
@media(max-width:600px){{body{{font-size:15.5px}}h1{{font-size:21px}}}}
html[data-theme=light] body{{background:#fff;color:#202124}}
html[data-theme=light] .bar{{background:rgba(255,255,255,.92);border-bottom-color:#dadce0}}
html[data-theme=light] .bar span{{color:#5f6368}}
html[data-theme=light] h1,html[data-theme=light] h2,html[data-theme=light] strong{{color:#202124}}
html[data-theme=light] h2,html[data-theme=light] hr{{border-color:#dadce0}}
html[data-theme=light] h3,html[data-theme=light] a{{color:#1a73e8}}
html[data-theme=light] .back{{color:#fff}}
html[data-theme=light] p,html[data-theme=light] li{{color:#3c4043}}
html[data-theme=light] code{{background:#f1f3f4}}
html[data-theme=light] .tbl{{border-color:#dadce0}}
html[data-theme=light] th{{background:#f1f3f4;color:#5f6368}}
html[data-theme=light] th,html[data-theme=light] td{{border-bottom-color:#e8eaed}}
html[data-theme=light] tbody tr:nth-child(odd){{background:#fff}}
html[data-theme=light] tbody tr:nth-child(even){{background:#f8f9fa}}
</style>
</head>
<body>
<div class="bar"><a class="back" href="index.html">← Kembali ke Peta</a><span>Rencana Liburan Bali</span></div>
<main>
<h1>{title}</h1>
{body}
<div class="bottom"><a class="back" href="index.html">← Kembali ke Peta</a></div>
</main>
<script>if ("serviceWorker" in navigator && location.protocol.startsWith("http")) window.addEventListener("load", () => navigator.serviceWorker.register("sw.js").catch(() => {{}}));</script>
</body>
</html>
"""
open("rencana.html", "w", encoding="utf-8").write(html)
print("rencana.html", len(html))
