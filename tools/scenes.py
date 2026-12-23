"""Deux scenes interactives : la montee en altitude (oxygene) et le banc d'essai (bouteilles)."""
from blocks import GAUGE, btn, head
from plane import _SVG

# ---------- Altitude ----------
# Chiffres : atmosphere standard (ISA) pour pression et temperature ; 15 a 20 s a 40 000 ft : FAA, AC 61-107, montee normale.
_PLANE = _SVG.replace('viewBox="40 20 1130 370"', 'viewBox="40 20 1130 346"').replace('role="img"', 'aria-hidden="true"')
_PLANE = _PLANE[:_PLANE.index(' aria-label=')] + _PLANE[_PLANE.index('>', _PLANE.index(' aria-label=')):]
_PLANE = _PLANE.replace('<g class="pl-tail">', '<g class="asc-gear"><path d="M236 262 V350 M640 262 V346 M668 262 V346"/><circle cx="228" cy="354" r="11"/><circle cx="246" cy="354" r="11"/><circle cx="634" cy="351" r="14"/><circle cx="674" cy="351" r="14"/></g><g class="pl-tail">', 1)

_PUFF = '<path d="M%d %d h%d a%d %d 0 0 0 -%d -%d a%d %d 0 0 0 -%d -%d a%d %d 0 0 0 -%d %d a%d %d 0 0 0 -%d %d Z"/>'


def _cloud(x, y, k):
    n = lambda v: round(v * k)
    return _PUFF % (x, y, n(300), n(44), n(44), n(52), n(43), n(62), n(62), n(108), n(26), n(46), n(46), n(78), n(20), n(36), n(36), n(62), n(49))


_CLOUDS = [[(820, 260, 1.25), (180, 520, .8), (1180, 640, .9)], [(560, 180, .9), (1040, 430, 1.35), (60, 330, .7)],
           [(900, 330, 1.1), (330, 600, .9), (1240, 160, .7)], [(700, 420, .8), (1120, 240, .75), (120, 200, .6)]]
_SKY = ('<div class="asc-sky" aria-hidden="true"><i class="asc-high"></i>'
        + "".join('<svg class="asc-cloud" viewBox="0 0 1440 800" preserveAspectRatio="xMidYMid slice">%s</svg>' % "".join(_cloud(*c) for c in row) for row in _CLOUDS)
        + '<i class="asc-deck"></i><svg class="asc-ground" viewBox="0 0 1440 420" preserveAspectRatio="xMidYMin slice">'
          '<path class="gr-far" d="M0 92 Q180 40 380 78 T760 62 T1120 74 T1440 52 V420 H0 Z"/><path class="gr-mid" d="M0 122 Q260 84 520 112 T1010 98 T1440 110 V420 H0 Z"/>'
          '<g class="gr-tower"><path d="M1290 146 V62 H1310 V146 Z M1276 62 L1282 36 H1318 L1324 62 Z M1270 146 H1390 V112 H1270 Z"/><path class="gr-lamp" d="M1286 56 L1289 42 H1311 L1314 56 Z"/></g>'
          '<path class="gr-land" d="M0 140 H1440 V420 H0 Z"/><path class="gr-run" d="M0 158 H1440 V206 H0 Z"/><path class="gr-dash" d="M0 182 H1440"/></svg>'
          '<div class="asc-plane">' + _PLANE + '</div><i class="asc-scrim"></i><i class="asc-alert"></i><div class="asc-masks">'
        + '<svg viewBox="0 0 120 560"><path class="mk-tube" d="M54 0 V356 M66 0 V356"/><path class="mk-bag" d="M43 428 Q30 486 46 532 Q60 546 74 532 Q90 486 77 428 Z"/><path class="mk-cup" d="M26 374 Q28 350 60 348 Q92 350 94 374 L100 420 Q60 440 20 420 Z"/><path class="mk-rim" d="M20 420 Q60 440 100 420 L99 430 Q60 450 21 430 Z"/><path class="mk-shine" d="M38 372 Q40 362 52 360 L50 414 L36 411 Z"/></svg>' * 5
        + '</div></div>')

_STEPS = [
    ("[[Au sol||On the ground||На земле]]", "[[Ici, on respire sans y penser.||Here, you breathe without thinking.||Здесь мы дышим не задумываясь.]]",
     "[[L'air est dense. Chaque inspiration apporte assez d'oxygène.||The air is dense. Every breath brings enough oxygen.||Воздух плотный. Каждый вдох даёт достаточно кислорода.]]"),
    ("[[En montée||Climbing||Набор высоты]]", "[[Plus haut, l'air se raréfie.||Higher up, the air gets thin.||Чем выше, тем меньше воздуха.]]",
     "[[C'est pour cela que la cabine d'un avion est mise sous pression.||That is why an aircraft cabin is pressurised.||Поэтому в салоне самолёта поддерживают давление.]]"),
    ("[[12 000 mètres||12,000 metres||12 000 метров]]", "[[Sans oxygène : 15 à 20 secondes.||Without oxygen: 15 to 20 seconds.||Без кислорода: от 15 до 20 секунд.]]",
     "[[C'est le temps moyen pendant lequel on peut encore réagir à cette altitude.||That is the average time you can still react at this altitude.||Столько в среднем человек ещё способен действовать на этой высоте.]] <small>[[Source : FAA, AC 61-107||Source: FAA, AC 61-107||Источник: FAA, AC 61-107]]</small>"),
    ("[[Pression perdue||Pressure lost||Давление упало]]", "[[Le masque prend le relais.||The mask takes over.||В дело вступает маска.]]",
     "[[Il donne de l'oxygène le temps que l'avion redescende. Il doit marcher du premier coup : c'est notre métier.||It supplies oxygen while the aircraft descends. It has to work first time: that is our job.||Она даёт кислород, пока самолёт снижается. Она должна сработать с первого раза: это наша работа.]]"),
]
ASCENT = ('<section class="ascent" data-ascent><div class="ascent-stage">' + _SKY
          + '<h2 class="asc-title">[[Montez à 12 000 mètres||Climb to 12,000 metres||Поднимитесь на 12 000 метров]]</h2><ol>'
          + "".join('<li><span class="asc-n">%s</span><h3>%s</h3><p>%s</p>%s</li>' % (n, t, d, btn("@capabilities?q=mask", "[[Vérifier un masque||Check a mask||Проверить маску]]", arrow=True) if i == 3 else "") for i, (n, t, d) in enumerate(_STEPS))
          + '</ol><div class="asc-hud" aria-hidden="true"><p class="asc-alt"><b data-alt>0</b> [[m||m||м]]</p><p><span>[[Pression de l\'air||Air pressure||Давление воздуха]]</span> <b data-air>100 %</b></p><p><span>[[Température||Temperature||Температура]]</span> <b data-temp>15 °C</b></p></div>'
          + '<div class="asc-timer" aria-hidden="true"><svg viewBox="0 0 120 120"><circle class="tm-face" cx="60" cy="60" r="57"/><circle class="tm-track" cx="60" cy="60" r="50"/><circle class="tm-arc" pathLength="100" cx="60" cy="60" r="50"/></svg><p><b data-left>15</b><span>[[secondes||seconds||секунд]]</span></p></div>'
          + '<div class="asc-bars" aria-hidden="true"><i></i><i></i><i></i><i></i></div></div></section>')

# ---------- Banc d'essai ----------
_DIAL = GAUGE.replace('<g class="g-needle">', '<path class="g-zone" pathLength="100" d="M32.5 139 A78 78 0 1 1 167.5 139"/><path class="g-normal" d="M100 14 V32"/><text class="g-label" x="100" y="48">[[Normale||Normal||Норма]]</text><g class="g-needle">')
_RIG = ('<svg class="rig" viewBox="0 0 520 540" aria-hidden="true"><defs><linearGradient id="rig-cyl" x1="0" x2="1"><stop offset="0" stop-color="#1F7A4B"/><stop offset=".35" stop-color="#46C184"/><stop offset="1" stop-color="#17603A"/></linearGradient>'
        '<linearGradient id="rig-water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5BA7E8" stop-opacity=".55"/><stop offset="1" stop-color="#1D4F9A" stop-opacity=".75"/></linearGradient></defs>'
        '<rect class="rg-tank" x="40" y="96" width="320" height="420" rx="26"/><rect fill="url(#rig-water)" x="54" y="128" width="292" height="374" rx="16"/><path class="rg-surface" d="M54 132 Q90 124 127 132 T200 132 T273 132 T346 132"/>'
        '<g class="rg-bubbles"><circle cx="96" cy="470" r="6"/><circle cx="312" cy="450" r="5"/><circle cx="84" cy="420" r="4"/><circle cx="322" cy="486" r="7"/><circle cx="104" cy="490" r="4"/></g>'
        '<g class="rg-cyl"><path fill="url(#rig-cyl)" d="M130 262 Q130 196 178 186 V168 H222 V186 Q270 196 270 262 V440 Q270 476 234 476 H166 Q130 476 130 440 Z"/><path class="rg-hot" d="M130 262 Q130 196 178 186 V168 H222 V186 Q270 196 270 262 V440 Q270 476 234 476 H166 Q130 476 130 440 Z"/><path class="rg-band" d="M130 300 H270 V324 H130 Z"/></g>'
        '<path class="rg-pipe" d="M200 170 V44 Q200 28 216 28 H300"/><rect class="rg-lid" x="28" y="82" width="344" height="24" rx="8"/><rect class="rg-valve" x="182" y="66" width="36" height="22" rx="5"/>'
        '<path class="rg-pipe rg-thin" d="M360 470 H436 V452"/><rect class="rg-tube" x="414" y="120" width="44" height="334" rx="12"/><rect class="rg-level" x="420" y="126" width="32" height="322" rx="8"/><path class="rg-ticks" d="M466 150 h16 M466 200 h10 M466 250 h16 M466 300 h10 M466 350 h16 M466 400 h10"/></svg>')
_SAY = [("idle", "[[Appuyez sur le bouton, sans relâcher.||Press the button and keep holding.||Нажмите кнопку и удерживайте.]]"),
        ("up", "[[La pression monte. Visez la zone verte.||Pressure is rising. Aim for the green zone.||Давление растёт. Цельтесь в зелёную зону.]]"),
        ("zone", "[[Zone verte : relâchez !||Green zone: let go!||Зелёная зона: отпускайте!]]"),
        ("hold", "[[On tient la pression, et on mesure.||Holding the pressure, and measuring.||Держим давление и измеряем.]]"),
        ("low", "[[Pas assez. À cette pression, l'essai ne prouve rien. Réessayez.||Too low. At this pressure the test proves nothing. Try again.||Мало. При таком давлении испытание ничего не доказывает. Попробуйте ещё раз.]]"),
        ("high", "[[Trop haut ! La sécurité a relâché la pression. Réessayez.||Too high! The safety released the pressure. Try again.||Слишком много! Защита сбросила давление. Попробуйте ещё раз.]]"),
        ("ok", "[[Bravo. La bouteille a repris sa forme : elle peut resservir.||Well done. The cylinder has returned to its shape: it can go back into service.||Отлично. Баллон вернул форму: он может служить дальше.]]")]
_FACTS = [("[[De l'eau, pas du gaz||Water, not gas||Вода, а не газ]]", "[[Si la bouteille cède, l'eau est bien moins dangereuse.||If the cylinder gives way, water is far less dangerous.||Если баллон не выдержит, вода намного безопаснее.]]"),
          ("[[Plus fort qu'en vol||Harder than in flight||Сильнее, чем в полёте]]", "[[On dépasse la pression d'usage. La bouteille gonfle très légèrement, c'est normal.||We go above working pressure. The cylinder swells very slightly, which is normal.||Давление выше рабочего. Баллон слегка расширяется, это нормально.]]"),
          ("[[Elle doit reprendre sa forme||It must return to its shape||Он должен вернуть форму]]", "[[Si plus de 10 % de la déformation reste, la plupart des bouteilles sont refusées (règle américaine 49 CFR 180.205).||If more than 10% of the expansion remains, most cylinders are rejected (US rule 49 CFR 180.205).||Если остаётся более 10 % расширения, большинство баллонов бракуют (правило США 49 CFR 180.205).]]")]
BENCH = ('<section class="section bench" data-bench><div class="wrap">'
         + head("", "[[Faites l'essai vous-même.||Run the test yourself.||Проведите испытание сами.]]", "[[Une bouteille doit tenir plus que sa pression normale. À vous de monter dans la zone verte, ni plus, ni moins.||A cylinder must withstand more than its normal pressure. Bring it into the green zone, no more, no less.||Баллон должен выдерживать больше обычного давления. Доведите стрелку до зелёной зоны, не больше и не меньше.]]")
         + '<div class="bench-rig"><div class="bench-tank">' + _RIG + '<span class="bench-stamp" aria-hidden="true">[[Conforme||Passed||Годен]]</span></div><div class="bench-panel"><div class="bench-dial">' + _DIAL + '</div>'
         + '<p class="bench-say" role="status">%s</p>' % _SAY[0][1]
         + '<div class="bench-actions"><button type="button" class="btn btn--primary bench-go" data-press>[[Maintenir pour monter||Hold to build pressure||Удерживайте кнопку]]</button><button type="button" class="btn btn--ghost-light" data-auto>[[Voir l\'essai||Watch the test||Показать испытание]]</button></div>'
         + '<div hidden>' + "".join('<span data-say="%s">%s</span>' % s for s in _SAY) + '</div></div></div><ol class="bench-facts">'
         + "".join('<li><h3>%s</h3><p>%s</p></li>' % f for f in _FACTS)
         + '</ol><p class="note">[[Simulation simplifiée : la déformation est exagérée pour être visible.||Simplified simulation: the expansion is exaggerated so you can see it.||Упрощённая модель: расширение преувеличено для наглядности.]]</p></div></section>')
