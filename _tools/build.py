import os, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import BUSINESSES, REVIEWS

OUT = __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))

def tel(p):
    d = "".join(c for c in p if c.isdigit())
    return "tel:+1" + d[-10:]

def page(b):
    font, font_q = b["font"]
    ink, accent, paper = b["theme"]
    e = html.escape
    name = e(b["name"])
    poss = name + ("'" if b["name"].endswith("s") else "'s")
    phone = b.get("phone")
    contact_btn = f'<a class="btn" href="{b["cta_href"]}">{e(b["cta"])}</a>'
    head_btn = (f'<a class="btn" href="{tel(phone)}">Call {e(phone)}</a>' if phone
                else f'<a class="btn" href="mailto:{b["email"]}">Email us</a>')
    sticky = (f'<a class="btn mobile-cta" href="{tel(phone)}">Call {e(phone)}</a>' if phone
              else f'<a class="btn mobile-cta" href="mailto:{b["email"]}">Email us</a>')
    facts = "".join(f'<div class="fact"><div class="dot">✓</div><div><b>{e(t)}</b><span>{e(s)}</span></div></div>' for t, s in b["facts"])
    svcs = "".join(f'<div class="svc"><div class="num">{i+1:02d}</div><h3>{e(t)}</h3><p>{e(s)}</p></div>' for i, (t, s) in enumerate(b["services"]))
    cols = 3 if len(b["services"]) in (3, 5, 6) else 4
    hours = "".join(f'<tr{" class=closed" if v=="Closed" else ""}><td>{e(k)}</td><td>{e(v)}</td></tr>' for k, v in b["hours"])
    revs = REVIEWS.get(b["slug"])
    review_sec = ("<section id=reviews><div class=wrap><div class=sec-head><h2>What customers say</h2><p>From " + name + "'s Google reviews.</p></div><div class=reviews>" + "".join(f'<div class=review><q>{e(r)}</q><div class=src><span>Google review</span></div></div>' for r in revs) + "</div></div></section>") if revs else ""
    email_line = f'<p class="line"><span>Email</span><a href="mailto:{b["email"]}">{e(b["email"])}</a></p>' if b.get("email") else ""
    phone_line = f'<p class="line"><span>Phone</span><a href="{tel(phone)}">{e(phone)}</a></p>' if phone else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow">
<title>{name} — Concept Homepage by Next Level Web Co.</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family={font_q}&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{{--ink:{ink};--accent:{accent};--paper:{paper};--line:rgba(255,255,255,.12);--muted:rgba(255,255,255,.66)}}
*{{box-sizing:border-box;margin:0;padding:0}}html{{scroll-behavior:smooth}}
body{{font-family:Inter,system-ui,sans-serif;background:var(--ink);color:#fff;line-height:1.55}}
a{{color:inherit;text-decoration:none}}.wrap{{max-width:1120px;margin:0 auto;padding:0 22px}}
h1,h2,h3,.brand{{font-family:'{font}',{"Georgia,serif" if font=="Lora" else "Arial Black,sans-serif"};line-height:1.08;letter-spacing:{".01em" if font=="Lora" else "-.01em"};font-weight:{700 if font=="Lora" else 400}}}
.concept{{background:var(--accent);color:#111;font-size:13px;font-weight:600;text-align:center;padding:7px 12px}}
header{{position:sticky;top:0;z-index:10;background:color-mix(in srgb,var(--ink) 93%,transparent);backdrop-filter:blur(6px);border-bottom:1px solid var(--line)}}
header .wrap{{display:flex;align-items:center;justify-content:space-between;height:68px;gap:16px}}
.brand{{font-size:24px;font-weight:700}}
nav{{display:flex;gap:26px;font-size:14px;color:var(--muted)}}nav a:hover{{color:#fff}}
.btn{{display:inline-flex;align-items:center;gap:8px;background:var(--accent);color:#111;font-weight:700;padding:12px 20px;border-radius:999px;font-size:15px;transition:filter .15s}}
.btn:hover{{filter:brightness(1.08)}}.btn.ghost{{background:transparent;color:#fff;border:1.5px solid var(--line)}}
.hero{{padding:88px 0 96px;border-bottom:1px solid var(--line);background:radial-gradient(ellipse at 85% 15%,color-mix(in srgb,var(--accent) 22%,transparent),transparent 55%),var(--ink)}}
.hero .wrap{{display:grid;grid-template-columns:1.25fr .9fr;gap:48px;align-items:center}}
.eyebrow{{display:inline-flex;align-items:center;gap:10px;font-size:13px;font-weight:600;color:var(--accent);text-transform:uppercase;letter-spacing:.12em;margin-bottom:18px}}
.eyebrow:before{{content:"";width:28px;height:2px;background:var(--accent)}}
.hero h1{{font-size:clamp(42px,6vw,72px);font-weight:700;margin-bottom:22px}}.hero h1 em{{font-style:normal;color:var(--accent)}}
.lead{{font-size:18px;color:var(--muted);max-width:540px;margin-bottom:32px}}
.ctas{{display:flex;flex-wrap:wrap;gap:12px}}
.card{{background:rgba(255,255,255,.05);border:1px solid var(--line);border-radius:18px;padding:30px}}
.card h3{{font-size:22px;margin-bottom:18px}}
.facts{{display:grid;gap:16px}}.fact{{display:flex;gap:12px;align-items:flex-start;font-size:15px}}
.fact b{{display:block}}.fact span{{color:var(--muted);font-size:14px}}
.dot{{flex:none;width:30px;height:30px;border-radius:50%;background:color-mix(in srgb,var(--accent) 18%,transparent);color:var(--accent);display:grid;place-items:center;font-weight:700;font-size:14px}}
section{{padding:88px 0}}
.sec-head{{display:flex;justify-content:space-between;align-items:end;gap:20px;margin-bottom:40px;flex-wrap:wrap}}
.sec-head h2{{font-size:clamp(32px,4.2vw,48px)}}.sec-head p{{color:var(--muted);max-width:420px}}
.services{{display:grid;grid-template-columns:repeat({cols},1fr);gap:16px}}
.svc{{background:rgba(255,255,255,.04);border:1px solid var(--line);border-radius:16px;padding:26px 24px;transition:transform .15s,border-color .15s}}
.svc:hover{{transform:translateY(-3px);border-color:var(--accent)}}
.svc .num{{color:var(--accent);font-weight:700;font-size:13px;letter-spacing:.1em;margin-bottom:14px}}
.svc h3{{font-size:22px;margin-bottom:8px}}.svc p{{color:var(--muted);font-size:14px}}
.reviews{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}}.review{{background:rgba(255,255,255,.05);border:1px solid var(--line);border-radius:16px;padding:26px;display:flex;flex-direction:column;justify-content:space-between;gap:20px}}.review q{{font-size:18px;font-weight:500;quotes:'\\201C' '\\201D'}}.src{{display:flex;justify-content:space-between;color:var(--muted);font-size:13px}}.src .stars{{color:var(--accent);letter-spacing:2px}}
.light{{background:var(--paper);color:#1b1b1b}}.light .sec-head p,.light .muted{{color:#5b5b5b}}
.visit .wrap{{display:grid;grid-template-columns:1fr 1fr;gap:24px}}
.panel{{background:#fff;border:1px solid rgba(0,0,0,.08);border-radius:18px;padding:32px;color:#1b1b1b}}
.panel h3{{font-size:26px;margin-bottom:18px}}
.hours{{width:100%;border-collapse:collapse;font-size:15px}}.hours td{{padding:10px 0;border-bottom:1px solid rgba(0,0,0,.08)}}
.hours td:last-child{{text-align:right;color:#555}}.hours tr.closed td:last-child{{color:#c0392b}}
.line{{display:flex;justify-content:space-between;gap:16px;padding:10px 0;border-bottom:1px solid rgba(0,0,0,.08);font-size:15px}}
.line span{{color:#777}}.line a,.line b{{text-align:right;font-weight:600;word-break:break-word}}
.panel .ctas{{margin-top:24px}}.panel .btn.ghost{{color:#1b1b1b;border-color:rgba(0,0,0,.15)}}
.cta-band{{background:var(--accent);color:#111;padding:56px 0}}
.cta-band .wrap{{display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap}}
.cta-band h2{{font-size:clamp(28px,3.6vw,42px)}}.cta-band .btn{{background:#111;color:#fff}}
footer{{padding:32px 0;color:var(--muted);font-size:13px}}footer .wrap{{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}}
.mobile-cta{{display:none}}
{'h1,h2,h3,.brand{font-weight:400!important}' if font!='Lora' else ''}
@media (max-width:900px){{nav{{display:none}}.hero .wrap,.visit .wrap{{grid-template-columns:1fr}}.services{{grid-template-columns:repeat(2,1fr)}}section{{padding:64px 0}}.reviews{{grid-template-columns:1fr}}}}
@media (max-width:560px){{.services{{grid-template-columns:1fr}}header .btn{{display:none}}.hero{{padding:56px 0 64px}}
.mobile-cta{{display:flex;position:fixed;left:12px;right:12px;bottom:12px;z-index:20;justify-content:center;box-shadow:0 8px 24px rgba(0,0,0,.4);padding:15px}}footer{{padding-bottom:90px}}}}
</style>
</head>
<body>
<div class="concept">Concept design by Next Level Web Co. — a free preview, not {poss} official website</div>
<header><div class="wrap">
<a href="#" class="brand">{name}</a>
<nav><a href="#services">{e(b["services_title"])}</a>{"<a href=#reviews>Reviews</a>" if revs else ""}<a href="#visit">Hours &amp; contact</a></nav>
{head_btn}
</div></header>
<section class="hero"><div class="wrap">
<div>
<div class="eyebrow">{e(b["area"])}</div>
<h1>{b["headline"]}</h1>
<p class="lead">{e(b["lead"])}</p>
<div class="ctas">{contact_btn}<a class="btn ghost" href="#services">{e(b["services_title"])}</a></div>
</div>
<div class="card"><h3>Why {name}</h3><div class="facts">{facts}</div></div>
</div></section>
<section id="services"><div class="wrap">
<div class="sec-head"><h2>{e(b["services_title"])}</h2><p>Questions or special requests? Reach out — we're happy to help.</p></div>
<div class="services">{svcs}</div>
</div></section>
{review_sec}
<section class="light visit" id="visit"><div class="wrap">
<div class="panel"><h3>Contact</h3>
<p class="line"><span>Where</span><b>{e(b["address"])}</b></p>
{phone_line}
{email_line}
<div class="ctas">{contact_btn}</div>
</div>
<div class="panel"><h3>Hours</h3><table class="hours">{hours}</table></div>
</div></section>
<div class="cta-band"><div class="wrap"><h2>Ready when you are.</h2>{contact_btn}</div></div>
<footer><div class="wrap"><span>© {name} · {e(b["address"])}</span><span>Concept design by Next Level Web Co.</span></div></footer>
{sticky}
</body>
</html>
"""

for b in BUSINESSES:
    d = os.path.join(OUT, b["slug"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(page(b))
print(len(BUSINESSES), "pages written")
