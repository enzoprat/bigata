"""Blocs HTML reutilises par tools/pages.py."""

ARROW = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4" stroke="currentColor" stroke-width="1.6"/></svg>'
DL = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M8 2v8M5 7l3 3 3-3M3 13h10" stroke="currentColor" stroke-width="1.5"/></svg>'
PDF = "https://www.bigata.net/assets/"
QUOTE = "[[Demander un devis||Request a quote||Запросить цену]]"
CHECK = "[[Vérifier une référence||Check a part number||Проверить номер детали]]"


def btn(href, label, kind="primary", arrow=False):
    return '<a class="btn btn--%s" href="%s">%s%s</a>' % (kind, href, label, " " + ARROW if arrow else "")


def link(href, label):
    return '<a class="link-arrow" href="%s">%s %s</a>' % (href, label, ARROW)


def head(kicker, title, lead="", level="h2"):
    return '<div class="section-head" data-reveal><span class="kicker">%s</span><%s class="h-xl">%s</%s>%s</div>' % (
        kicker, level, title, level, '<p class="lead">%s</p>' % lead if lead else "")


def section(content, tone="", ident=""):
    return '<section class="section%s"%s><div class="wrap">%s</div></section>' % (
        " section--" + tone if tone else "", ' id="%s"' % ident if ident else "", content)


def page_hero(photo, trail, kicker, h1, lead, actions=""):
    media = ('<div class="page-hero-media" aria-hidden="true"><img src="~/img/photos/{0}-hero.webp" srcset="~/img/photos/{0}-hero-sm.webp {1}w, ~/img/photos/{0}-hero.webp {2}w" '
             'sizes="100vw" alt="" width="{2}" height="{3}" fetchpriority="high"></div>').format(*photo) if photo else ""
    crumbs = '<a href="@home">[[Accueil||Home||Главная]]</a>' + "".join(
        ' <span aria-hidden="true">/</span> ' + ('<a href="@%s">%s</a>' % (s, t) if s else '<span aria-current="page">%s</span>' % t) for s, t in trail)
    return '<section class="page-hero%s">%s<div class="wrap"><nav class="breadcrumb" aria-label="[[Fil d\'Ariane||Breadcrumb||Навигация]]">%s</nav>%s<h1 class="h-xl">%s</h1>%s%s</div></section>' % (
        " page-hero--photo" if photo else "", media, crumbs, '<span class="kicker">%s</span>' % kicker if kicker else "", h1,
        '<p class="lead">%s</p>' % lead if lead else "", '<div class="hero-actions">%s</div>' % actions if actions else "")


def img(name, alt, w=900, h=1125):
    src = "~/img/" + name if "." in name else "~/img/photos/%s.webp" % name
    return '<img src="%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async">' % (src, alt, w, h)


def shots(items, cls):
    return '<div class="shots shots--%s">%s</div>' % (cls, "".join(
        '<figure class="shot" data-reveal data-delay="%d">%s<figcaption>%s</figcaption></figure>' % (n % 3, img(name, alt), cap) for n, (name, alt, cap) in enumerate(items)))


def cards(items, cols, dark=False):
    out = ""
    for n, it in enumerate(items):
        idx, title, text = it[0], it[1], it[2]
        href, photo = (it[3] if len(it) > 3 else ""), (it[4] if len(it) > 4 else None)
        tag = "a" if href else "div"
        out += '<%s class="card%s"%s data-reveal data-delay="%d">%s%s<h3>%s</h3><p>%s</p>%s</%s>' % (
            tag, " card--dark" if dark else "", ' href="%s"' % href if href else "", n % 4,
            '<div class="card-photo">%s</div>' % img(photo[0], photo[1], 960, 600) if photo else "",
            '<span class="idx">%s</span>' % idx if idx else "", title, text,
            '<span class="link-arrow mt-s">[[En savoir plus||Learn more||Подробнее]] %s</span>' % ARROW if href else "", tag)
    return '<div class="grid cols-%d">%s</div>' % (cols, out)


def table(rows):
    return '<table class="spec-table"><tbody>%s</tbody></table>' % "".join('<tr><th scope="row">%s</th><td>%s</td></tr>' % r for r in rows)


def bullets(items):
    return '<ul class="bullets">%s</ul>' % "".join("<li>%s</li>" % i for i in items)


def features(items):
    return '<ul class="feature-list">%s</ul>' % "".join(
        '<li><span class="fl-k" aria-hidden="true">%d</span><span class="fl-b"><strong>%s</strong><span>%s</span></span></li>' % (n + 1, a, b) for n, (a, b) in enumerate(items))


def tags(items):
    return '<div class="footer-certs">%s</div>' % "".join("<span>%s</span>" % i for i in items)


def split(left, right, top=False, reverse=False):
    return '<div class="split%s%s"><div data-reveal>%s</div><div data-reveal data-delay="1">%s</div></div>' % (
        " split--top" if top else "", " split--photo-first" if reverse else "", left, right)


def media(name, alt):
    return '<div class="split-media">%s</div>' % img(name, alt, 1200, 900)


def cta(title, actions):
    return '<section class="cta-band"><div class="wrap"><h2 class="h-l">%s</h2><div class="hero-actions">%s</div></div></section>' % (title, actions)


def faq_block(faq, kicker="[[Questions fréquentes||Common questions||Частые вопросы]]", title="[[Vos questions, nos réponses.||Your questions, answered.||Ваши вопросы и наши ответы.]]"):
    return section('<div class="faq-layout">%s<div class="faq">%s</div></div>' % (head(kicker, title), "".join(
        '<details%s><summary><h3>%s</h3></summary><p>%s</p></details>' % (" open" if n == 0 else "", q, a) for n, (q, a) in enumerate(faq))), ident="faq")


def field(form, name, label, kind="text", required=False, ph="", auto=""):
    fid = "%s-%s" % (form, name)
    req = ' <span class="req" aria-hidden="true">*</span>' if required else ""
    attrs = 'id="%s" name="%s"%s%s%s' % (fid, name, " required" if required else "", ' placeholder="%s"' % ph if ph else "", ' autocomplete="%s"' % auto if auto else "")
    if kind == "textarea":
        control = "<textarea %s></textarea>" % attrs
    elif isinstance(kind, (list, tuple)):
        control = "<select %s>%s</select>" % (attrs, "".join("<option>%s</option>" % o for o in kind))
    else:
        control = '<input type="%s" %s>' % (kind, attrs)
    return '<div class="field"><label for="%s">%s%s</label>%s</div>' % (fid, label, req, control)


def data_table(kind, per_page, simple=False):
    """Recherche + tableau. Les donnees viennent de assets/data/*.json (main.js)."""
    cap = kind == "capabilities"
    heads = (["[[Référence||Part number||Номер детали]]", "[[Désignation||Designation||Наименование]]", "[[Fabricant||Manufacturer||Производитель]]", "[[Famille||Family||Группа]]", "[[Travaux autorisés||Work allowed||Разрешённые работы]]", "[[Agréments||Approvals||Одобрения]]", "[[Devis||Quote||Цена]]"]
             if cap else ["[[Référence||Part number||Номер детали]]", "[[Désignation||Designation||Наименование]]", "[[Quantité||Quantity||Количество]]", "[[État||Condition||Состояние]]", "[[Prix||Price||Цена]]"])
    filters = ('<select class="filter-select" data-filter="3" aria-label="[[Filtrer par famille||Filter by family||Фильтр по группе]]"><option value="">[[Toutes les familles||All families||Все группы]]</option>'
               '<option value="35">[[Oxygène||Oxygen||Кислород]] (ATA 35)</option><option value="26">[[Feu||Fire||Пожар]] (ATA 26)</option><option value="25">[[Cabine et évacuation||Cabin and evacuation||Салон и эвакуация]] (ATA 25)</option>'
               '<option value="52">[[Portes||Doors||Двери]] (ATA 52)</option><option value="32">[[Train et flotteurs||Landing gear and floats||Шасси и поплавки]] (ATA 32)</option></select>'
               '<select class="filter-select" data-filter="2" data-fill aria-label="[[Filtrer par fabricant||Filter by manufacturer||Фильтр по производителю]]"><option value="">[[Tous les fabricants||All manufacturers||Все производители]]</option></select>') if cap else (
               '<select class="filter-select" data-filter="3" aria-label="[[Filtrer par état||Filter by condition||Фильтр по состоянию]]"><option value="">[[Tous les états||All conditions||Любое состояние]]</option><option value="NEW">[[Neuf||New||Новое]]</option><option value="OVERHAULED">[[Révisé||Overhauled||После ремонта]]</option></select>')
    if simple:
        filters = ""
    ph = "[[Référence, ex. 174692-94||Part no., e.g. 174692-94||Номер, напр. 174692-94]]"
    return ('<div class="finder" data-href="@contact" data-table="%s" data-src="~/data/%s.json" data-per-page="%d"><div class="data-tools"><div class="search-field">'
            '<svg viewBox="0 0 18 18" fill="none" aria-hidden="true"><circle cx="8" cy="8" r="5.5" stroke="currentColor" stroke-width="1.6"/><path d="M12 12l4 4" stroke="currentColor" stroke-width="1.6"/></svg>'
            '<input type="search" data-search placeholder="%s" aria-label="[[Rechercher une référence||Search a part number||Поиск по номеру]]" autocomplete="off"></div>%s<span class="result-count" data-count-results aria-live="polite"></span></div>'
            '<div class="table-scroll" tabindex="0" role="region" aria-label="[[Résultats||Results||Результаты]]"><table class="data"><thead><tr>%s</tr></thead><tbody>%%ROWS:%s:%d%%</tbody></table></div>'
            '<div class="empty-state" data-empty hidden><p><strong>[[Cette référence n\'est pas dans la liste publiée.||This part number is not in the published list.||Этого номера нет в опубликованном списке.]]</strong><br>[[Envoyez-la nous : nous vérifions si nous pouvons la traiter.||Send it to us: we will check whether we can handle it.||Пришлите его нам: мы проверим, можем ли взять деталь в работу.]]</p>%s</div>'
            '<div class="pager" data-pager></div></div>') % (
        kind, kind, per_page, ph, filters, "".join('<th scope="col">%s</th>' % h for h in heads), kind, per_page,
        btn("@contact?intent=" + ("capabilities" if cap else "spare-parts"), "[[Envoyer la référence||Send the part number||Отправить номер]]"))


def film(items):
    """Pellicule glissante, avec agrandissement au clic."""
    return ('<div class="film" data-film><div class="film-track" tabindex="0" role="group" aria-label="[[Galerie de photos||Photo gallery||Фотогалерея]]">%s</div><div class="film-nav"><button type="button" data-prev aria-label="[[Photo précédente||Previous photo||Предыдущее фото]]">%s</button>'
            '<span class="film-bar" aria-hidden="true"><i></i></span><button type="button" data-next aria-label="[[Photo suivante||Next photo||Следующее фото]]">%s</button></div></div>') % ("".join(
        '<figure><button type="button" data-zoom aria-label="[[Agrandir||Enlarge||Увеличить]] : %s">%s</button><figcaption>%s</figcaption></figure>' % (cap, img(name, alt), cap) for name, alt, cap in items), ARROW, ARROW)


GALLERY = film([
    ("technicien-banc", "[[Technicien réglant un banc d'essai||Technician adjusting a test bench||Техник настраивает испытательный стенд]]", "[[Réglage d'un banc d'essai||Adjusting a test bench||Настройка испытательного стенда]]"),
    ("sphere-halon", "[[Extincteur fixe sphérique||Spherical fixed extinguisher||Сферический стационарный огнетушитель]]", "[[Extincteur fixe d'avion||Fixed aircraft extinguisher||Стационарный авиационный огнетушитель]]"),
    ("essai-masque", "[[Technicien testant un masque à oxygène||Technician testing an oxygen mask||Техник испытывает кислородную маску]]", "[[Test d'un masque à oxygène||Testing an oxygen mask||Испытание кислородной маски]]"),
    ("stock-composites", "[[Bouteilles vertes et blanches en rayon||Green and white cylinders on racking||Зелёные и белые баллоны на стеллаже]]", "[[Bouteilles sous pression||Pressure cylinders||Баллоны под давлением]]"),
    ("banc-oxyr32", "[[Technicien au banc d'essai oxygène||Technician at the oxygen test bench||Техник у кислородного стенда]]", "[[Banc d'essai oxygène||Oxygen test bench||Кислородный испытательный стенд]]"),
    ("extincteurs-portables", "[[Quatre extincteurs portables||Four portable extinguishers||Четыре переносных огнетушителя]]", "[[Extincteurs de cabine||Cabin extinguishers||Огнетушители салона]]"),
    ("bouteilles-suspendues", "[[Bouteilles suspendues sur des portiques||Cylinders on hanging racks||Баллоны на подвесе]]", "[[Bouteilles sur portique||Cylinders on hanging racks||Баллоны на подвесе]]"),
    ("magasin-pieces", "[[Magasinier de dos devant les bacs||Storekeeper seen from behind, facing the bins||Кладовщик со спины у стеллажей]]", "[[Le magasin de pièces||The parts store||Склад деталей]]"),
    ("bouteille-oxygene", "[[Bouteille d'oxygène et son manomètre||Oxygen cylinder and its gauge||Кислородный баллон с манометром]]", "[[Bouteille d'oxygène||Oxygen cylinder||Кислородный баллон]]"),
    ("stock-spheres", "[[Rayonnage orange garni de sphères||Orange racking filled with spheres||Оранжевый стеллаж со сферами]]", "[[Le stock de sphères||The sphere store||Склад сферических баллонов]]")])

FAMILIES = [
    ("fire-extinguisher-mro", "extincteurs-etabli", "[[Extincteurs||Fire extinguishers||Огнетушители]]", "[[Ceux de la cabine, des moteurs et des soutes. Contrôlés, pesés, rechargés.||Cabin, engine and cargo hold units. Inspected, weighed, recharged.||Для салона, двигателей и багажных отсеков. Проверка, взвешивание, перезарядка.]]"),
    ("oxygen-systems-mro", "bouteille-oxygene", "[[Oxygène||Oxygen||Кислород]]", "[[Masques, bouteilles et régulateurs qui permettent de respirer en altitude.||Masks, cylinders and regulators that let people breathe at altitude.||Маски, баллоны и регуляторы, позволяющие дышать на высоте.]]"),
    ("evacuation-equipment-mro", "reception", "[[Évacuation||Evacuation||Эвакуация]]", "[[Les bouteilles qui gonflent toboggans, radeaux et gilets de sauvetage.||The cylinders that inflate slides, rafts and life vests.||Баллоны, которые надувают трапы, плоты и жилеты.]]"),
    ("hydrostatic-test-cylinder-requalification", "cuves-hydrostatiques", "[[Bouteilles sous pression||Pressure cylinders||Баллоны под давлением]]", "[[Testées avec de l'eau, à haute pression, pour vérifier leur solidité.||Tested with water at high pressure to check their strength.||Испытания водой под высоким давлением для проверки прочности.]]")]

PANELS = '<div class="panels" data-reveal>' + "".join(
    '<a class="panel" href="@%s"><img src="~/img/photos/%s-hero.webp" srcset="~/img/photos/%s-hero-sm.webp 900w, ~/img/photos/%s-hero.webp 1600w" sizes="(max-width: 900px) 100vw, 50vw" alt="" width="1600" height="1200" loading="lazy" decoding="async"><span class="panel-text"><h3>%s</h3><p>%s</p><span class="panel-go">[[Découvrir||Discover||Подробнее]] %s</span></span></a>'
    % (s, p, p, p, t, d, ARROW) for s, p, t, d in FAMILIES) + '</div>'

NUMBERS = '<section class="numbers" aria-label="[[Chiffres clés||Key figures||Ключевые цифры]]"><div class="wrap">' + "".join('<div class="number"><strong%s>%s</strong><span>%s</span></div>' % n for n in [
    ("", "1942", "[[année de création||year founded||год основания]]"),
    (' data-count="9000"', "[[9 000+||9,000+||9 000+]]", "[[réparations par an||repairs a year||ремонтов в год]]"),
    (' data-count="3000"', "[[3 000+||3,000+||3 000+]]", "[[pièces différentes||different parts||видов деталей]]"),
    (' data-count="350"', "350+", "[[clients actifs||active customers||активных клиентов]]"),
    (' data-count="50"', "50", "[[techniciens||technicians||техников]]")]) + '</div></section>'

_ticks = "".join('<line x1="100" y1="16" x2="100" y2="%d" transform="rotate(%d 100 100)"/>' % (28 if n % 3 == 0 else 22, -120 + n * 20) for n in range(13))
GAUGE = ('<svg class="gauge" viewBox="0 0 200 200" aria-hidden="true"><circle class="g-face" cx="100" cy="100" r="96"/><g class="g-ticks">%s</g><path class="g-track" pathLength="100" d="M32.5 139 A78 78 0 1 1 167.5 139"/><path class="g-arc" pathLength="100" d="M32.5 139 A78 78 0 1 1 167.5 139"/>'
         '<g class="g-needle"><path d="M97 100 L100 34 L103 100 Z"/></g><circle class="g-hub" cx="100" cy="100" r="13"/><circle class="g-core" cx="100" cy="100" r="6"/></svg>') % _ticks

STEPS = [("reception", "[[Vous nous l'envoyez||You send it to us||Вы отправляете деталь]]", "[[Nous enregistrons la pièce et vérifions son état.||We log the part and check its condition.||Мы регистрируем её и проверяем состояние.]]", "[[Reçue||Received||Принята]]"),
         ("etabli", "[[Nous la réparons||We repair it||Мы ремонтируем]]", "[[Démontée, nettoyée, remontée avec des pièces neuves là où il le faut.||Stripped, cleaned and rebuilt, with new parts where needed.||Разбираем, чистим и собираем, при необходимости с новыми частями.]]", "[[Réparée||Repaired||Починена]]"),
         ("essai-masque", "[[Nous la testons||We test it||Мы испытываем]]", "[[Sur nos bancs, selon les consignes du fabricant. Si elle ne passe pas, elle ne repart pas.||On our benches, to the manufacturer's instructions. If it does not pass, it does not leave.||На наших стендах, по инструкциям производителя. Не прошла испытание: не уходит из цеха.]]", "[[Testée||Tested||Испытана]]"),
         ("colis-bigata", "[[Elle repart certifiée||It leaves certified||Возврат с сертификатом]]", "[[Avec son certificat officiel, EASA ou FAA, prête à être montée dans l'avion.||With its official EASA or FAA certificate, ready to fit on the aircraft.||С официальным сертификатом EASA или FAA, готова к установке на самолёт.]]", "[[Certifiée||Certified||Готова]]")]

JOURNEY = ('<section class="journey" data-journey><div class="journey-stage"><h2 class="journey-title">[[Le voyage de votre pièce||The journey of your part||Путь вашей детали]]</h2><ol>' + "".join(
    '<li><img src="~/img/photos/%s-hero.webp" srcset="~/img/photos/%s-hero-sm.webp 900w, ~/img/photos/%s-hero.webp 1600w" sizes="100vw" alt="" width="1600" height="1200" loading="lazy" decoding="async"><div class="journey-text"><span class="journey-n">%d / 4</span><h3>%s</h3><p>%s</p></div></li>' % (p, p, p, n + 1, t, d)
    for n, (p, t, d, _s) in enumerate(STEPS)) + '</ol><div class="journey-gauge" aria-hidden="true">' + GAUGE + '<div class="journey-states">' + "".join('<span>%s</span>' % s for *_x, s in STEPS)
    + '</div></div><div class="journey-bars" aria-hidden="true"><i></i><i></i><i></i><i></i></div></div></section>')

# Logos des constructeurs qui ont agree l'atelier : nom, fichier, largeur pour 100 de haut, hauteur affichee (meme surface visuelle)
BRANDS = [('Airbus', 'airbus', 540, 34), ('Airbus Helicopters', 'airbus-helicopters', 359, 42), ('Boeing', 'boeing', 430, 38), ('Dassault Aviation', 'dassault', 358, 42), ('Embraer', 'embraer', 595, 32), ('Bombardier', 'bombardier', 171, 60), ('ATR', 'atr', 582, 33), ('Diamond Aircraft', 'diamond', 489, 36), ('Piaggio Aerospace', 'piaggio', 206, 55)]


def logos(cls="", hidden=False):
    items = "".join('<li><img src="~/img/logos/%s.svg" alt="%s" width="%d" height="100" style="--h:%d" decoding="async"></li>' % (f, "" if hidden else n, w, h) for n, f, w, h in BRANDS)
    return '<ul class="logos%s"%s>%s</ul>' % (" " + cls if cls else "", ' aria-hidden="true"' if hidden else "", items)


MARQUEE = '<div class="marquee" data-marquee><p>[[Agréés par||Approved by||Нас одобрили]]</p><div class="marquee-view">' + logos() + logos(hidden=True) + '</div></div>'
