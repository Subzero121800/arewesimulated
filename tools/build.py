#!/usr/bin/env python3
"""Stamp the shared header, footer, evidence ledger and sitemap into the site.

    python3 tools/build.py [YYYY-MM-DD]

Every page in site/ keeps its own <head> and content. This script only rewrites
what sits between the markers <!--HDR-->..<!--/HDR--> and <!--FOOT-->..<!--/FOOT-->,
the ledger rows in site/index.html, and site/sitemap.xml. To add a page: create
site/<name>/index.html with both marker pairs, add it to PAGES below, run this.
A page listed here but not yet written is simply left out of the menu.
The optional date becomes <lastmod> for pages whose file changed in this run.
"""
import datetime, pathlib, re, sys

SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
ORIGIN = "https://arewesimulated.com"

# path: menu label, sitemap priority, "on this page" links, ledger row (name, likelihood ratio, reason)
PAGES = {
    "/": dict(label="Test bench", prio="1.0", sub=[("bench-sec", "Bench"), ("detectors", "Detectors"), ("verdict", "Verdict"), ("drake", "Drake Equation"), ("fermi", "Fermi Paradox"), ("bostrom", "Bostrom"), ("record", "Our universe")]),
    "/gravity/": dict(label="Gravity", prio="0.8",
        sub=[("clip", "Paperclip"), ("frames", "Who's winning"), ("ladder", "Force ladder"), ("light", "Gravity isn't weak"), ("tuning", "The tuning dial"), ("answers", "Explanations"), ("verdict", "Verdict")],
        ledger=("Gravity and the hierarchy problem", 1, "A simulator, a multiverse and a deeper theory all predict the same tuned number.")),
    "/light-speed/": dict(label="Light speed", prio="0.8",
        sub=[("clock", "Light clock"), ("cone", "Light cone"), ("tests", "How well it's tested"), ("load", "Lag or geometry"), ("verdict", "Verdict")],
        ledger=("Light speed as a tick rate", 1, "A speed limit and slowed clocks follow from plain geometry; no lag or grain has been seen.")),
    "/holographic-limit/": dict(label="Holographic limit", prio="0.8",
        sub=[("cap", "Storage cap"), ("area", "Area, not volume"), ("fill", "How full is it"), ("claims", "Claims"), ("verdict", "Verdict")],
        ledger=("Holographic storage limit", 1, "A cap on information is what quantum gravity predicts for a real universe too.")),
    "/compute-budget/": dict(label="Compute budget", prio="0.8",
        sub=[("host", "Pick a host"), ("limits", "The limits"), ("cheap", "The cheap route"), ("claims", "Claims"), ("verdict", "Verdict")],
        ledger=("The universe's compute budget", 1, "The cost is knowable, the host's budget is not, so the sum favors neither side.")),
    "/error-codes/": dict(label="Error codes", prio="0.8",
        sub=[("code", "Try a code"), ("hype", "Hype vs result"), ("why", "Why codes appear"), ("verdict", "Verdict")],
        ledger=("Error-correcting codes in physics", 1, "Codes turn up in the math of unconfirmed theories, not in anything measured.")),
    "/fibonacci/": dict(label="Fibonacci", prio="0.8",
        sub=[("grow", "Grow a sunflower"), ("ratio", "The ratio"), ("record", "Real or myth"), ("why", "Why it happens"), ("verdict", "Verdict")],
        ledger=("Fibonacci in living things", 1, "Plain physics finds the same spirals with no code at all.")),
    "/glitches/": dict(label="Glitch reports", prio="0.8",
        sub=[("memory", "Memory test"), ("odds", "Coincidence odds"), ("reports", "The reports"), ("verdict", "Verdict")],
        ledger=("Glitch reports", 1, "Memory and chance already explain the reports, in a real world or a simulated one.")),
    "/game/": dict(label="Bench Shift (game)", prio="0.8"),
    "/guide/": dict(label="Guide & FAQ", prio="0.8"),
    "/disclaimer/": dict(label="Disclaimer & privacy", prio="0.3"),
}

# The menu. A tuple is a group (name, items); an item is a page path or (href, label).
MENU = [
    ("The Bench", [("/", "Test bench"), ("/#detectors", "Detectors"), ("/#bench-sec", "Mystery mode")]),
    ("Physics", ["/gravity/", "/light-speed/", "/holographic-limit/", "/compute-budget/", "/error-codes/"]),
    ("Life and math", ["/fibonacci/"]),
    ("Arguments", [("/#drake", "Drake Equation"), ("/#fermi", "Fermi Paradox"), ("/#bostrom", "Bostrom's argument")]),
    ("Myths", ["/glitches/"]),
    ("/#verdict", "Verdict"),
    ("/game/", "Play"),
    ("About", ["/guide/", "/disclaimer/"]),
]

CSS = """.hdr{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.hdr *{box-sizing:border-box}
.hdr-row{padding:0 max(5vw,16px)}.hdr-in{max-width:1240px;margin:0 auto;display:flex;align-items:center;gap:2px}
.hdr a,.hdr button{display:flex;align-items:center;white-space:nowrap;text-decoration:none;color:var(--mut);font:inherit;font-size:14.5px}
.hdr a:hover,.hdr button:hover{color:var(--ink)}.hdr a:focus-visible,.hdr button:focus-visible{color:var(--ink);outline:2px solid var(--acc);outline-offset:-3px}
.hdr .brand{flex:none;gap:8px;min-height:52px;margin-right:auto;padding-right:14px;font-size:16px;font-weight:600;color:var(--ink)}
.hdr .brand i{width:10px;height:10px;border-radius:50%;background:var(--acc)}
.hdr .site{display:flex;align-items:center;gap:2px}.hdr .grp{position:relative}
.hdr .top{gap:7px;min-height:52px;padding:0 11px;background:none;border:0;border-bottom:2px solid transparent;border-radius:0;cursor:pointer}
.hdr .top.cur{color:var(--ink);font-weight:500;border-bottom-color:var(--acc)}.hdr .grp.open>.top{color:var(--ink)}
.hdr button.top::after{content:"";width:6px;height:6px;margin-top:-3px;border-right:1.5px solid;border-bottom:1.5px solid;transform:rotate(45deg);opacity:.7}
.hdr .pop{display:none;position:absolute;top:100%;left:0;min-width:210px;padding:6px;background:var(--pan);border:1px solid var(--line);border-radius:0 0 12px 12px;box-shadow:0 16px 30px -18px #000}
.hdr .grp.r .pop{left:auto;right:0}.hdr .grp.open .pop{display:block}
.hdr .pop a{min-height:40px;padding:0 12px;border-radius:8px;color:var(--ink)}.hdr .pop a:hover{background:var(--bg)}
.hdr .pop a[aria-current]{color:var(--acc);font-weight:500}
.hdr .burger{display:none}
.hdr .sub{border-top:1px solid var(--line)}.hdr .sub .hdr-in{overflow-x:auto;scrollbar-width:none}
.hdr .sub span{flex:none;margin-right:10px;font:500 11.5px "Geist Mono",ui-monospace,monospace;letter-spacing:.06em;text-transform:uppercase;color:var(--mut)}
.hdr .sub a{flex:none;min-height:44px;padding:0 10px;font-size:13.5px}.hdr .sub a.on{color:var(--ink);box-shadow:inset 0 -2px var(--acc)}
@media(hover:hover) and (min-width:981px){.hdr .grp:hover .pop{display:block}.hdr .grp:hover>.top{color:var(--ink)}}
@media(max-width:980px){
.hdr .burger{display:flex;gap:9px;min-height:52px;padding:0 4px 0 12px;background:none;border:0;border-radius:0;cursor:pointer;color:var(--ink);font-weight:500}
.hdr .burger i{width:18px;height:12px;border-top:2px solid;border-bottom:2px solid;position:relative}.hdr .burger i::after{content:"";position:absolute;left:0;right:0;top:3px;border-top:2px solid}
.hdr .site{display:none;position:absolute;left:0;right:0;top:100%;max-height:calc(100dvh - 110px);overflow-y:auto;flex-direction:column;align-items:stretch;gap:0;padding:6px max(5vw,16px) 22px;background:var(--pan);border-bottom:1px solid var(--line);box-shadow:0 22px 30px -22px #000}
.hdr.open .site{display:flex}
.hdr .grp>.top{pointer-events:none;min-height:0;padding:16px 0 4px;border:0;font:500 11.5px "Geist Mono",ui-monospace,monospace;letter-spacing:.06em;text-transform:uppercase;color:var(--mut)}
.hdr button.top::after{display:none}
.hdr .pop{display:block;position:static;min-width:0;padding:0;background:none;border:0;box-shadow:none}
.hdr .pop a,.hdr a.top{min-height:44px;padding:0;border:0;font-size:16px;font-weight:400;color:var(--ink);white-space:normal}
.hdr a.top{margin-top:10px;border-top:1px solid var(--line);border-radius:0}
}
@media(max-width:680px){.hdr .sub span{display:none}}"""

JS = """{const h=document.querySelector('.hdr'),G=[...h.querySelectorAll('.grp')],bg=h.querySelector('.burger');
const shut=x=>G.forEach(g=>{if(g!==x){g.classList.remove('open');g.firstElementChild.setAttribute('aria-expanded','false')}});
const all=()=>{shut();h.classList.remove('open');bg.setAttribute('aria-expanded','false')};
G.forEach(g=>g.firstElementChild.addEventListener('click',()=>{shut(g);g.firstElementChild.setAttribute('aria-expanded',g.classList.toggle('open'))}));
bg.addEventListener('click',()=>bg.setAttribute('aria-expanded',h.classList.toggle('open')));
addEventListener('click',e=>{if(!h.contains(e.target)||e.target.closest('.site a'))all()});
addEventListener('keydown',e=>{if(e.key=='Escape'){all();if(h.contains(document.activeElement))document.activeElement.blur()}});}"""

SPY = """{const L=[...document.querySelectorAll('.hdr .sub a')],S=()=>L.map(a=>document.getElementById(a.hash.slice(1)));let cur=-1;
const spy=()=>{let i=0;S().forEach((s,k)=>{if(s&&s.getBoundingClientRect().top<150)i=k});if(i===cur)return;cur=i;L.forEach((a,k)=>a.classList.toggle('on',k===i));const a=L[i],b=a.parentNode;b.scrollLeft=a.offsetLeft-b.offsetLeft-(b.clientWidth-a.offsetWidth)/2};
addEventListener('scroll',spy,{passive:true});spy()}"""

FOOT = """<footer class="ft"><div class="ft-in">
<a class="coffee" href="https://buymeacoffee.com/jcinc" target="_blank" rel="noopener">&#9749; Buy me a coffee</a>
<span>If the bench made you think, a coffee keeps it running.</span>
<span>&copy; ResilientMind AI LLC 2026 | Joseph C McGinty Jr &middot; <a href="/">test bench</a> &middot; <a href="/guide/">guide &amp; FAQ</a> &middot; <a href="/disclaimer/">disclaimer &amp; privacy</a> &middot; a thought experiment, not a physics result</span>
</div></footer>
<style>.ft{border-top:1px solid var(--line);padding:28px max(5vw,16px) 40px;text-align:center}.ft-in{display:flex;flex-direction:column;align-items:center;gap:10px}
.ft span{color:var(--mut);font-size:14px}.ft a{color:var(--mut)}.ft a.coffee{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 18px;border-radius:8px;background:var(--acc);color:#fff;font-weight:600;text-decoration:none}
.ft a.coffee:hover{filter:brightness(1.08)}.ft a.coffee:focus-visible{outline:2px solid var(--ink);outline-offset:3px}</style>"""


def esc(s):
    return s.replace("&", "&amp;")


def exists(path):
    return (SITE / path.strip("/") / "index.html").is_file()


def header(cur):
    tops = []
    live = [m for m in MENU if not isinstance(m[1], list) or any(isinstance(i, tuple) or exists(i) for i in m[1])]
    for n, m in enumerate(live):
        if not isinstance(m[1], list):
            tops.append(f'<a class="top" href="{m[0]}">{esc(m[1])}</a>')
            continue
        items = [(i, PAGES[i]["label"]) if isinstance(i, str) else i for i in m[1] if isinstance(i, tuple) or exists(i)]
        here = any(h == cur for h, _ in items)
        links = "".join(f'<a href="{h}"' + (' aria-current="page"' if h == cur else "") + f">{esc(t)}</a>" for h, t in items)
        tops.append(f'<div class="grp{" r" if n >= len(live) - 2 else ""}"><button class="top{" cur" if here else ""}" aria-expanded="false">{esc(m[0])}</button><div class="pop">{links}</div></div>')
    sub = PAGES[cur].get("sub")
    out = f"<style>\n{CSS}\nhtml{{scroll-padding-top:{112 if sub else 64}px;scroll-behavior:smooth}}\n</style>\n"
    out += '<div class="hdr">\n<div class="hdr-row"><div class="hdr-in"><a class="brand" href="/" aria-label="Are We Simulated? home"><i></i><span>Are We Simulated?</span></a>'
    out += '<button class="burger" aria-expanded="false" aria-controls="site-menu"><i></i>Menu</button>'
    out += '<nav class="site" id="site-menu" aria-label="Site">' + "".join(tops) + "</nav></div></div>\n"
    if sub:
        out += '<nav class="hdr-row sub" aria-label="On this page"><div class="hdr-in"><span>On this page</span>' + "".join(f'<a href="#{i}">{esc(t)}</a>' for i, t in sub) + "</div></nav>\n"
    return out + "</div>\n<script>" + JS + ("\n" + SPY if sub else "") + "</script>"


def stamp(text, tag, body, path):
    pat = re.compile(rf"<!--{tag}-->.*?<!--/{tag}-->", re.S)
    if len(pat.findall(text)) != 1:
        sys.exit(f"{path}: needs exactly one <!--{tag}-->..<!--/{tag}--> pair")
    return pat.sub(lambda m: f"<!--{tag}-->\n{body}\n<!--/{tag}-->", text)


def main():
    today = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
    smap = SITE / "sitemap.xml"
    old = dict(re.findall(r"<loc>" + re.escape(ORIGIN) + r"([^<]*)</loc>\s*<lastmod>([^<]*)</lastmod>", smap.read_text()))
    urls = []
    for path, page in PAGES.items():
        if not exists(path):
            continue
        f = SITE / path.strip("/") / "index.html"
        before = f.read_text(encoding="utf-8")
        text = stamp(stamp(before, "HDR", header(path), path), "FOOT", FOOT, path)
        for i, _ in page.get("sub", []):
            if f'id="{i}"' not in text:
                sys.exit(f"{path}: no element with id {i!r} for the on-this-page row")
        if path == "/":
            rows = ",".join(f'["{p[0]}","{k}",{p[1]},"{p[2]}"]' for k, v in PAGES.items() if exists(k) for p in [v.get("ledger")] if p)
            pat = re.compile(r"/\*LEDGER\*/.*?/\*/LEDGER\*/", re.S)
            if len(pat.findall(text)) != 1:
                sys.exit("index.html: needs one /*LEDGER*/../*/LEDGER*/ marker")
            text = pat.sub(lambda m: f"/*LEDGER*/{rows}/*/LEDGER*/", text)
        if text != before:
            f.write_text(text, encoding="utf-8")
        freq = "yearly" if path == "/disclaimer/" else "monthly"
        urls.append(f"  <url>\n    <loc>{ORIGIN}{path}</loc>\n    <lastmod>{today if text != before or path not in old else old[path]}</lastmod>\n    <changefreq>{freq}</changefreq>\n    <priority>{page['prio']}</priority>\n  </url>\n")
        print(("updated  " if text != before else "unchanged") + " " + path)
    smap.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(urls) + "</urlset>\n")


if __name__ == "__main__":
    main()
