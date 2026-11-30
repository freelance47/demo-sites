"""Два дополнительных шаблона демо-сайтов: «Минимализм» и «Премиум тёмный».

Используются генератором gen_templates.py. Данные салона приходят из JSON-карточки.
"""
import html
import json

E = html.escape


def price_html(s, cls="price"):
    if s.get("price") is None:
        return f'<span class="{cls} ask">цена по запросу</span>'
    p = f"{s['price']:,}".replace(",", " ")
    pre = "от " if s.get("from") else ""
    suf = f" {s['suf']}" if s.get("suf") else ""
    return f'<span class="{cls}">{pre}{p} ₽{suf}</span>'


TG = '<svg viewBox="0 0 24 24" width="18" height="18"><path fill="currentColor" d="M21.94 4.3 18.7 19.6c-.24 1.08-.88 1.35-1.78.84l-4.92-3.63-2.37 2.29c-.26.26-.48.48-.99.48l.35-5.02 9.13-8.25c.4-.35-.09-.55-.61-.2L6.2 13.2l-4.86-1.52c-1.06-.33-1.08-1.06.22-1.57L20.55 2.9c.88-.33 1.65.2 1.39 1.4Z"/></svg>'


def demo_bits(name):
    modal = f'''<div class="demo-modal" id="demo-modal"><div class="demo-box">
  <h3>Здесь будет онлайн-запись</h3>
  <p>Это демо-версия сайта. В рабочей версии кнопка откроет Telegram-бота салона «{E(name)}»: клиент выберет услугу, день и свободное время, а администратор сразу получит уведомление.</p>
  <div class="row"><a class="b-tg" href="https://t.me/lavanda1_salon_bot" target="_blank" rel="noopener">{TG} Пример бота</a><button class="b-close" data-close>Понятно</button></div>
</div></div>
<div class="demo-ribbon">Демо-версия сайта</div>'''
    css = '''
.demo-modal{position:fixed;inset:0;z-index:300;background:rgba(10,10,10,.6);backdrop-filter:blur(6px);display:none;place-items:center;padding:20px}
.demo-modal.open{display:grid}
.demo-box{background:#fff;color:#1a1a1a;border-radius:22px;padding:32px;max-width:440px;font-family:Inter,Manrope,system-ui,sans-serif}
.demo-box h3{font-size:24px;margin:0 0 10px;font-weight:700}
.demo-box p{color:#555;margin:0 0 20px;line-height:1.55}
.demo-box .row{display:flex;gap:10px;flex-wrap:wrap}
.b-tg{display:inline-flex;align-items:center;gap:8px;background:#2aabee;color:#fff;padding:12px 18px;border-radius:999px;font-weight:600;text-decoration:none}
.b-close{border:1.5px solid #ddd;background:#fff;padding:12px 18px;border-radius:999px;font-weight:600;cursor:pointer;font:inherit}
.demo-ribbon{position:fixed;left:14px;bottom:14px;z-index:90;background:#111;color:#fff;font:600 12px Inter,system-ui,sans-serif;padding:7px 13px;border-radius:999px;opacity:.9}
@media(max-width:700px){.demo-ribbon{bottom:auto;top:76px;left:auto;right:10px;font-size:11px}}'''
    js = '''
const modal=document.getElementById("demo-modal");
document.addEventListener("click",e=>{const a=e.target.closest("[data-book]");if(a){e.preventDefault();modal.classList.add("open");}if(e.target===modal||e.target.closest("[data-close]"))modal.classList.remove("open");});
const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add("in");io.unobserve(x.target);}}),{threshold:.12});
document.querySelectorAll(".rv").forEach(el=>io.observe(el));
setTimeout(()=>document.querySelectorAll(".rv").forEach(el=>el.classList.add("in")),3500);
window.lucide&&lucide.createIcons();'''
    return modal, css, js


def head(cfg, fonts):
    return f'''<!DOCTYPE html>
<html lang="ru"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Салон «{E(cfg["name"])}» · {E(cfg["title_tail"])}</title>
<meta name="robots" content="noindex, nofollow">
<meta name="description" content="Демо-версия сайта для салона «{E(cfg["name"])}».">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">'''


def tabs_and_services(cfg, card):
    tabs = "".join(f'<button class="tab{" on" if i == 0 else ""}" data-cat="{c}">{E(l)}</button>' for i, (c, l) in enumerate(cfg["tabs"]))
    groups = ""
    for i, (c, l) in enumerate(cfg["tabs"]):
        items = "".join(card(s) for s in cfg["services"] if s["cat"] == c)
        groups += f'<div class="grp{" on" if i == 0 else ""}" data-cat="{c}">{items}</div>'
    js = '''document.querySelectorAll(".tab").forEach(t=>t.addEventListener("click",()=>{document.querySelectorAll(".tab").forEach(x=>x.classList.toggle("on",x===t));document.querySelectorAll(".grp").forEach(g=>g.classList.toggle("on",g.dataset.cat===t.dataset.cat));}));'''
    return tabs, groups, js


# ======================================================================
#  ШАБЛОН «МИНИМАЛИЗМ»
# ======================================================================
def render_minimal(cfg):
    a = cfg["accent"]
    ph = cfg["photos"]
    modal, demo_css, demo_js = demo_bits(cfg["name"])

    def card(s):
        return f'''<div class="row-s"><div class="row-l"><b>{E(s["name"])}</b><span>{E(s.get("note", ""))}</span></div><div class="dots"></div>{price_html(s)}<a class="mini-b" href="#" data-book>Записаться</a></div>'''

    tabs, groups, tabs_js = tabs_and_services(cfg, card)
    feats = "".join(f'<div class="feat rv"><i data-lucide="{ic}"></i><b>{E(t)}</b><span>{E(d)}</span></div>' for ic, t, d in cfg["features"])
    stats = "".join(f'<div><b>{E(b)}</b><span>{E(t)}</span></div>' for b, t in cfg["hero_meta"])
    revs = "".join(f'<figure class="rev rv"><blockquote>{E(t)}</blockquote><figcaption>Гостья салона · отзыв на Яндекс Картах</figcaption></figure>' for _, t in cfg["reviews"])
    faq = "".join(f'<details class="rv"{" open" if i == 0 else ""}><summary>{E(q)}<i data-lucide="plus"></i></summary><p>{E(ans)}</p></details>' for i, (q, ans) in enumerate(cfg["faq"]))
    gal = "".join(f'<img class="rv" src="img/{g}.jpg" alt="" loading="lazy">' for g in ph["gallery"])
    ct = cfg["contacts"]
    tel = "+" + "".join(ch for ch in cfg["phone"] if ch.isdigit())
    h1 = cfg["h1"]
    special = ""
    if cfg.get("special"):
        sp = cfg["special"]
        special = f'''<section class="special"><div class="wrap sp-grid"><div class="rv"><p class="lab">{E(sp["label"])}</p><h2>{sp["h2"]}</h2><p class="lead">{E(sp["text"])}</p><a class="btn" href="#" data-book>{E(sp["button"])}</a></div><img class="rv" src="img/{sp["img"]}.jpg" alt=""></div></section>'''

    return head(cfg, "family=Inter+Tight:wght@500;600;700;800&family=Inter:wght@400;500;600") + f'''
<style>
:root{{--a:{a};--ink:#111;--mut:#6b6b6b;--line:#e8e8e8;--bg:#fff;--soft:{cfg["soft"]}}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth}}
body{{font-family:Inter,system-ui,sans-serif;color:var(--ink);background:var(--bg);line-height:1.6;-webkit-font-smoothing:antialiased}}
h1,h2,h3,.ttl{{font-family:"Inter Tight",Inter,sans-serif;letter-spacing:-.03em;line-height:1}}
a{{color:inherit;text-decoration:none}} img{{display:block;max-width:100%}}
.wrap{{width:min(1240px,100% - 48px);margin-inline:auto}}
.lab{{font-size:12px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--a);margin-bottom:18px}}
.btn{{display:inline-flex;align-items:center;gap:10px;background:var(--ink);color:#fff;padding:16px 28px;border-radius:999px;font-weight:600;transition:background .25s,transform .25s}}
.btn:hover{{background:var(--a);transform:translateY(-2px)}}
.btn.ghost{{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--ink)}}
.btn.ghost:hover{{background:var(--ink);color:#fff}}
header{{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.92);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}}
.nav{{display:flex;align-items:center;justify-content:space-between;height:72px;gap:20px}}
.logo{{font-family:"Inter Tight";font-weight:800;font-size:24px;letter-spacing:-.04em}}
.logo i{{color:var(--a);font-style:normal}}
.nav nav{{display:flex;gap:28px;font-size:14.5px;color:var(--mut)}}
.nav nav a:hover{{color:var(--ink)}}
.nav .r{{display:flex;align-items:center;gap:18px;font-weight:600;font-size:14.5px}}
.nav .btn{{padding:11px 20px;font-size:14px}}
.hero{{display:grid;grid-template-columns:1fr 1fr;min-height:calc(100vh - 72px);border-bottom:1px solid var(--line)}}
.hero-l{{display:flex;flex-direction:column;justify-content:center;padding:70px 64px 70px max(24px,calc((100vw - 1240px)/2))}}
.hero h1{{font-size:clamp(52px,7vw,108px);font-weight:800;margin-bottom:28px}}
.hero h1 span{{color:var(--a)}}
.hero p{{font-size:18px;color:var(--mut);max-width:460px;margin-bottom:36px}}
.hero .cta{{display:flex;gap:12px;flex-wrap:wrap}}
.rating{{display:inline-flex;align-items:center;gap:8px;font-size:14px;color:var(--mut);margin-bottom:30px}}
.rating b{{color:var(--ink)}} .rating .st{{color:#f5a623;letter-spacing:2px}}
.hero-r{{position:relative;overflow:hidden;background:var(--soft)}}
.hero-r img{{width:100%;height:100%;object-fit:cover;transform:scale(1.06);animation:zoom 2.4s cubic-bezier(.2,.8,.2,1) forwards}}
@keyframes zoom{{to{{transform:scale(1)}}}}
.hero-tag{{position:absolute;left:24px;bottom:24px;background:#fff;border-radius:18px;padding:16px 20px;box-shadow:0 20px 50px -20px rgba(0,0,0,.35);font-size:14px}}
.hero-tag b{{display:block;font-family:"Inter Tight";font-size:20px}}
.stats{{display:grid;grid-template-columns:repeat(3,1fr);border-bottom:1px solid var(--line)}}
.stats div{{padding:34px 24px;border-right:1px solid var(--line);text-align:center}}
.stats div:last-child{{border-right:none}}
.stats b{{display:block;font-family:"Inter Tight";font-size:44px;font-weight:700;letter-spacing:-.04em}}
.stats span{{color:var(--mut);font-size:14px}}
section{{padding:110px 0}}
.h2{{font-size:clamp(38px,5vw,68px);font-weight:700;margin-bottom:22px}}
.lead{{color:var(--mut);font-size:17.5px;max-width:560px}}
.about{{display:grid;grid-template-columns:1fr 1fr;gap:70px;align-items:center}}
.about-ph{{display:grid;grid-template-columns:1.2fr 1fr;gap:14px}}
.about-ph img{{width:100%;height:100%;object-fit:cover;border-radius:18px}}
.about-ph img:first-child{{grid-row:span 2;aspect-ratio:3/4.2}}
.about-ph img:not(:first-child){{aspect-ratio:1}}
.feats{{display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:40px}}
.feat svg{{width:26px;height:26px;color:var(--a);margin-bottom:10px}}
.feat b{{display:block;font-size:16px}} .feat span{{color:var(--mut);font-size:14.5px}}
.svc-head{{display:flex;justify-content:space-between;align-items:end;gap:30px;flex-wrap:wrap;margin-bottom:40px}}
.tabs{{display:flex;gap:28px;border-bottom:1px solid var(--line);margin-bottom:10px;overflow-x:auto}}
.tab{{background:none;border:none;font:600 16px Inter,sans-serif;color:var(--mut);padding:0 0 14px;cursor:pointer;border-bottom:2px solid transparent;white-space:nowrap}}
.tab.on{{color:var(--ink);border-color:var(--a)}}
.grp{{display:none}} .grp.on{{display:block;animation:fu .45s both}}
@keyframes fu{{from{{opacity:0;transform:translateY(10px)}}}}
.row-s{{display:flex;align-items:center;gap:18px;padding:24px 0;border-bottom:1px solid var(--line)}}
.row-l b{{display:block;font-size:18px;font-weight:600}} .row-l span{{color:var(--mut);font-size:14.5px}}
.dots{{flex:1;border-bottom:1.5px dotted #cfcfcf;transform:translateY(-6px);min-width:20px}}
.price{{font-family:"Inter Tight";font-size:24px;font-weight:700;white-space:nowrap}}
.price.ask{{font-family:Inter;font-size:14px;color:var(--mut);font-weight:500}}
.mini-b{{font-size:14px;font-weight:600;padding:9px 16px;border-radius:999px;box-shadow:inset 0 0 0 1.5px var(--line);white-space:nowrap;transition:.2s}}
.mini-b:hover{{background:var(--ink);color:#fff;box-shadow:none}}
.gallery{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}}
.gallery img{{width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:16px}}
.gallery img:nth-child(1),.gallery img:nth-child(4){{aspect-ratio:3/4}}
.revs{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}}
.rev{{background:var(--soft);border-radius:22px;padding:34px}}
.rev blockquote{{font-family:"Inter Tight";font-size:21px;line-height:1.35;letter-spacing:-.01em;margin-bottom:22px}}
.rev blockquote::before{{content:"“";display:block;font-size:64px;line-height:.6;color:var(--a);margin-bottom:12px}}
.rev figcaption{{color:var(--mut);font-size:13.5px}}
.special{{background:var(--soft)}}
.sp-grid{{display:grid;grid-template-columns:1fr 1fr;gap:70px;align-items:center}}
.sp-grid img{{border-radius:22px;width:100%;aspect-ratio:4/3;object-fit:cover}}
.sp-grid .lead{{margin-bottom:30px}}
.band{{background:var(--a);color:#fff;border-radius:32px;padding:80px 60px;display:flex;justify-content:space-between;align-items:center;gap:30px;flex-wrap:wrap}}
.band h2{{font-size:clamp(34px,4.6vw,60px);font-weight:700;max-width:640px}}
.band .btn{{background:#fff;color:var(--ink)}}
.faq-g{{display:grid;grid-template-columns:.8fr 1.2fr;gap:70px}}
details{{border-bottom:1px solid var(--line);padding:22px 0}}
summary{{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:20px;font-size:18px;font-weight:600}}
summary::-webkit-details-marker{{display:none}}
summary svg{{width:20px;color:var(--a);transition:transform .3s;flex-shrink:0}}
details[open] summary svg{{transform:rotate(45deg)}}
details p{{color:var(--mut);padding-top:10px}}
.ct{{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:stretch}}
.ct-list{{display:grid;gap:26px;align-content:start}}
.ct-list div span{{display:block;color:var(--mut);font-size:13px;text-transform:uppercase;letter-spacing:.12em;margin-bottom:4px}}
.ct-list div b{{font-family:"Inter Tight";font-size:26px;font-weight:600;letter-spacing:-.02em}}
.ct img{{border-radius:22px;width:100%;height:100%;min-height:340px;object-fit:cover}}
footer{{border-top:1px solid var(--line);padding:40px 0 50px;color:var(--mut);font-size:14px}}
.foot{{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}}
.mbar{{display:none}}
.rv{{opacity:0;transform:translateY(26px);transition:opacity .8s,transform .8s}}
.rv.in{{opacity:1;transform:none}}
@media(max-width:980px){{.hero,.about,.sp-grid,.faq-g,.ct{{grid-template-columns:1fr}}.hero-l{{padding:48px 24px}}.hero-r{{min-height:420px}}.nav nav{{display:none}}.revs{{grid-template-columns:1fr}}.gallery{{grid-template-columns:repeat(2,1fr)}}.about{{gap:40px}}}}
@media(max-width:640px){{section{{padding:76px 0}}.wrap{{width:calc(100% - 36px)}}.nav .r a:not(.btn){{display:none}}.nav .btn{{display:none}}.stats b{{font-size:30px}}.stats div{{padding:24px 8px}}.feats{{grid-template-columns:1fr}}.row-s{{flex-wrap:wrap;gap:8px 14px}}.dots{{display:none}}.row-l{{width:100%}}.band{{padding:50px 28px}}
.mbar{{display:flex;position:fixed;left:12px;right:12px;bottom:12px;z-index:60;gap:10px}}.mbar a{{flex:1;text-align:center;background:var(--ink);color:#fff;padding:15px;border-radius:999px;font-weight:600}}.mbar a.c{{flex:0 0 56px;background:#fff;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--ink)}}body{{padding-bottom:84px}}}}
{demo_css}
</style></head><body>
<header><div class="wrap nav">
  <a class="logo" href="#">{E(cfg["name"])}<i>.</i></a>
  <nav><a href="#services">Услуги и цены</a><a href="#about">О салоне</a><a href="#reviews">Отзывы</a><a href="#contacts">Контакты</a></nav>
  <div class="r"><a href="tel:{tel}">{E(cfg["phone"])}</a><a class="btn" href="#" data-book>Записаться</a></div>
</div></header>
<section class="hero" style="padding:0">
  <div class="hero-l">
    <div class="rating"><span class="st">★★★★★</span><b>{E(cfg["rating"])}</b> · {E(cfg["rating_text"])}</div>
    <h1>{E(h1[0])}<br><span>{E(h1[1])}</span></h1>
    <p>{E(cfg["hero_text"])}</p>
    <div class="cta"><a class="btn" href="#" data-book>Записаться онлайн</a><a class="btn ghost" href="#services">Цены</a></div>
  </div>
  <div class="hero-r"><img src="img/{ph["hero"]}.jpg" alt=""><div class="hero-tag"><b>{E(ct["hours_short"])}</b>{E(ct["addr_sub"])}</div></div>
</section>
<div class="stats">{stats}</div>

<section id="services"><div class="wrap">
  <div class="svc-head rv"><div><p class="lab">Услуги и цены</p><h2 class="h2">Прайс</h2></div><p class="lead">Цены из нашего актуального прайса на Яндекс Картах. Точную стоимость подскажет администратор.</p></div>
  <div class="tabs rv">{tabs}</div>
  {groups}
</div></section>

<section id="about" style="padding-top:0"><div class="wrap about">
  <div class="about-ph rv"><img src="img/{ph["about"][0]}.jpg" alt=""><img src="img/{ph["about"][1]}.jpg" alt=""><img src="img/{ph["about"][2]}.jpg" alt=""></div>
  <div><p class="lab rv">О салоне</p><h2 class="h2 rv">{cfg["about_h2"]}</h2><p class="lead rv">{E(cfg["about_lead"])}</p><div class="feats">{feats}</div></div>
</div></section>

{special}

<section><div class="wrap"><div class="gallery">{gal}</div></div></section>

<section id="reviews" style="padding-top:0"><div class="wrap">
  <p class="lab rv">Отзывы</p><h2 class="h2 rv">Что говорят гости</h2><p class="lead rv" style="margin-bottom:44px">{E(cfg["reviews_lead"])}</p>
  <div class="revs">{revs}</div>
</div></section>

<section style="padding-top:0"><div class="wrap"><div class="band rv"><h2>Запишитесь онлайн за&nbsp;30&nbsp;секунд</h2><a class="btn" href="#" data-book>{TG} Записаться</a></div></div></section>

<section style="padding-top:0"><div class="wrap faq-g">
  <div><p class="lab rv">Вопросы</p><h2 class="h2 rv">Частые вопросы</h2></div>
  <div>{faq}</div>
</div></section>

<section id="contacts" style="padding-top:0"><div class="wrap ct">
  <div class="ct-list rv">
    <p class="lab">Контакты</p>
    <div><span>Адрес</span><b>{E(ct["addr"])}</b></div>
    <div><span>Метро</span><b>{E(ct["addr_sub"])}</b></div>
    <div><span>Телефон</span><b><a href="tel:{tel}">{E(cfg["phone"])}</a></b></div>
    <div><span>Часы работы</span><b>{E(ct["hours"])}</b></div>
    <a class="btn" href="#" data-book style="justify-self:start">Записаться онлайн</a>
  </div>
  <img class="rv" src="img/{ph["contacts"]}.jpg" alt="">
</div></section>

<footer><div class="wrap foot"><span><b style="color:#111">{E(cfg["name"])}.</b> {E(cfg["footer_text"])}</span><span>Демо-версия сайта для салона «{E(cfg["name"])}». Не является официальным сайтом. Фото временные, Pexels.</span></div></footer>
<div class="mbar"><a class="c" href="tel:{tel}" aria-label="Позвонить"><i data-lucide="phone"></i></a><a href="#" data-book>Записаться онлайн</a></div>
{modal}
<script src="vendor/lucide.min.js"></script>
<script>{tabs_js}{demo_js}</script>
</body></html>'''


# ======================================================================
#  ШАБЛОН «ПРЕМИУМ ТЁМНЫЙ»
# ======================================================================
def render_dark(cfg):
    g = cfg["accent"]
    ph = cfg["photos"]
    modal, demo_css, demo_js = demo_bits(cfg["name"])

    def card(s):
        img = f'<img src="img/{s["img"]}.jpg" alt="" loading="lazy">' if s.get("img") else ""
        return f'''<article class="card">{img}<div class="cb"><h3>{E(s["name"])}</h3><p>{E(s.get("note", ""))}</p><div class="cf">{price_html(s, "gp")}<a href="#" data-book>Записаться</a></div></div></article>'''

    tabs, groups, tabs_js = tabs_and_services(cfg, card)
    feats = "".join(f'<div class="feat rv"><i data-lucide="{ic}"></i><div><b>{E(t)}</b><span>{E(d)}</span></div></div>' for ic, t, d in cfg["features"])
    stats = "".join(f'<div class="rv"><b>{E(b)}</b><span>{E(t)}</span></div>' for b, t in cfg["hero_meta"])
    revs = "".join(f'<figure class="rev rv"><div class="st">★★★★★</div><blockquote>{E(t)}</blockquote><figcaption>Гостья салона · Яндекс Карты</figcaption></figure>' for _, t in cfg["reviews"])
    faq = "".join(f'<details class="rv"{" open" if i == 0 else ""}><summary>{E(q)}<span>+</span></summary><p>{E(ans)}</p></details>' for i, (q, ans) in enumerate(cfg["faq"]))
    gal = "".join(f'<img class="rv" src="img/{x}.jpg" alt="" loading="lazy">' for x in ph["gallery"])
    marquee = " ✦ ".join(cfg["marquee"]) + " ✦ "
    ct = cfg["contacts"]
    tel = "+" + "".join(ch for ch in cfg["phone"] if ch.isdigit())
    h1 = cfg["h1"]
    special = ""
    if cfg.get("special"):
        sp = cfg["special"]
        special = f'''<section class="special"><div class="wrap sp"><img class="rv" src="img/{sp["img"]}.jpg" alt=""><div class="rv"><p class="lab">{E(sp["label"])}</p><h2 class="h2">{sp["h2"]}</h2><p class="lead">{E(sp["text"])}</p><a class="btn" href="#" data-book>{E(sp["button"])}</a></div></div></section>'''

    return head(cfg, "family=Playfair+Display:ital,wght@0,500;0,600;1,500&family=Manrope:wght@400;500;600;700") + f'''
<style>
:root{{--g:{g};--bg:#0e0c0b;--bg2:#171412;--ink:#f3ede4;--mut:#a89f93;--line:rgba(255,255,255,.09)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth}}
body{{font-family:Manrope,system-ui,sans-serif;background:var(--bg);color:var(--ink);line-height:1.65;-webkit-font-smoothing:antialiased}}
h1,h2,h3{{font-family:"Playfair Display",Georgia,serif;font-weight:500;line-height:1.05}}
em{{font-style:italic;color:var(--g)}}
a{{color:inherit;text-decoration:none}} img{{display:block;max-width:100%}}
.wrap{{width:min(1200px,100% - 48px);margin-inline:auto}}
.lab{{display:flex;align-items:center;gap:14px;font-size:12px;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:var(--g);margin-bottom:20px}}
.lab::before{{content:"";width:34px;height:1px;background:var(--g)}}
.btn{{display:inline-flex;align-items:center;gap:10px;padding:16px 30px;border:1px solid var(--g);color:var(--g);font-weight:600;letter-spacing:.06em;text-transform:uppercase;font-size:13px;transition:.3s}}
.btn:hover{{background:var(--g);color:#111}}
.btn.fill{{background:var(--g);color:#111}}
.btn.fill:hover{{background:transparent;color:var(--g)}}
header{{position:fixed;inset:0 0 auto;z-index:50;transition:background .3s}}
header.sc{{background:rgba(14,12,11,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}}
.nav{{display:flex;align-items:center;justify-content:space-between;height:84px}}
.logo{{font-family:"Playfair Display";font-size:28px;font-style:italic;color:var(--ink)}}
.nav nav{{display:flex;gap:34px;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--mut)}}
.nav nav a:hover{{color:var(--g)}}
.nav .btn{{padding:11px 20px}}
.hero{{position:relative;min-height:100vh;display:grid;place-items:center;text-align:center;overflow:hidden}}
.hero>img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.08);animation:z 3s ease forwards}}
@keyframes z{{to{{transform:scale(1)}}}}
.hero::after{{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at center,rgba(14,12,11,.25),rgba(14,12,11,.78) 80%),linear-gradient(180deg,rgba(14,12,11,.25) 60%,var(--bg))}}
.hero-c{{position:relative;z-index:2;padding:120px 24px 80px}}
.hero .rating{{font-size:13px;letter-spacing:.2em;text-transform:uppercase;color:var(--mut);margin-bottom:28px}}
.hero .rating b{{color:var(--g)}}
.hero h1{{font-size:clamp(54px,8.5vw,128px);margin-bottom:26px}}
.hero p{{max-width:560px;margin:0 auto 40px;color:#d8cfc3;font-size:18px}}
.hero .cta{{display:flex;gap:14px;justify-content:center;flex-wrap:wrap}}
.marq{{border-block:1px solid var(--line);overflow:hidden;padding:20px 0;white-space:nowrap}}
.marq div{{display:inline-block;animation:m 40s linear infinite;font-family:"Playfair Display";font-style:italic;font-size:26px;color:var(--g)}}
@keyframes m{{to{{transform:translateX(-50%)}}}}
section{{padding:120px 0}}
.h2{{font-size:clamp(40px,5.2vw,72px);margin-bottom:22px}}
.lead{{color:var(--mut);font-size:17px;max-width:540px}}
.about{{display:grid;grid-template-columns:.95fr 1.05fr;gap:80px;align-items:center}}
.about-img{{position:relative}}
.about-img img{{width:100%;aspect-ratio:4/5;object-fit:cover}}
.about-img::after{{content:"";position:absolute;inset:22px -22px -22px 22px;border:1px solid var(--g);z-index:-1}}
.feats{{display:grid;gap:22px;margin-top:40px}}
.feat{{display:flex;gap:18px;align-items:flex-start;padding-bottom:22px;border-bottom:1px solid var(--line)}}
.feat svg{{width:24px;height:24px;color:var(--g);flex-shrink:0;margin-top:3px}}
.feat b{{display:block;font-size:17px}} .feat span{{color:var(--mut);font-size:14.5px}}
.stats{{display:grid;grid-template-columns:repeat(3,1fr);border:1px solid var(--line)}}
.stats div{{padding:40px 20px;text-align:center;border-right:1px solid var(--line)}}
.stats div:last-child{{border:none}}
.stats b{{display:block;font-family:"Playfair Display";font-size:52px;color:var(--g);line-height:1.1}}
.stats span{{color:var(--mut);font-size:13px;letter-spacing:.14em;text-transform:uppercase}}
.svc{{background:var(--bg2)}}
.svc-top{{display:flex;justify-content:space-between;align-items:end;gap:30px;flex-wrap:wrap;margin-bottom:46px}}
.tabs{{display:flex;gap:8px;flex-wrap:wrap}}
.tab{{background:transparent;border:1px solid var(--line);color:var(--mut);padding:11px 20px;font:600 13px Manrope;letter-spacing:.1em;text-transform:uppercase;cursor:pointer;transition:.25s}}
.tab.on{{border-color:var(--g);color:var(--g)}}
.grp{{display:none;grid-template-columns:repeat(3,1fr);gap:24px}}
.grp.on{{display:grid;animation:fu .5s both}}
@keyframes fu{{from{{opacity:0;transform:translateY(14px)}}}}
.card{{background:var(--bg);border:1px solid var(--line);display:flex;flex-direction:column;transition:border-color .3s,transform .3s}}
.card:hover{{border-color:rgba(201,166,107,.5);transform:translateY(-4px)}}
.card img{{width:100%;aspect-ratio:4/3;object-fit:cover;filter:saturate(.9) brightness(.92)}}
.cb{{padding:26px;display:flex;flex-direction:column;gap:10px;flex:1}}
.cb h3{{font-size:25px}}
.cb p{{color:var(--mut);font-size:14.5px;flex:1}}
.cf{{display:flex;justify-content:space-between;align-items:center;padding-top:16px;border-top:1px solid var(--line)}}
.gp{{font-family:"Playfair Display";font-size:26px;color:var(--g)}}
.gp.ask{{font-family:Manrope;font-size:13px;color:var(--mut);letter-spacing:.04em}}
.cf a{{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink);border-bottom:1px solid var(--g);padding-bottom:3px}}
.gallery{{columns:3 260px;column-gap:16px}}
.gallery img{{width:100%;margin-bottom:16px;filter:grayscale(.2);transition:filter .4s}}
.gallery img:hover{{filter:none}}
.special .sp{{display:grid;grid-template-columns:1fr 1fr;gap:80px;align-items:center}}
.special img{{width:100%;aspect-ratio:1;object-fit:cover}}
.special .lead{{margin-bottom:32px}}
.revs{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}}
.rev{{border:1px solid var(--line);padding:36px;background:var(--bg2)}}
.rev .st{{color:var(--g);letter-spacing:4px;margin-bottom:18px}}
.rev blockquote{{font-family:"Playfair Display";font-style:italic;font-size:20px;line-height:1.5;margin-bottom:20px}}
.rev figcaption{{color:var(--mut);font-size:13px}}
.cta-band{{text-align:center;border:1px solid var(--line);padding:90px 30px;background:radial-gradient(ellipse at center,rgba(201,166,107,.12),transparent 70%)}}
.cta-band h2{{font-size:clamp(38px,5vw,66px);margin-bottom:30px}}
.faq-g{{display:grid;grid-template-columns:.8fr 1.2fr;gap:80px}}
details{{border-bottom:1px solid var(--line)}}
summary{{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:20px;font-family:"Playfair Display";font-size:23px;padding:24px 0}}
summary::-webkit-details-marker{{display:none}}
summary span{{color:var(--g);font-family:Manrope;transition:transform .3s}}
details[open] summary span{{transform:rotate(45deg)}}
details p{{color:var(--mut);padding-bottom:24px}}
.ct{{display:grid;grid-template-columns:1fr 1fr;gap:0;border:1px solid var(--line)}}
.ct-l{{padding:56px;display:grid;gap:28px;align-content:start}}
.ct-l span{{display:block;color:var(--g);font-size:12px;letter-spacing:.2em;text-transform:uppercase;margin-bottom:4px}}
.ct-l b{{font-family:"Playfair Display";font-size:26px;font-weight:500}}
.ct img{{width:100%;height:100%;min-height:380px;object-fit:cover}}
footer{{padding:50px 0;border-top:1px solid var(--line);color:var(--mut);font-size:13.5px}}
.foot{{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}}
.foot .logo{{font-size:24px}}
.mbar{{display:none}}
.rv{{opacity:0;transform:translateY(30px);transition:opacity 1s,transform 1s}}
.rv.in{{opacity:1;transform:none}}
@media(max-width:980px){{.about,.special .sp,.faq-g,.ct{{grid-template-columns:1fr}}.grp.on{{grid-template-columns:repeat(2,1fr)}}.revs{{grid-template-columns:1fr}}.nav nav{{display:none}}.about{{gap:56px}}.about-img::after{{display:none}}}}
@media(max-width:640px){{section{{padding:80px 0}}.wrap{{width:calc(100% - 36px)}}.grp.on{{grid-template-columns:1fr}}.nav .btn{{display:none}}.stats b{{font-size:34px}}.stats div{{padding:26px 6px}}.ct-l{{padding:34px 24px}}
.mbar{{display:flex;position:fixed;left:12px;right:12px;bottom:12px;z-index:60;gap:10px}}.mbar a{{flex:1;text-align:center;background:var(--g);color:#111;padding:15px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:13px}}.mbar a.c{{flex:0 0 56px;background:var(--bg2);color:var(--g);border:1px solid var(--g)}}body{{padding-bottom:84px}}}}
{demo_css}
</style></head><body>
<header id="hd"><div class="wrap nav">
  <a class="logo" href="#">{E(cfg["name"])}</a>
  <nav><a href="#about">О салоне</a><a href="#services">Услуги</a><a href="#reviews">Отзывы</a><a href="#contacts">Контакты</a></nav>
  <a class="btn" href="#" data-book>Записаться</a>
</div></header>
<section class="hero" style="padding:0"><img src="img/{ph["hero"]}.jpg" alt="">
  <div class="hero-c"><p class="rating">★ <b>{E(cfg["rating"])}</b> · {E(cfg["rating_text"])}</p>
  <h1>{E(h1[0])}<br><em>{E(h1[1])}</em></h1>
  <p>{E(cfg["hero_text"])}</p>
  <div class="cta"><a class="btn fill" href="#" data-book>Записаться онлайн</a><a class="btn" href="#services">Услуги и цены</a></div></div>
</section>
<div class="marq"><div>{E(marquee * 6)}</div></div>

<section id="about"><div class="wrap about">
  <div class="about-img rv"><img src="img/{ph["about"][0]}.jpg" alt=""></div>
  <div><p class="lab rv">О салоне</p><h2 class="h2 rv">{cfg["about_h2"]}</h2><p class="lead rv">{E(cfg["about_lead"])}</p><div class="feats">{feats}</div></div>
</div></section>

<section style="padding-top:0"><div class="wrap"><div class="stats">{stats}</div></div></section>

<section id="services" class="svc"><div class="wrap">
  <div class="svc-top"><div><p class="lab rv">Услуги и цены</p><h2 class="h2 rv">Наши <em>услуги</em></h2></div><div class="tabs rv">{tabs}</div></div>
  {groups}
</div></section>

{special}

<section style="padding-bottom:0"><div class="wrap"><p class="lab rv">Атмосфера</p><h2 class="h2 rv" style="margin-bottom:46px">Детали, которые <em>запоминаются</em></h2><div class="gallery">{gal}</div></div></section>

<section id="reviews"><div class="wrap">
  <p class="lab rv">Отзывы</p><h2 class="h2 rv">Нам <em>доверяют</em></h2><p class="lead rv" style="margin-bottom:46px">{E(cfg["reviews_lead"])}</p>
  <div class="revs">{revs}</div>
</div></section>

<section style="padding-top:0"><div class="wrap"><div class="cta-band rv"><p class="lab" style="justify-content:center">Онлайн-запись 24/7</p><h2>Ваше время <em>для себя</em></h2><a class="btn fill" href="#" data-book>{TG} Записаться</a></div></div></section>

<section style="padding-top:0"><div class="wrap faq-g"><div><p class="lab rv">Вопросы</p><h2 class="h2 rv">Частые <em>вопросы</em></h2></div><div>{faq}</div></div></section>

<section id="contacts" style="padding-top:0"><div class="wrap ct rv">
  <div class="ct-l">
    <div><span>Адрес</span><b>{E(ct["addr"])}</b></div>
    <div><span>Метро</span><b>{E(ct["addr_sub"])}</b></div>
    <div><span>Телефон</span><b><a href="tel:{tel}">{E(cfg["phone"])}</a></b></div>
    <div><span>Часы работы</span><b>{E(ct["hours"])}</b></div>
    <a class="btn fill" href="#" data-book style="justify-self:start">Записаться</a>
  </div>
  <img src="img/{ph["contacts"]}.jpg" alt="">
</div></section>

<footer><div class="wrap foot"><span class="logo">{E(cfg["name"])}</span><span>Демо-версия сайта для салона «{E(cfg["name"])}». Не является официальным сайтом. Фото временные, Pexels.</span></div></footer>
<div class="mbar"><a class="c" href="tel:{tel}" aria-label="Позвонить"><i data-lucide="phone"></i></a><a href="#" data-book>Записаться</a></div>
{modal}
<script src="vendor/lucide.min.js"></script>
<script>{tabs_js}
const hd=document.getElementById("hd");addEventListener("scroll",()=>hd.classList.toggle("sc",scrollY>40),{{passive:true}});
{demo_js}</script>
</body></html>'''
