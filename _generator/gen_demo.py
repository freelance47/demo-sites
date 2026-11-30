"""Генератор демо-сайтов для салонов.

Берёт шаблон «Лаванды» (C:\\Yan\\Projects\\lavanda_site) и данные салона из JSON,
собирает папку C:\\Yan\\Projects\\demos\\<slug>\\ с готовым сайтом.

Запуск:  python gen_demo.py configs\\ptichka.json
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = Path(r"C:\Yan\Projects\lavanda_site")
OUT = ROOT.parent


def fmt_price(n: int) -> str:
    return f"{n:,}".replace(",", " ")


def build(cfg: dict) -> Path:
    s = (BASE / "index.html").read_text(encoding="utf-8")

    def rep(a, b, count=1):
        nonlocal s
        n = s.count(a)
        assert n == count, f"нашлось {n} раз(а): {a[:70]!r}"
        s = s.replace(a, b)

    name, city = cfg["name"], cfg["area_in"]  # «Птичка», «в Коммунарке»

    # --- meta и цвета ---
    rep('<title>Салон красоты «Лаванда» · маникюр, брови, ресницы, стрижки</title>',
        f'<title>Салон красоты «{name}» · {cfg["title_tail"]}</title>\n<meta name="robots" content="noindex, nofollow">')
    s = re.sub(r'<meta name="description" content="[^"]*">',
               f'<meta name="description" content="Демо-версия сайта для салона красоты «{name}».">', s, count=1)
    pal = cfg["palette"]
    for k, old in [("c900", "#2b2142"), ("c800", "#3b2f5c"), ("c700", "#5b4a8a"), ("c500", "#8b7bc4"),
                   ("c300", "#cbc1e9"), ("c100", "#f2eefb")]:
        s = s.replace(old, pal[k])
    for old in ("#b9afd6", "#cfc7e6", "#ddd5f0", "#e1d9f4"):
        s = s.replace(old, pal["light"])

    # --- стили для демо ---
    rep("  /* Mobile bottom bar */", """  .hero-grid > div { min-width: 0; }
  .hero h1 { font-size: clamp(50px, 6.6vw, 96px); }
  .demo-modal { position: fixed; inset: 0; z-index: 300; background: rgba(20, 12, 18, .6); backdrop-filter: blur(6px); display: none; place-items: center; padding: 20px; }
  .demo-modal.open { display: grid; animation: lbIn .25s; }
  .demo-box { background: #fff; border-radius: 26px; padding: 34px; max-width: 460px; box-shadow: var(--shadow); }
  .demo-box h3 { font-size: 30px; margin-bottom: 10px; }
  .demo-box p { color: var(--muted); margin-bottom: 22px; }
  .demo-box .row { display: flex; gap: 10px; flex-wrap: wrap; }
  .demo-ribbon { position: fixed; left: 16px; bottom: 16px; z-index: 70; background: var(--lav-900); color: #fff; font-size: 12.5px; font-weight: 600; padding: 8px 14px; border-radius: 999px; box-shadow: var(--shadow); }
  .svc-ico-top { padding: 26px 26px 0; color: var(--lav-700); }
  .svc-ico-top svg { width: 34px; height: 34px; }
  .svc-price small.suf { font-size: 15px; }
  @media (max-width: 640px) { .demo-ribbon { bottom: auto; left: auto; top: 92px; right: 10px; font-size: 11px; padding: 6px 11px; } }

  /* Mobile bottom bar */""")

    # --- шапка ---
    rep('<div class="topbar"><b>Скидка 10% на первый визит</b> по промокоду ПЕРВЫЙ · запись онлайн 24/7</div>',
        f'<div class="topbar">{cfg["topbar"]}</div>')
    rep('<a href="#" class="logo"><svg><use href="#leaf"/></svg>Лаванда</a>', f'<a href="#" class="logo"><svg><use href="#leaf"/></svg>{name}</a>')
    rep('<a href="#masters">Мастера</a>\n      <a href="#contacts">', '<a href="#reviews">Отзывы</a>\n      <a href="#contacts">')
    s = s.replace('+7 (900) 123-45-67', cfg["phone"]).replace('tel:+79001234567', "tel:+" + re.sub(r"\D", "", cfg["phone"]))

    # --- первый экран ---
    rep('<b>4,9</b> · более 1 200 довольных гостей', f'<b>{cfg["rating"]}</b> · {cfg["rating_text"]}')
    h = cfg["h1"]
    rep('<h1><span class="line"><span>Красота</span></span><span class="line"><span><em>без спешки</em></span></span><span class="line"><span>и ожидания</span></span></h1>',
        f'<h1><span class="line"><span>{h[0]}</span></span><span class="line"><span><em>{h[1]}</em></span></span><span class="line"><span>{h[2]}</span></span></h1>')
    rep('Маникюр, брови, ресницы и стрижки в спокойной атмосфере. Выберите услугу, и наш администратор в Telegram за полминуты подберёт удобное время.',
        cfg["hero_text"])
    m = cfg["hero_meta"]
    rep('<div><b>7 лет</b>работаем для вас</div>\n          <div><b>с 10 до 20</b>ежедневно</div>\n          <div><b>30 сек</b>занимает запись</div>',
        "\n          ".join(f"<div><b>{b}</b>{t}</div>" for b, t in m))
    rep('ОНЛАЙН-ЗАПИСЬ 24/7 · САЛОН ЛАВАНДА · ', f'ОНЛАЙН-ЗАПИСЬ 24/7 · САЛОН {name.upper()} · ')
    q = cfg["quick"]
    old_quick = s[s.index('<div class="quick-list">'):s.index('</div>', s.index('<div class="quick-list">'))]
    s = s.replace(old_quick, '<div class="quick-list">\n' + "\n".join(
        f'            <a data-book="x" href="#"><img src="img/{i}.jpg" alt="">{t} <small>{p}</small></a>' for i, t, p in q) + "\n          ", 1)
    rep('Нажмите на услугу, бот сразу покажет свободное время', 'Нажмите на услугу, и мы подберём удобное время')

    # --- о салоне ---
    rep('alt="Зал салона «Лаванда»" data-parallax', 'alt="Зал салона" data-parallax')
    rep('<h2 class="h2" data-anim="fade">Место, где время <em>замедляется</em></h2>', f'<h2 class="h2" data-anim="fade">{cfg["about_h2"]}</h2>')
    rep('Светлый зал, тихая музыка, ароматный чай и мастера, которые никуда не торопятся. Мы создали пространство, куда хочется возвращаться не только ради результата.',
        cfg["about_lead"])
    a = s.index('<div class="features">'); b = s.index('</div>\n      </div>\n    </div>\n  </section>', a)
    s = s[:a] + '<div class="features">\n' + "\n".join(
        f'          <div class="feature" data-anim="fade"><div class="ico"><i data-lucide="{ic}"></i></div><div><b>{t}</b><span>{d}</span></div></div>'
        for ic, t, d in cfg["features"]) + "\n        " + s[b:]

    # --- услуги ---
    rep('Цена фиксированная и не меняется после процедуры. Время указано с учётом подготовки.',
        'Цены из нашего актуального прайса. Полный список услуг подскажет администратор.')
    t = cfg["tabs"]
    rep('<button class="tab active" data-cat="nails">Ногти</button>\n          <button class="tab" data-cat="face">Брови, ресницы</button>\n          <button class="tab" data-cat="hair">Волосы</button>',
        "\n          ".join(f'<button class="tab{" active" if i == 0 else ""}" data-cat="{c}">{l}</button>' for i, (c, l) in enumerate(t)))
    rep('renderServices("nails");', f'renderServices("{t[0][0]}");')
    rep('<p><b>Первый визит со скидкой 10%.</b> Назовите промокод <code>ПЕРВЫЙ</code> администратору.</p>', f'<p>{cfg["promo_line"]}</p>')
    a = s.index('  const services = ['); b = s.index('  ];', a) + 4
    svc_js = ",\n".join("    " + json.dumps(x, ensure_ascii=False) for x in cfg["services"])
    s = s[:a] + "  const services = [\n" + svc_js + "\n  ];" + s[b:]
    rep('<div class="svc-photo"><img src="img/${s.img}.jpg" alt="${s.name}" loading="lazy"><span class="svc-time"><i data-lucide="clock-3"></i>${s.duration} мин</span></div>',
        '${s.img ? `<div class="svc-photo"><img src="img/${s.img}.jpg" alt="${s.name}" loading="lazy"></div>` : `<div class="svc-ico-top"><i data-lucide="sparkles"></i></div>`}')
    rep('<div class="svc-price">${fmt(s.price)}</div>',
        '<div class="svc-price">${s.from ? "<small>от </small>" : ""}${fmt(s.price)}${s.suf ? `<small class="suf"> ${s.suf}</small>` : ""}</div>')
    rep('<a class="btn btn-dark btn-sm" href="${botLink(s.id)}" target="_blank" rel="noopener">Записаться</a>',
        '<a class="btn btn-dark btn-sm" data-book="${s.id}" href="#">Записаться</a>')
    rep('const words = ["Маникюр", "Педикюр", "Брови", "Ресницы", "Стрижки", "Укладки", "Уход"];',
        "const words = " + json.dumps(cfg["marquee"], ensure_ascii=False) + ";")
    if cfg.get("gallery_swap"):
        for old, new in cfg["gallery_swap"]:
            rep(old, new)

    # --- без выдуманных мастеров ---
    a = s.index('  <!-- MASTERS -->'); b = s.index('  <!-- COLOUR OF THE MONTH -->')
    s = s[:a] + s[b:]
    for old, new in [('<span class="n">05</span>Оттенки', '<span class="n">04</span>Оттенки'),
                     ('<span class="n">06</span>Онлайн', '<span class="n">05</span>Онлайн'),
                     ('<span class="n">07</span>Отзывы', '<span class="n">06</span>Отзывы'),
                     ('<span class="n">08</span>Подарочный сертификат', f'<span class="n">07</span>{cfg["promo"]["kicker"]}'),
                     ('<span class="n">09</span>Вопросы', '<span class="n">08</span>Вопросы'),
                     ('<span class="n">10</span>Контакты', '<span class="n">09</span>Контакты')]:
        rep(old, new)

    # --- демо-переписка ---
    rep('<div><b>Салон Лаванда</b><span>бот</span></div>', f'<div><b>Салон {name}</b><span>бот</span></div>')
    rep('Я администратор салона «Лаванда». Чем помочь?', f'Я администратор салона «{name}». Чем помочь?')
    c = cfg["chat"]
    rep('Есть время на маникюр с покрытием в субботу?', c["ask"])
    rep('Да! В субботу свободно: 11:00, 14:00 и 17:00. Стоимость 2 500 ₽ 💅', c["answer"])
    rep('["chips", ["11:00", "14:00", "17:00"]]', '["chips", ' + json.dumps(c["slots"]) + ']')
    rep('["me", "14:00"]', f'["me", "{c["pick"]}"]')
    rep('Вы записаны на субботу, 14:00. Ждём вас на Цветочной, 12!', c["done"])

    # --- отзывы ---
    rep('<p class="lead" data-anim="fade">Средняя оценка гостей 4,9 из 5.</p>', f'<p class="lead" data-anim="fade">{cfg["reviews_lead"]}</p>')
    olds = re.findall(r'<div class="review" data-anim="fade">.*?</div></div></div>', s)
    assert len(olds) == 3
    for old, (img, text) in zip(olds, cfg["reviews"]):
        s = s.replace(old, f'<div class="review" data-anim="fade"><div class="review-photo"><img src="img/{img}.jpg" alt=""></div><div class="review-body"><div class="stars">★★★★★</div><p>{text}</p><div class="who">Гостья салона <span>· отзыв на Яндекс Картах</span></div></div></div>', 1)

    # --- блок-акция ---
    pr = cfg["promo"]
    rep('<h2 class="h2">Подарите <em>время для себя</em></h2>', f'<h2 class="h2">{pr["h2"]}</h2>')
    rep('Сертификат на любую сумму от 1 000 ₽ в красивой открытке. Действует 6 месяцев на все услуги салона.', pr["lead"])
    rep('<a class="btn btn-dark" data-book href="#"><svg><use href="#tg"/></svg>Заказать сертификат</a>',
        f'<a class="btn btn-dark" data-book href="#"><svg><use href="#tg"/></svg>{pr["button"]}</a>')
    rep('<img src="img/lashes-flatlay.jpg" alt="">\n          <div class="gift-card">', f'<img src="img/{pr["img"]}.jpg" alt="">\n          <div class="gift-card">')
    rep('<div class="logo"><svg><use href="#leaf"/></svg>Лаванда</div>\n            <div><span>Подарочный сертификат</span><br><b>5 000 ₽</b></div>',
        f'<div class="logo"><svg><use href="#leaf"/></svg>{name}</div>\n            <div><span>{pr["card_label"]}</span><br><b>{pr["card_value"]}</b></div>')

    # --- вопросы ---
    a = s.index('        <details open><summary>Как оплатить услуги?'); b = s.index('      </div>\n    </div>\n  </section>', a)
    s = s[:a] + "".join(
        f'        <details{" open" if i == 0 else ""}><summary>{qq}<span class="pm">+</span></summary><p>{aa}</p></details>\n'
        for i, (qq, aa) in enumerate(cfg["faq"])) + s[b:]

    # --- контакты и подвал ---
    ct = cfg["contacts"]
    rep('<b>ул. Цветочная, 12</b><span>вход со двора, 2 этаж</span>', f'<b>{ct["addr"]}</b><span>{ct["addr_sub"]}</span>')
    rep('<b>Ежедневно с 10:00 до 20:00</b>', f'<b>{ct["hours"]}</b>')
    rep('<span>Парковка</span><b>Бесплатно во дворе</b>', f'<span>Парковка</span><b>{ct["parking"]}</b>')
    rep('alt="Зал салона «Лаванда»">', 'alt="Салон">')
    rep('<b>Салон «Лаванда»</b><span>ул. Цветочная, 12</span>', f'<b>Салон «{name}»</b><span>{ct["addr"]}</span>')
    rep('<div class="logo"><svg><use href="#leaf"/></svg>Лаванда</div>\n        <p style="max-width:300px">Салон красоты, где время замедляется. Маникюр, брови, ресницы и стрижки.</p>',
        f'<div class="logo"><svg><use href="#leaf"/></svg>{name}</div>\n        <p style="max-width:300px">{cfg["footer_text"]}</p>')
    rep('<li><a href="#masters">Мастера</a></li>', '<li><a href="#reviews">Отзывы</a></li>')
    rep('<li>ул. Цветочная, 12</li>', f'<li>{ct["addr"]}</li>')
    rep('<li>с 10:00 до 20:00</li>', f'<li>{ct["hours_short"]}</li>')
    rep('<div class="foot-big">Лаванда</div>', f'<div class="foot-big">{name}</div>')
    rep('<span>© 2026 Салон красоты «Лаванда». Демонстрационный проект.</span>',
        f'<span>Демо-версия сайта, подготовленная для салона «{name}». Не является официальным сайтом салона. Фото временные.</span>')

    # --- кнопки записи: окно «здесь будет запись» ---
    rep('  document.querySelectorAll("[data-book]").forEach(a => { a.href = botLink(a.dataset.book); a.target = "_blank"; a.rel = "noopener"; });',
        '''  const modal = document.getElementById("demo-modal");
  document.addEventListener("click", e => { const a = e.target.closest("[data-book]"); if (!a) return; e.preventDefault(); modal.classList.add("open"); });
  modal.addEventListener("click", e => { if (e.target === modal || e.target.closest("[data-close]")) modal.classList.remove("open"); });''')
    rep('<div class="lightbox" id="lightbox">', f'''<div class="demo-modal" id="demo-modal">
  <div class="demo-box">
    <h3>Здесь будет онлайн-запись</h3>
    <p>Это демо-версия сайта. В рабочей версии эта кнопка откроет Telegram-бота салона «{name}»: клиент выберет услугу, день и свободное время, а администратор сразу получит уведомление о записи.</p>
    <div class="row"><a class="btn btn-tg" href="https://t.me/lavanda1_salon_bot" target="_blank" rel="noopener"><svg><use href="#tg"/></svg>Посмотреть пример бота</a><button class="btn btn-line" data-close>Понятно</button></div>
  </div>
</div>
<div class="demo-ribbon">Демо-версия сайта</div>

<div class="lightbox" id="lightbox">''')

    bad = [w for w in ("Цветочн", "123-45-67", "ПЕРВЫЙ", "Лаванда»") if w in s]
    assert not bad, f"остались следы шаблона: {bad}"
    assert "\u2014" not in s and "\u2013" not in s, "в тексте есть длинное тире"

    out = OUT / cfg["slug"]
    out.mkdir(parents=True, exist_ok=True)
    for d in ("img", "vendor"):
        shutil.copytree(BASE / d, out / d, dirs_exist_ok=True)
    (out / "index.html").write_text(s, encoding="utf-8")
    return out


if __name__ == "__main__":
    for path in sys.argv[1:]:
        cfg = json.loads(Path(path).read_text(encoding="utf-8"))
        print("готово:", build(cfg))
