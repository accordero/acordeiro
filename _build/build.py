# -*- coding: utf-8 -*-
"""Static site generator. Run:  python site/_build/build.py"""
import json, os, html
from content import CFG, LANGS, HREFLANG, OG_LOCALE, LANG_LABEL, LANG_NAME, SERVICES, SLUGS, ICON, SVC_IMG, T, PROV_CODES, CITIES, STRIP_EXTRA, INTL
import math

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META = json.load(open(os.path.join(ROOT, "_imgmeta.json")))
META["parquet-before"]["sizes"] = [600, 900]
META["parquet-after"]["sizes"] = [600, 900]
D = CFG["domain"].rstrip("/")
import hashlib
V = hashlib.md5(open(os.path.join(ROOT,"assets/css/site.css"),"rb").read()+open(os.path.join(ROOT,"assets/js/site.js"),"rb").read()).hexdigest()[:8]

def esc(s): return html.escape(s, quote=True)

# ------------------------------------------------------------------ icons
P = {
 "truck": '<path d="M2.5 6.5h11v10h-11z"/><path d="M13.5 9.5h4l3 3.5v3.5h-7"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
 "bucket": '<path d="M4 9h16l-1.7 10.3a2 2 0 0 1-2 1.7H7.7a2 2 0 0 1-2-1.7z"/><path d="M6.5 9a5.5 5 0 0 1 11 0"/><path d="M9 13.5h6"/>',
 "roller": '<rect x="3" y="3.5" width="14.5" height="5.5" rx="1.5"/><path d="M17.5 6.2h3v5.3H11v3.5"/><rect x="9.5" y="15" width="3" height="6" rx="1"/>',
 "boxout": '<path d="M3.5 8.5 12 4.5l8.5 4v8L12 20.5l-8.5-4z"/><path d="M3.5 8.5 12 12.5l8.5-4"/><path d="M12 12.5v8"/>',
 "check": '<path d="m5 12.5 4.2 4.2L19 7"/>',
 "checkc": '<circle cx="12" cy="12" r="9"/><path d="m8 12.3 2.8 2.8 5.4-5.5"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "chev": '<path d="m9 6 6 6-6 6"/>',
 "down": '<path d="m6 9 6 6 6-6"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "phone": '<path d="M5 4h3.5l1.6 4.2-2.2 1.4a11 11 0 0 0 6.5 6.5l1.4-2.2 4.2 1.6V19a1.5 1.5 0 0 1-1.6 1.5C10.6 20 4 13.4 3.5 5.6A1.5 1.5 0 0 1 5 4z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3a14 14 0 0 1 0 18a14 14 0 0 1 0-18z"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "doc": '<path d="M7 3h7l5 5v12a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/><path d="M14 3v5h5"/><path d="m9 14 2 2 4-4"/>',
 "tag": '<path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
 "team": '<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.2A5 5 0 0 1 21 19"/>',
 "home": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="m9 15 2 2 4-4"/>',
 "grid": '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
}
WA_PATH = 'M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.18.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.07 2.88 1.21 3.07.15.2 2.1 3.2 5.08 4.49.71.3 1.26.49 1.7.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2-1.42.25-.69.25-1.29.18-1.41-.08-.13-.28-.2-.57-.35M12.05 21.79h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.83 9.83 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.88 9.88m8.41-18.3A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89 0-3.18-1.24-6.16-3.48-8.41Z'

def ic(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    if name == "wa":
        return f'<svg{c} viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg>'
    return f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>'

# ------------------------------------------------------------------ images
def img(key, alt, sizes="100vw", eager=False, cls=""):
    m = META[key]; ss = m["sizes"]; big = ss[-1]
    w, h = m["w"], m["h"]
    srcset = ", ".join(f"/assets/img/work/{key}-{s}.webp {s}w" for s in ss)
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="/assets/img/work/{key}-{big}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{esc(alt)}" {load} decoding="async">')

# ------------------------------------------------------------------ urls
def home_url(l): return f"/{l}/"
def svc_url(l, s): return f"/{l}/{SLUGS[s][l]}/"
def abs_url(p): return D + p

# ------------------------------------------------------------------ shared chunks
def head(l, title, desc, path, alternates, og_img, ld):
    t = T[l]
    alt_links = "\n".join(f'<link rel="alternate" hreflang="{HREFLANG[x]}" href="{abs_url(u)}">' for x, u in alternates.items())
    alt_links += f'\n<link rel="alternate" hreflang="x-default" href="{D}/">'
    og_alts = "\n".join(f'<meta property="og:locale:alternate" content="{OG_LOCALE[x]}">' for x in LANGS if x != l)
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f'''<!DOCTYPE html>
<html lang="{HREFLANG[l]}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{abs_url(path)}">
{alt_links}
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#272529">
<meta name="geo.region" content="{CFG["country_code"]}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{CFG["brand"]}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{abs_url(path)}">
<meta property="og:image" content="{D}{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{OG_LOCALE[l]}">
{og_alts}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/logo-mark.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/hanken-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={V}">
{lds}
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
'''

def brand_html(l, light=False):
    src = "logo-mark-light.svg" if light else "logo-mark.svg"
    return (f'<a class="brand" href="{home_url(l)}" aria-label="{CFG["brand"]}, {esc(T[l]["home"])}">'
            f'<img src="/assets/img/{src}" width="50" height="45" alt="">'
            f'<span class="brand__name">{CFG["brand"]}<small>{T[l]["brand_sub"]}</small></span></a>')

FLAG = {
 "fr": '<rect width="30" height="20" fill="#fff"/><rect width="10" height="20" fill="#0055A4"/><rect x="20" width="10" height="20" fill="#EF4135"/>',
 "en": '<rect width="30" height="20" fill="#012169"/><path d="M0 0l30 20M30 0L0 20" stroke="#fff" stroke-width="4"/><path d="M0 0l30 20M30 0L0 20" stroke="#C8102E" stroke-width="1.6"/><path d="M15 0v20M0 10h30" stroke="#fff" stroke-width="6"/><path d="M15 0v20M0 10h30" stroke="#C8102E" stroke-width="3.4"/>',
 "es": '<rect width="30" height="20" fill="#AA151B"/><rect y="5" width="30" height="10" fill="#F1BF00"/>',
}
def flag(x):
    return f'<svg class="flag" viewBox="0 0 30 20" aria-hidden="true" preserveAspectRatio="none">{FLAG[x]}</svg>'

def lang_switch(l, alternates):
    return '<div class="lang" role="navigation" aria-label="Language">' + "".join(
        f'<a href="{alternates[x]}" hreflang="{HREFLANG[x]}" lang="{HREFLANG[x]}" title="{LANG_NAME[x]}"'
        + (' aria-current="true"' if x == l else '') + f'>{flag(x)}<span>{LANG_LABEL[x]}</span></a>' for x in LANGS) + '</div>'

def header(l, alternates, on_home):
    t = T[l]; ids = t["ids"]; base = "" if on_home else home_url(l)
    links = "".join(f'<a href="{base}#{ids[k]}">{lbl}</a>' for k, lbl in t["nav"])
    return f'''<header class="hdr">
<div class="wrap hdr__in">
{brand_html(l)}
<nav class="nav" aria-label="Main">{links}</nav>
<div class="hdr__end">
{lang_switch(l, alternates)}
<a class="btn btn--primary btn--sm" href="{base}#{ids["contact"]}">{t["cta"]}</a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="drawer" aria-label="{t["menu"]}">{ic("menu")}</button>
</div>
</div>
<div class="drawer" id="drawer"><nav aria-label="Mobile">{links}<a class="btn btn--primary" href="{base}#{ids["contact"]}">{t["cta_long"]}</a></nav></div>
</header>
'''

def wa_link(l):
    return f'https://wa.me/{CFG["wa"]}?text=' + html.escape(T[l]["f_greet"]).replace(" ", "%20")

def footer(l, alternates, on_home):
    t = T[l]; ids = t["ids"]; base = "" if on_home else home_url(l)
    svc_links = "".join(f'<li><a href="{svc_url(l, s)}">{t["svc"][s]["name"]}</a></li>' for s in SERVICES)
    co_links = "".join(f'<li><a href="{base}#{ids[k]}">{lbl}</a></li>' for k, lbl in t["nav"] if k != "services")
    return f'''<footer class="ftr">
<div class="wrap">
<div class="ftr__grid">
<div>{brand_html(l, light=True)}<p>{t["ftr_blurb"]}</p></div>
<div><h2>{t["ftr_services"]}</h2><ul>{svc_links}</ul></div>
<div><h2>{t["ftr_company"]}</h2><ul>{co_links}</ul></div>
<div><h2>{t["ftr_contact"]}</h2><ul>
<li><a href="{wa_link(l)}" rel="noopener" target="_blank">WhatsApp</a></li>
<li><a href="tel:{CFG["phone_tel"]}">{CFG["phone_display"]}</a></li>
<li><a href="mailto:{CFG["email"]}">{CFG["email"]}</a></li>
</ul></div>
</div>
<div class="ftr__bot"><span>© {CFG["year"]} {CFG["brand"]}. {t["rights"]}</span>{lang_switch(l, alternates)}</div>
</div>
</footer>
<a class="fab" href="{wa_link(l)}" target="_blank" rel="noopener" aria-label="WhatsApp">{ic("wa")}</a>
<script src="/assets/js/site.js?v={V}" defer></script>
</body>
</html>
'''

def faq_block(l, items, h2, lead, sid=None):
    t = T[l]
    sid_attr = f' id="{sid}"' if sid else ""
    qs = "".join(f'<details><summary>{esc(q)}{ic("plus")}</summary><p>{esc(a)}</p></details>' for q, a in items)
    return f'''<section class="sec"{sid_attr} aria-labelledby="faq-h">
<div class="wrap faq-grid">
<div class="sec-head" style="margin:0;align-content:start"><h2 id="faq-h">{h2}</h2><p class="lead">{lead}</p></div>
<div class="faq rv">{qs}</div>
</div>
</section>
'''

CAR_LBL = {"fr": ("Photo précédente", "Photo suivante"), "en": ("Previous photo", "Next photo"), "es": ("Foto anterior", "Foto siguiente")}
SHORT_SEND = {"fr": "Envoyer", "en": "Send", "es": "Enviar"}
SHORT = {"fr": ("Devis", "WhatsApp"), "en": ("Get a quote", "WhatsApp"), "es": ("Presupuesto", "WhatsApp")}

def steps_block(l, paper=False):
    t = T[l]
    st = "".join(f'<li class="step"><span class="step__n">0{i+1}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(t["steps"]))
    return f'''<section class="sec{" sec--paper" if paper else ""}" aria-labelledby="steps-h">
<div class="wrap">
<div class="sec-head"><h2 id="steps-h">{t["steps_h2"]}</h2></div>
<ol class="steps rv" style="list-style:none;margin:0;padding:0">{st}</ol>
</div>
</section>
'''

def contact_block(l, with_steps=False):
    t = T[l]; ids = t["ids"]
    steps_html = ('<ol class="msteps">' + "".join(f'<li><span>{i+1}</span><div><b>{a}</b><p>{b}</p></div></li>' for i, (a, b) in enumerate(t["steps"])) + '</ol>') if with_steps else ""
    opts = "".join(f'<li role="option" aria-selected="false" data-value="{esc(t["svc"][s]["name"])}"><span class="sel__ic">{ic(ICON[s])}</span>{t["svc"][s]["name"]}{ic("check", "sel__ok")}</li>' for s in SERVICES) + f'<li role="option" aria-selected="false" data-value="{esc(t["f_multi"])}"><span class="sel__ic">{ic("grid")}</span>{t["f_multi"]}{ic("check", "sel__ok")}</li>'
    data = (f'data-wa="{CFG["wa"]}" data-mail="{CFG["email"]}" data-subject="{esc(t["f_subject"])}" data-greet="{esc(t["f_greet"])}" '
            f'data-l-name="{esc(t["f_name"])}" data-l-contact="{esc(t["f_contact"])}" data-l-service="{esc(t["f_service"])}" '
            f'data-l-city="{esc(t["f_city"])}" data-l-date="{esc(t["f_date"])}" data-l-msg="{esc(t["f_msg"])}"')
    return f'''<section class="sec sec--paper" id="{ids["contact"]}" aria-labelledby="contact-h">
<div class="wrap contact">
<div class="contact__copy">
<h2 id="contact-h">{t["contact_h2"]}</h2>
<p class="lead">{t["contact_lead"]}</p>
{steps_html}<div class="channels">
<a class="channel channel--wa" href="{wa_link(l)}" target="_blank" rel="noopener"><span class="channel__ic">{ic("wa")}</span><span><b>{t["ch_wa"][0]}</b><span>{t["ch_wa"][1]}</span></span></a>
<a class="channel" href="tel:{CFG["phone_tel"]}"><span class="channel__ic">{ic("phone")}</span><span><b>{CFG["phone_display"]}</b><span>{t["ch_tel"]}</span></span></a>
<a class="channel" href="mailto:{CFG["email"]}"><span class="channel__ic">{ic("mail")}</span><span><b>{CFG["email"]}</b><span>{t["ch_mail"]}</span></span></a>
</div>
</div>
<form class="form rv" id="quote" action="/api/quote" method="post" data-lang="{l}" {data} novalidate>
<div class="form__row">
<div class="field"><label for="f-name">{t["f_name"]}</label><input id="f-name" name="name" autocomplete="name" required></div>
<div class="field"><label for="f-contact">{t["f_contact"]}</label><input id="f-contact" name="contact" autocomplete="tel" required></div>
</div>
<div class="form__row">
<div class="field"><span class="lbl" id="f-service-l">{t["f_service"]}</span>
<div class="sel" data-sel>
<input type="hidden" name="service" id="f-service">
<button class="sel__btn" type="button" aria-haspopup="listbox" aria-expanded="false" aria-labelledby="f-service-l f-service-v"><span class="sel__val" id="f-service-v" data-ph="{esc(t["f_choose"])}">{t["f_choose"]}</span>{ic("down")}</button>
<ul class="sel__list" role="listbox" tabindex="-1" aria-labelledby="f-service-l" hidden>{opts}</ul>
<span class="sel__err" role="alert">{t["f_service_err"]}</span>
</div></div>
<div class="field"><label for="f-city">{t["f_city"]}</label><input id="f-city" name="city" autocomplete="address-level2" placeholder="{esc(t["f_city_ph"])}"></div>
</div>
<div class="field"><label for="f-date">{t["f_date"]}</label><input id="f-date" name="date" type="date"></div>
<div class="field"><label for="f-msg">{t["f_msg"]}</label><textarea id="f-msg" name="msg" placeholder="{esc(t["f_msg_ph"])}"></textarea></div>
<div class="hp" aria-hidden="true"><label for="f-company">Company</label><input id="f-company" name="company" tabindex="-1" autocomplete="off"></div>
<div class="form__actions">
<button class="btn btn--primary" type="submit" data-sending="{esc(t["f_sending"])}"><span class="lbl2"><span class="lg">{t["f_send"]}</span><span class="sm">{SHORT_SEND[l]}</span></span>{ic("arrow")}</button>
<button class="btn btn--wa" type="button" id="quote-wa">{ic("wa")}{t["f_wa"]}</button>
</div>
<p class="form__status" role="status" aria-live="polite" data-ok="{esc(t["f_ok"])}" data-err="{esc(t["f_err"])}"></p>
<p class="form__hint">{t["f_hint"]}</p>
</form>
</div>
</section>
'''


MAP = json.load(open(os.path.join(ROOT, "_build", "swiss_map.json")))
def _proj(lon, lat):
    pr = MAP["proj"]
    return (lon*pr["k"]-pr["minx"])*pr["s"], (-lat-pr["miny"])*pr["s"]

def country_map(l):
    t = T[l]
    served = {c for g in PROV_CODES for c in g}
    paths = "".join(f'<path class="{"cm__p" if k in served else "cm__t"}" data-prov="{k}" d="{d}"/>' for k, d in MAP["prov"].items())
    pins = labels = ""
    for names, lon, lat, lab in CITIES:
        x, y = _proj(lon, lat)
        pins += f'<circle class="cm__pin" cx="{x:.0f}" cy="{y:.0f}" r="7"/>'
        if lab:
            dx, dy, anc = lab
            labels += f'<text x="{x+dx:.0f}" y="{y+dy:.0f}" text-anchor="{anc}">{esc(names[l])}</text>'
    off = f'<span><i class="off"></i>{t["map_legend_off"]}</span>' if t.get("map_legend_off") else ""
    return (f'<figure class="cm"><svg viewBox="0 0 {MAP["w"]} {MAP["h"]:.0f}" role="img" aria-label="{esc(t["map_alt"])}">'
            f'<defs><linearGradient id="cmg" x1="0" y1="0" x2="0" y2="{MAP["h"]:.0f}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#3FA2DA"/><stop offset="1" stop-color="#253B97"/></linearGradient></defs>'
            f'<g class="cm__land">{paths}</g><g class="cm__pins">{pins}</g><g class="cm__labels">{labels}</g></svg>'
            f'<figcaption class="cm__legend"><span><i class="on"></i>{t["map_legend_on"]}</span>{off}</figcaption></figure>')


# ------------------------------------------------------------------ hero brush stroke (deterministic)
def _brush(seed=5):
    """Round paint dab: wobbly circle, ragged rim, dry-brush bristles flicking out top-left and bottom."""
    import math, random
    r = random.Random(seed)
    cx, cy, R, N = 320, 320, 225, 220
    ph = [r.uniform(0, 6.3) for _ in range(3)]
    def bristle(a):  # angles (deg) where the brush drags out
        d = math.degrees(a) % 360
        for c, wdt, ln in ((200, 34, 34), (255, 18, 22), (105, 26, 28), (335, 12, 14)):
            if abs((d - c + 180) % 360 - 180) < wdt:
                return ln * math.cos(math.radians((d - c) / wdt * 90))
        return 0
    pts = []
    for i in range(N):
        a = 2*math.pi*i/N
        rr = R*(1 + .05*math.sin(2*a+ph[0]) + .035*math.sin(5*a+ph[1]) + .02*math.sin(9*a+ph[2])) + r.uniform(-5, 5)
        bl = bristle(a)
        if bl: rr += r.uniform(.25, 1)*bl if i % 2 else r.uniform(0, .25)*bl
        pts.append((cx+rr*math.cos(a), cy+rr*math.sin(a)))
    d = "M" + " ".join(f"{x:.0f} {y:.0f}" for x, y in pts) + "Z"
    tex = ""
    for _ in range(14):  # curved brush-hair streaks
        rad = r.uniform(40, 215); a0 = r.uniform(0, 6.3); sw = r.uniform(.5, 1.6)
        x0, y0 = cx+rad*math.cos(a0), cy+rad*math.sin(a0); x1, y1 = cx+rad*math.cos(a0+sw), cy+rad*math.sin(a0+sw)
        tex += (f'<path d="M{x0:.0f} {y0:.0f}A{rad:.0f} {rad:.0f} 0 0 1 {x1:.0f} {y1:.0f}" stroke="{r.choice(["#fff", "#fff", "#14213F"])}" '
                f'stroke-opacity="{r.uniform(.06, .16):.2f}" stroke-width="{r.uniform(2, 9):.1f}" fill="none" stroke-linecap="round"/>')
    dots = "".join(f'<circle cx="{cx+(R+r.uniform(20, 70))*math.cos(t):.0f}" cy="{cy+(R+r.uniform(20, 70))*math.sin(t):.0f}" r="{r.uniform(2, 6):.1f}"/>'
                   for t in [math.radians(r.uniform(170, 240)) for _ in range(6)])
    return ('<svg class="hx__brush" viewBox="0 0 640 640" aria-hidden="true"><defs><linearGradient id="hxb" x1="140" y1="560" x2="520" y2="80" gradientUnits="userSpaceOnUse">'
            '<stop offset="0" stop-color="#253B97"/><stop offset="1" stop-color="#3FA2DA"/></linearGradient><clipPath id="hxc"><path d="' + d + '"/></clipPath></defs>'
            f'<path d="{d}" fill="url(#hxb)"/><g clip-path="url(#hxc)">{tex}</g><g fill="#3FA2DA" opacity=".85">{dots}</g></svg>')
BRUSH = _brush()

ROOF = ('<svg class="{cls}" viewBox="0 0 600 300" aria-hidden="true"><defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#3FA2DA"/><stop offset="1" stop-color="#253B97"/></linearGradient></defs>'
        '<path d="M14 292 300 30l286 262" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="miter"/></svg>')

# ------------------------------------------------------------------ structured data
def ld_business(l):
    t = T[l]
    return {
        "@context": "https://schema.org",
        "@type": ["MovingCompany", "GeneralContractor"],
        "@id": f"{D}/#business",
        "name": CFG["brand"],
        "url": abs_url(home_url(l)),
        "logo": f"{D}/assets/img/logo-512.png",
        "image": f"{D}/assets/img/work/moving-wrapped-furniture-1600.webp",
        "description": t["home_desc"],
        "telephone": CFG["phone_tel"],
        "email": CFG["email"],
        "areaServed": {"@type": "Country", "name": CFG["country"]},
        "knowsLanguage": ["fr", "en", "es"],
        "priceRange": "$$",
        "hasOfferCatalog": {
            "@type": "OfferCatalog", "name": t["svc_h2"],
            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": t["svc"][s]["name"], "url": abs_url(svc_url(l, s))}} for s in SERVICES],
        },
    }

def ld_website(l):
    return {"@context": "https://schema.org", "@type": "WebSite", "@id": f"{D}/#website", "name": CFG["brand"],
            "url": D + "/", "inLanguage": HREFLANG[l], "publisher": {"@id": f"{D}/#business"}}

def ld_faq(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

# ------------------------------------------------------------------ pages
def page_home(l):
    t = T[l]; ids = t["ids"]
    alternates = {x: home_url(x) for x in LANGS}
    out = head(l, t["home_title"], t["home_desc"], home_url(l), alternates, f"/assets/img/og-{l}.jpg",
               [ld_business(l), ld_website(l), ld_faq(t["faq"])])
    out += header(l, alternates, True)
    flags = "".join(f'<span class="hero__flag" title="{LANG_NAME[x]}">{flag(x)}{LANG_LABEL[x]}</span>' for x in LANGS)
    feats = "".join(f'<li><span class="feat__ic">{ic(i)}</span><span><b>{a}</b><span>{b}</span></span></li>' for i, a, b in t["feats"])
    # ---------------- HERO
    out += f'''<main id="main">
<section class="hx">
<svg class="hx__roof" viewBox="0 0 600 300" aria-hidden="true"><path d="M20 290 300 34l280 256" fill="none" stroke="currentColor" stroke-width="3"/></svg>
<div class="wrap">
<div class="hx__grid">
<div class="hx__copy">
<span class="chip chip--dark">{ic("pin")}{t["chip"]}</span>
<h1>{t["hero_h1"]}</h1>
<p class="lead">{t["hero_lead"]}</p>
<div class="hero__cta">
<a class="btn btn--primary" href="#{ids["contact"]}"><span class="lg">{t["cta_long"]}</span><span class="sm">{SHORT[l][0]}</span>{ic("arrow")}</a>
<a class="btn btn--light" href="{wa_link(l)}" target="_blank" rel="noopener">{ic("wa")}<span class="lg">{t["wa_btn"]}</span><span class="sm">{SHORT[l][1]}</span></a>
</div>
</div>
<div class="hx__vis hx__vis--logo">
<div class="hx__logo"><img src="/assets/img/logo-mark-light.svg" width="101" height="90" alt="{CFG["brand"]}" fetchpriority="high"><span class="hx__logo-name">{CFG["brand"]}</span><span class="hx__logo-sub">{t["brand_sub"]}</span></div>
</div>
</div>
</div>
</section>
<section class="fbar"><div class="wrap"><ul class="feats">{feats}</ul></div></section>
'''
    # ---------------- SERVICES (one row)
    cards = ""
    for s in SERVICES:
        sv = t["svc"][s]
        cards += f'''<article class="sc rv">{f'<span class="sc__tag">{ic("globe")}{INTL[l]["tag"]}</span>' if s == "moving" else ""}
<a class="sc__img" href="{svc_url(l, s)}" tabindex="-1" aria-hidden="true">{img(SVC_IMG[s]["card"], sv["hero_alt"], "(min-width:1100px) 280px, (min-width:640px) 45vw, 100vw")}</a>
<div class="sc__body">
<span class="sc__ic">{ic(ICON[s])}</span>
<h3><a href="{svc_url(l, s)}">{sv["name"]}</a></h3>
<p>{sv["short"]}</p>
<a class="link-arrow" href="{svc_url(l, s)}">{t["see_service"]}<span class="sr"> : {sv["name"]}</span>{ic("arrow")}</a>
</div>
</article>'''
    out += f'''<section class="sec sec--paper sec--svc" id="{ids["services"]}" aria-labelledby="svc-h">
<div class="wrap">
<div class="sec-head sec-head--c"><h2 id="svc-h">{t["svc_h2"]}</h2><p class="lead">{t["svc_lead"]}</p></div>
<div class="sc-grid">{cards}</div>
</div>
</section>
'''
    # ---------------- FACTS band
    facts = "".join(f'<li><span class="fx__n">{n}</span><span class="fx__l">{lb}</span></li>' for i, n, lb in t["facts"] if n != "26")
    out += f'''<section class="fx"><div class="wrap"><div class="fx__row"><p class="fx__h">{t["band_foot"]}</p><ul class="fx__list">{facts}</ul></div></div></section>
'''
    # ---------------- COMBO (why us) + CTA card
    flow = "".join(f'<li><span class="cb__top"><span class="cb__n">{i+1}</span><em>{w}</em></span><b>{h}</b><span>{p}</span></li>' for i, (w, h, p) in enumerate(t["flow"]))
    out += f'''<section class="sec" aria-labelledby="band-h">
<div class="wrap cb">
<div class="cb__media rv">
<figure class="cb__a">{img("parquet-before", t["ba_alt_before"], "300px")}<span class="tag">{t["before"]}</span></figure>
<figure class="cb__b">{img("parquet-after", t["ba_alt_after"], "300px")}<span class="tag tag--after">{t["after"]}</span></figure>
</div>
<div class="cb__copy">
<h2 id="band-h">{t["band_h2"]}</h2>
<p class="lead">{t["band_lead"]}</p>
<ol class="cb__flow">{flow}</ol>
</div>
<aside class="cb__cta rv">
<span class="cb__cta-ic">{ic("roller")}</span>
<h3>{t["cta_h2"]}</h3>
<p>{t["cta_p"]}</p>
<a class="btn btn--primary" href="#{ids["contact"]}">{t["cta"]}{ic("arrow")}</a>
<a class="btn btn--wa" href="{wa_link(l)}" target="_blank" rel="noopener">{ic("wa")}WhatsApp</a>
<svg class="cb__cta-roof" viewBox="0 0 100 40" aria-hidden="true"><path d="M2 39 50 3l48 36" fill="none" stroke="#fff" stroke-width="4"/></svg>
</aside>
</div>
</section>
'''
    # ---------------- GALLERY
    work = "".join(f'<figure class="gl__i">{img(k, c, "(min-width:860px) 260px, 86vw")}</figure>' for k, c in t["work"][:6])
    out += f'''<section class="sec sec--dark" id="{ids["realisations"]}" aria-labelledby="work-h">
<div class="wrap">
<div class="sec-head sec-head--row"><h2 id="work-h">{t["work_h2"]}</h2><p class="lead">{t["work_lead"]}</p></div>
<div class="glc rv" data-car role="region" aria-roledescription="carousel" aria-label="{t["work_h2"]}">
<div class="gl car__track">
<figure class="gl__i gl__tall">{img("parquet-after", t["ba_alt_after"], "(min-width:860px) 300px, 86vw")}</figure>
{work}
</div>
<div class="car__bar"><span class="car__count"><b data-car-i>1</b> / {min(len(t["work"]), 6) + 1}</span><div class="car__nav"><button class="car__btn" type="button" data-car-prev aria-label="{CAR_LBL[l][0]}">{ic("arrow")}</button><button class="car__btn" type="button" data-car-next aria-label="{CAR_LBL[l][1]}">{ic("arrow")}</button></div></div>
</div>
</div>
</section>
'''
    # ---------------- AREAS
    prov = "".join(f'<li data-provs="{" ".join(codes)}"><h3>{p}</h3><p>{c}</p></li>' for (p, c), codes in zip(t["provinces"], PROV_CODES))
    out += f"""<section class="sec" id="{ids["regions"]}" aria-labelledby="areas-h">
<div class="wrap ar">
<div class="ar__copy">
<h2 id="areas-h">{t["areas_h2"]}</h2>
<p class="lead">{t["areas_lead"]}</p>
<ul class="ar__prov">{prov}</ul>
<div class="ar__foot">
<p class="ar__note">{ic("pin")}<span>{t["areas_note"]}</span></p>
<div class="ar__btns">
<a class="btn btn--primary" href="#{ids["contact"]}"><span class="lg">{t["cta_long"]}</span><span class="sm">{SHORT[l][0]}</span>{ic("arrow")}</a>
<a class="btn btn--wa" href="{wa_link(l)}" target="_blank" rel="noopener">{ic("wa")}WhatsApp</a>
</div>
</div>
</div>
<div class="ar__map rv">{country_map(l)}</div>
</div>
</section>
"""
    # ---------------- FAQ (two columns)
    qs = "".join(f'<details><summary>{esc(q)}{ic("plus")}</summary><p>{esc(a)}</p></details>' for q, a in t["faq"])
    out += f'''<section class="sec sec--dark" id="{ids["faq"]}" aria-labelledby="faq-h">
<div class="wrap">
<div class="sec-head sec-head--c"><h2 id="faq-h">{t["faq_h2"]}</h2><p class="lead">{t["faq_lead"]}</p></div>
<div class="faq faq--2 rv">{qs}</div>
</div>
</section>
'''
    out += contact_block(l, with_steps=True).replace("sec sec--paper", "sec", 1)
    out += "</main>\n" + footer(l, alternates, True)
    return out

def page_service(l, s):
    t = T[l]; sv = t["svc"][s]; ids = t["ids"]
    alternates = {x: svc_url(x, s) for x in LANGS}
    crumbs_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["home"], "item": abs_url(home_url(l))},
        {"@type": "ListItem", "position": 2, "name": sv["name"], "item": abs_url(svc_url(l, s))}]}
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "name": sv["h1"], "serviceType": sv["name"],
              "description": sv["desc"], "url": abs_url(svc_url(l, s)), "inLanguage": HREFLANG[l],
              "provider": {"@id": f"{D}/#business"}, "areaServed": {"@type": "Country", "name": CFG["country"]}}
    biz = ld_business(l)
    out = head(l, sv["title"], sv["desc"], svc_url(l, s), alternates, f"/assets/img/og-{l}.jpg", [biz, svc_ld, crumbs_ld, ld_faq(sv["faq"])])
    out += header(l, alternates, False)
    incl = "".join(f'<li><h3>{ic("check")}{a}</h3><p>{b}</p></li>' for a, b in sv["incl"])
    shots = list(zip(SVC_IMG[s]["strip"], sv["strip_alt"])) + [(k, a[l]) for k, a in STRIP_EXTRA[s]]
    n = len(shots)
    CL = {"fr": ("Photos du service", "Photo précédente", "Photo suivante"), "en": ("Service photos", "Previous photo", "Next photo"), "es": ("Fotos del servicio", "Foto anterior", "Foto siguiente")}[l]
    slides = "".join(f'<li class="car__s" aria-label="{i + 1} / {n}">{img(k, a, "(min-width:860px) 640px, 86vw")}</li>' for i, (k, a) in enumerate(shots))
    intl_box = (f'<div class="intl rv"><span class="intl__ic">{ic("globe")}</span><div class="intl__txt"><span class="intl__tag">{INTL[l]["tag"]}</span><h3>{INTL[l]["h"]}</h3><p>{INTL[l]["p"]}</p></div>'
                f'<a class="btn btn--primary" href="#{ids["contact"]}">{INTL[l]["btn"]}{ic("arrow")}</a></div>') if s == "moving" else ""
    strip = f'''<div class="car rv" data-car role="region" aria-roledescription="carousel" aria-label="{CL[0]}">
<ul class="car__track" tabindex="0">{slides}</ul>
<div class="car__bar"><span class="car__count"><b data-car-i>1</b> / {n}</span><div class="car__nav"><button class="car__btn" type="button" data-car-prev aria-label="{CL[1]}">{ic("arrow")}</button><button class="car__btn" type="button" data-car-next aria-label="{CL[2]}">{ic("arrow")}</button></div></div>
</div>'''
    rel = "".join(f'<a href="{svc_url(l, o)}"><span class="svc__icon">{ic(ICON[o])}</span>{t["svc"][o]["name"]}{ic("arrow", "arr")}</a>' for o in SERVICES if o != s)
    out += f'''<main id="main">
<section class="sp-hero">
<div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{home_url(l)}">{t["home"]}</a>{ic("chev")}<span aria-current="page">{sv["name"]}</span></nav>
<div class="sp-hero__grid">
<div class="hero__copy">
<h1>{sv["h1"]}</h1>
<p class="lead">{sv["lead"]}</p>
<div class="hero__cta">
<a class="btn btn--primary" href="#{ids["contact"]}"><span class="lg">{t["cta_long"]}</span><span class="sm">{SHORT[l][0]}</span>{ic("arrow")}</a>
<a class="btn btn--ghost" href="{wa_link(l)}" target="_blank" rel="noopener">{ic("wa")}<span class="lg">{t["wa_btn"]}</span><span class="sm">{SHORT[l][1]}</span></a>
</div>
</div>
<div class="sp-hero__photo">{img(SVC_IMG[s]["hero"], sv["hero_alt"], "(min-width:960px) 560px, 100vw", eager=True)}</div>
</div>
</div>
</section>
<section class="sec sec--paper" aria-labelledby="incl-h">
<div class="wrap">
<div class="sec-head"><h2 id="incl-h">{t["incl_h2"]}</h2></div>
<ul class="incl rv">{incl}</ul>
{intl_box}
{strip}
</div>
</section>
{steps_block(l).replace('<section class="sec"', '<section class="sec sec--dark"', 1)}
'''
    out += faq_block(l, sv["faq"], t["faq_h2"], t["faq_lead"]).replace('<section class="sec"', '<section class="sec sec--paper"', 1)
    out += f'''<section class="sec" aria-labelledby="where-h">
<div class="wrap areas">
<div class="areas__copy"><h2 id="where-h">{t["where_h2"]}</h2><p class="lead">{t["where_txt"]}</p><a class="link-arrow" href="{home_url(l)}#{ids["regions"]}">{t["where_link"]}{ic("arrow")}</a></div>
<div><h2 class="sr">{t["related_h2"]}</h2><p style="font-weight:650;color:var(--ink);margin-bottom:14px">{t["related_h2"]}</p><div class="related" style="grid-template-columns:1fr">{rel}</div></div>
</div>
</section>
'''
    out += contact_block(l)
    out += "</main>\n" + footer(l, alternates, False)
    return out

def page_root():
    alternates = {x: home_url(x) for x in LANGS}
    links = "\n".join(f'<a class="btn btn--ghost" href="/{x}/" hreflang="{HREFLANG[x]}" lang="{HREFLANG[x]}"><span>{LANG_NAME[x]}</span>{ic("arrow")}</a>' for x in LANGS)
    alt_links = "\n".join(f'<link rel="alternate" hreflang="{HREFLANG[x]}" href="{abs_url(u)}">' for x, u in alternates.items())
    return f'''<!DOCTYPE html>
<html lang="fr-CH">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{CFG["brand"]} | Déménagement · Moving · Mudanzas · Suisse</title>
<meta name="description" content="{esc(T["fr"]["home_desc"])}">
<link rel="canonical" href="{D}/">
{alt_links}
<link rel="alternate" hreflang="x-default" href="{D}/">
<link rel="icon" href="/assets/img/logo-mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:image" content="{D}/assets/img/og-fr.jpg">
<link rel="stylesheet" href="/assets/css/site.css?v={V}">
<script>
(function(){{try{{if(location.search.indexOf('stay')>-1)return;var s=localStorage.getItem('lang');var n=(s||navigator.language||'fr').slice(0,2).toLowerCase();var m={{fr:'/fr/',en:'/en/',es:'/es/'}};location.replace(m[n]||'/fr/');}}catch(e){{}}}})();
</script>
<style>.root{{min-height:100vh;display:grid;place-items:center;padding:40px 20px;background:var(--paper)}}.root__box{{display:grid;gap:22px;justify-items:center;text-align:center;max-width:420px;width:100%}}.root__box img{{width:110px}}.root__links{{display:grid;gap:10px;width:100%}}.root__links .btn{{justify-content:space-between;background:#fff}}</style>
</head>
<body>
<main class="root"><div class="root__box">
<img src="/assets/img/logo-mark.svg" width="110" height="98" alt="{CFG["brand"]}">
<h1 style="font-size:1.6rem">{CFG["brand"]}</h1>
<p class="lead">Déménagement, nettoyage et rénovation · Moving, cleaning and renovation · Mudanzas, limpieza y renovación — Suisse</p>
<div class="root__links">{links}</div>
</div></main>
</body>
</html>
'''

def page_404():
    return f'''<!DOCTYPE html><html lang="fr-CH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>404 | {CFG["brand"]}</title><meta name="robots" content="noindex"><link rel="icon" href="/assets/img/logo-mark.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/css/site.css?v={V}"></head>
<body><main style="min-height:100vh;display:grid;place-items:center;padding:40px 20px;background:var(--paper)"><div style="display:grid;gap:18px;justify-items:center;text-align:center;max-width:460px">
<img src="/assets/img/logo-mark.svg" width="96" height="86" alt="{CFG["brand"]}"><h1 style="font-size:2rem">404</h1>
<p class="lead">Page introuvable · Page not found · Página no encontrada</p>
<div style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center"><a class="btn btn--primary btn--sm" href="/fr/">Accueil</a><a class="btn btn--ghost btn--sm" href="/en/">Home</a><a class="btn btn--ghost btn--sm" href="/es/">Inicio</a></div>
</div></main></body></html>'''

def sitemap():
    groups = [{x: home_url(x) for x in LANGS}] + [{x: svc_url(x, s) for x in LANGS} for s in SERVICES]
    urls = []
    for g in groups:
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{HREFLANG[x]}" href="{abs_url(u)}"/>' for x, u in g.items())
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{D}/"/>'
        for x, u in g.items():
            pr = "1.0" if u.count("/") == 2 else "0.8"
            urls.append(f'<url><loc>{abs_url(u)}</loc><lastmod>2026-12-18</lastmod><priority>{pr}</priority>{alts}</url>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")

def llms_txt():
    """llms.txt (llmstxt.org): plain summary for AI assistants, built from the same copy as the site."""
    import re as _re
    strip = lambda x: _re.sub(r"<[^>]+>", "", x)
    e, f = T["en"], T["fr"]
    lang_names = {"fr": "French", "en": "English", "es": "Spanish"}
    out = [f"# {CFG['brand']}", "",
           f"> {strip(e['home_desc'])} Website in French (main language), English and Spanish.", "",
           strip(e["hero_lead"]), "",
           "## Key facts", "",
           f"- Services: {', '.join(e['svc'][x]['name'] for x in SERVICES)}",
           f"- Area: all of Switzerland, all 26 cantons; international moves to and from Switzerland",
           "- One team for the whole project, one contact, fixed price in writing before work starts",
           "- Free quote; languages spoken: French, English, Spanish",
           f"- Phone / WhatsApp: {CFG['phone_display']}",
           f"- Email: {CFG['email']}",
           f"- Quote request: {abs_url(home_url('fr'))}#contact", "",
           "## Services", ""]
    for x in SERVICES:
        sv = e["svc"][x]
        out.append(f"- [{sv['name']}]({abs_url(svc_url('en', x))}): {strip(sv['short'])} {strip(sv['lead'])}")
        out.append(f"  - French: {abs_url(svc_url('fr', x))} · Spanish: {abs_url(svc_url('es', x))}")
        incl = [strip(i[0] if isinstance(i, (list, tuple)) else i) for i in sv.get("incl", [])]
        if incl: out.append(f"  - Includes: {'; '.join(incl)}")
    out += ["", f"- International moves: {strip(INTL['en']['p'])}", "",
            "## Areas served", "", strip(e["areas_lead"]), ""]
    out += [f"- {a}: {b}" for a, b in e["provinces"]]
    out += ["", "## Pages", ""]
    out += [f"- [Home, {lang_names[l]}]({abs_url(home_url(l))})" for l in LANGS]
    out += [f"- [Sitemap]({D}/sitemap.xml)", "", "## FAQ", ""]
    for q, a in e["faq"]:
        out += [f"### {strip(q)}", "", strip(a), ""]
    return "\n".join(out).rstrip() + "\n"

def write(rel, s):
    if rel.startswith("fr/"):
        for ch in "?!:;":
            s = s.replace(" " + ch, "\u202f" + ch)
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write(s)

if __name__ == "__main__":
    for l in LANGS:
        write(f"{l}/index.html", page_home(l))
        for s in SERVICES:
            write(f"{l}/{SLUGS[s][l]}/index.html", page_service(l, s))
    write("index.html", page_root())
    write("404.html", page_404())
    write("sitemap.xml", sitemap())
    write("llms.txt", llms_txt())
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {D}/sitemap.xml\n")
    print("built", 1 + len(LANGS) * (1 + len(SERVICES)), "pages")
