"""Deux autres scenes : l'extincteur qui s'ouvre (feu) et les 90 secondes (evacuation)."""
from blocks import btn, head

# ---------- Extincteur eclate ----------
_ART = ('<svg class="unpack-art" viewBox="0 -70 600 990" aria-hidden="true"><defs>'
        '<linearGradient id="ex-red" x1="0" x2="1"><stop offset="0" stop-color="#8E1219"/><stop offset=".28" stop-color="#E23A42"/><stop offset=".62" stop-color="#CE2029"/><stop offset="1" stop-color="#7C0E15"/></linearGradient>'
        '<linearGradient id="ex-met" x1="0" x2="1"><stop offset="0" stop-color="#8F99BC"/><stop offset=".4" stop-color="#F3F6FF"/><stop offset="1" stop-color="#7F89AE"/></linearGradient>'
        '<linearGradient id="ex-liq" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE2FF"/><stop offset="1" stop-color="#5D9FE0"/></linearGradient></defs>'
        '<ellipse class="ex-shadow" cx="300" cy="878" rx="150" ry="16"/>'
        '<g class="ex-p ex-tank"><path class="ex-back" d="M215 380 Q215 315 270 300 V276 H330 V300 Q385 315 385 380 V800 Q385 822 363 822 H237 Q215 822 215 800 Z"/>'
        '<path fill="url(#ex-liq)" d="M224 470 Q262 460 300 470 T376 470 V798 Q376 812 362 812 H238 Q224 812 224 798 Z"/><path class="ex-siphon" d="M300 280 V786"/>'
        '<g class="ex-shell"><path fill="url(#ex-red)" d="M215 380 Q215 315 270 300 V276 H330 V300 Q385 315 385 380 V800 Q385 822 363 822 H237 Q215 822 215 800 Z"/>'
        '<rect class="ex-paper" x="232" y="450" width="136" height="150" rx="6"/><path class="ex-lines" d="M248 480 H330 M248 502 H350 M248 524 H342 M248 546 H350 M248 568 H310"/><rect class="ex-strap" x="211" y="640" width="178" height="26" rx="5"/><rect class="ex-strap" x="211" y="400" width="178" height="20" rx="5"/></g>'
        '<path class="ex-edge" d="M215 380 Q215 315 270 300 V276 H330 V300 Q385 315 385 380 V800 Q385 822 363 822 H237 Q215 822 215 800 Z"/></g>'
        '<g class="ex-p ex-valve"><rect fill="url(#ex-met)" x="276" y="250" width="48" height="34" rx="4"/><rect fill="url(#ex-met)" x="262" y="196" width="76" height="62" rx="12"/><path fill="url(#ex-met)" d="M264 212 H206 Q198 212 198 220 V236 Q198 244 206 244 H264 Z"/><rect class="ex-hole" x="192" y="218" width="12" height="20" rx="3"/></g>'
        '<g class="ex-p ex-lever"><path fill="url(#ex-met)" d="M318 214 L346 214 L438 334 Q446 350 430 352 L418 350 Z"/><path fill="url(#ex-met)" d="M300 176 Q306 164 322 166 L456 158 Q486 158 484 176 Q482 190 460 190 L340 200 L300 200 Z"/></g>'
        '<g class="ex-p ex-gauge"><circle fill="url(#ex-met)" cx="300" cy="226" r="37"/><circle class="ex-face" cx="300" cy="226" r="30"/><path class="ex-bad" d="M280 240 A24 24 0 0 1 286 207"/><path class="ex-good" d="M289 204.500 A24 24 0 0 1 311 204.500"/><path class="ex-bad" d="M314 207 A24 24 0 0 1 320 240"/><path class="ex-hand" d="M300 228 L300 207"/><circle class="ex-dot" cx="300" cy="226" r="5"/></g>'
        '<g class="ex-p ex-pin"><path class="ex-rod" d="M366 206 V150"/><circle class="ex-ring" cx="366" cy="130" r="21"/></g>'
        '<g class="ex-tag"><path class="ex-string" d="M424 176 Q446 214 462 236"/><path class="ex-label" d="M440 246 L462 230 L580 230 Q588 230 588 238 V290 Q588 298 580 298 H462 L440 282 Z"/><circle class="ex-eye" cx="456" cy="264" r="5"/><path class="ex-check" d="M498 264 L512 278 L540 250"/></g></svg>')
_PARTS = [
    ("[[Extincteur de cabine||Cabin extinguisher||Огнетушитель салона]]", "[[Et si on l'ouvrait ?||Shall we open it up?||Заглянем внутрь?]]",
     "[[Il peut rester des années sans servir. Le jour venu, il doit marcher du premier coup.||It may go unused for years. When the day comes, it has to work first time.||Он может годами не понадобиться. Но в нужный день обязан сработать сразу.]]"),
    ("[[Goupille et poignée||Pin and handle||Чека и рукоятка]]", "[[On tire, on serre.||Pull, then squeeze.||Выдернуть и нажать.]]",
     "[[La goupille évite de le déclencher par erreur. La poignée ouvre la valve.||The pin prevents accidental discharge. The handle opens the valve.||Чека защищает от случайного срабатывания. Рукоятка открывает клапан.]]"),
    ("[[Manomètre||Pressure gauge||Манометр]]", "[[L'aiguille doit être dans le vert.||The needle must be in the green.||Стрелка должна быть в зелёной зоне.]]",
     "[[C'est la pression qui pousse le produit dehors. Nous la contrôlons.||Pressure is what pushes the agent out. We check it.||Именно давление выталкивает вещество. Мы его проверяем.]]"),
    ("[[Bouteille||Cylinder||Баллон]]", "[[Le produit attend à l'intérieur.||The agent waits inside.||Вещество ждёт внутри.]]",
     "[[Un tube le puise au fond. Nous pesons l'extincteur pour voir s'il en manque, et nous testons la solidité de la bouteille.||A tube draws it from the bottom. We weigh the extinguisher to see if any is missing, and we test the cylinder's strength.||Трубка забирает его со дна. Мы взвешиваем огнетушитель, чтобы заметить нехватку, и проверяем прочность баллона.]]"),
    ("[[Prêt||Ready||Готов]]", "[[Rechargé, remonté, certifié.||Recharged, rebuilt, certified.||Заряжен, собран, сертифицирован.]]",
     "[[Il repart avec son certificat EASA ou FAA.||It leaves with its EASA or FAA certificate.||Он возвращается с сертификатом EASA или FAA.]]"),
]
UNPACK = ('<section class="ascent unpack" data-unpack><div class="ascent-stage">' + _ART
          + '<h2 class="asc-title">[[Dans un extincteur d\'avion||Inside an aircraft extinguisher||Внутри авиационного огнетушителя]]</h2><ol>'
          + "".join('<li><span class="asc-n">%s</span><h3>%s</h3><p>%s</p>%s</li>' % (n, t, d, btn("@capabilities?q=extinguisher", "[[Vérifier un extincteur||Check an extinguisher||Проверить огнетушитель]]", arrow=True) if i == 4 else "") for i, (n, t, d) in enumerate(_PARTS))
          + '</ol><div class="asc-bars" aria-hidden="true">' + '<i></i>' * 5 + '</div></div></section>')

# ---------- 90 secondes ----------
# Regles : 14 CFR 25.803(c), annexe J paragraphes (a), (d), (p) ; 25.810(a)(1)(ii).
_MAN = '<g class="ev-man" transform="translate(%d %d) rotate(%d)"><circle cx="0" cy="-47" r="8.500"/><path d="M-9 -33 Q-9 -37 -5 -37 H5 Q9 -37 9 -33 V-16 H6 V0 H1 V-14 H-1 V0 H-6 V-16 H-9 Z"/></g>'
_REST = [(520, 294, -24), (650, 366, -24), (780, 438, -24), (960, 490, 8), (1080, 490, 8), (386, 240, 0), (356, 240, 0), (326, 240, 0), (296, 240, 0), (266, 240, 0), (236, 240, 0), (206, 240, 0), (176, 240, 0), (146, 240, 0)] + [(120, 240, 0)] * 10
_SCENE = ('<svg class="ev-art" viewBox="0 0 1200 560" aria-hidden="true"><defs><linearGradient id="ev-beam" x1="0" x2="1"><stop offset="0" stop-color="#FFE2A0" stop-opacity=".5"/><stop offset="1" stop-color="#FFE2A0" stop-opacity="0"/></linearGradient>'
          '<linearGradient id="ev-soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#262F70"/><stop offset="1" stop-color="#262F70" stop-opacity="0"/></linearGradient><linearGradient id="ev-tube" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD98A"/><stop offset="1" stop-color="#D9962A"/></linearGradient></defs>'
          '<path fill="url(#ev-soil)" d="M-900 490 H2100 V700 H-900 Z"/><path class="ev-beam" fill="url(#ev-beam)" d="M412 150 L1150 330 V490 H880 L412 240 Z"/>'
          '<path class="ev-leg" d="M250 370 V456"/><path class="ev-leg" d="M216 456 H284"/><rect class="ev-wheel" x="200" y="428" width="26" height="62" rx="10"/><rect class="ev-wheel" x="274" y="428" width="26" height="62" rx="10"/>'
          '<circle class="ev-hull" cx="250" cy="210" r="172"/><path class="ev-cabin" d="M92 240 A161 161 0 1 1 408 240 Z"/><path class="ev-hold" d="M94 250 A161 161 0 0 0 406 250 Z"/><path class="ev-bins" d="M128 118 Q150 92 182 78 L200 108 Q170 118 150 140 Z M372 118 Q350 92 318 78 L300 108 Q330 118 350 140 Z"/>'
          '<path class="ev-gap" d="M396 116 A172 172 0 0 1 420 240 L404 240 A156 156 0 0 0 384 126 Z"/><path class="ev-door" d="M396 116 A172 172 0 0 1 420 240 L404 240 A156 156 0 0 0 384 126 Z"/>'
          '<g class="ev-bottle"><rect x="300" y="262" width="78" height="28" rx="14"/><path d="M378 276 H392 Q402 276 404 262 L408 246"/><circle cx="339" cy="276" r="9"/></g><path class="ev-line" d="M340 296 L446 424 H458"/><text class="ev-name" x="466" y="432">[[La bouteille||The cylinder||Баллон]]</text>'
          '<g class="ev-slide" transform="translate(414 240) rotate(29)"><rect fill="url(#ev-tube)" x="-4" y="-8" width="520" height="38" rx="19"/><path class="ev-ribs" d="M50 -6 V28 M110 -6 V28 M170 -6 V28 M230 -6 V28 M290 -6 V28 M350 -6 V28 M410 -6 V28 M470 -6 V28"/></g>'
          + "".join(_MAN % m for m in _REST) + '</svg>')
_TELL = [("ready", "[[Il fait nuit. Il faut sortir. Ouvrez la porte.||It is dark. Everyone must get out. Open the door.||Ночь. Нужно выйти. Откройте дверь.]]"),
         ("blow", "[[La bouteille libère son gaz. Le toboggan se gonfle.||The cylinder releases its gas. The slide inflates.||Баллон выпускает газ. Трап надувается.]]"),
         ("go", "[[Tout le monde glisse dehors.||Everyone slides out.||Все съезжают вниз.]]"),
         ("out", "[[90 secondes. Tout le monde est sorti.||90 seconds. Everyone is out.||90 секунд. Все снаружи.]]"),
         ("flat", "[[La porte s'ouvre. Rien ne se gonfle.||The door opens. Nothing inflates.||Дверь открылась. Ничего не надулось.]]"),
         ("stuck", "[[90 secondes. Personne n'a pu descendre ici. Voilà pourquoi nous testons chaque bouteille.||90 seconds. Nobody could get down here. That is why we test every cylinder.||90 секунд. Здесь никто не смог спуститься. Вот почему мы проверяем каждый баллон.]]")]
_RULES = [("[[90 secondes||90 seconds||90 секунд]]", "[[Un avion de plus de 44 places doit pouvoir être évacué dans ce temps. C'est une condition pour être certifié (14 CFR 25.803).||An aircraft with more than 44 seats must be able to be evacuated in this time. It is a condition of certification (14 CFR 25.803).||Самолёт более чем на 44 места должен эвакуироваться за это время. Это условие сертификации (14 CFR 25.803).]]"),
          ("[[Une porte sur deux||One door in two||Одна дверь из двух]]", "[[L'essai se fait avec l'éclairage de secours, et une seule sortie par paire (annexe J).||The trial is run on emergency lighting, with only one exit from each pair (Appendix J).||Испытание проводят при аварийном освещении и только с одним выходом из каждой пары (приложение J).]]"),
          ("[[6 secondes||6 seconds||6 секунд]]", "[[Sur la plupart des sorties, c'est le temps maximal pour que le toboggan soit dressé (14 CFR 25.810).||At most exits, this is the longest the slide may take to be up (14 CFR 25.810).||Для большинства выходов это предельное время развёртывания трапа (14 CFR 25.810).]]")]
EVAC = ('<section class="section evac" data-evac><div class="wrap">'
        + head("", "[[90 secondes pour sortir.||90 seconds to get out.||90 секунд, чтобы выйти.]]", "[[Tout repose sur une bouteille de gaz que personne ne voit.||It all depends on a gas cylinder nobody sees.||Всё зависит от газового баллона, которого никто не видит.]]")
        + '</div><div class="ev-stage">' + _SCENE + '<p class="ev-clock" aria-hidden="true"><b data-clock>90</b> s</p></div><div class="wrap"><p class="ev-say" role="status">%s</p>' % _TELL[0][1]
        + '<div class="bench-actions"><button type="button" class="btn btn--primary" data-open>[[Ouvrir la porte||Open the door||Открыть дверь]]</button><button type="button" class="btn btn--ghost-light" data-empty-run>[[Et si la bouteille était vide ?||What if the cylinder were empty?||А если баллон пуст?]]</button></div>'
        + '<div hidden>' + "".join('<span data-tell="%s">%s</span>' % t for t in _TELL) + '</div><ol class="bench-facts">'
        + "".join('<li><h3>%s</h3><p>%s</p></li>' % r for r in _RULES)
        + '</ol><p class="note">[[Schéma simplifié, temps accéléré.||Simplified diagram, time sped up.||Упрощённая схема, время ускорено.]]</p></div></section>')
