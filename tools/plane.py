"""Avion interactif de l'accueil : dessin SVG + 7 points explicatifs."""
from blocks import ARROW

_windows = "".join('<rect x="%d" y="192" width="10" height="15" rx="4"/>' % x for x in range(246, 884, 21) if not 566 <= x <= 590)

_SVG = ('<svg viewBox="40 20 1130 370" role="img" aria-label="[[Dessin d\'un avion de ligne vu de côté||Side view drawing of an airliner||Рисунок авиалайнера сбоку]]">'
        '<g class="pl-tail"><path d="M922 163 L1036 42 Q1042 36 1052 36 L1106 36 Q1114 36 1112 44 L1086 178 Z"/><path class="pl-red" d="M1016 63 L1108 63 L1103 88 L992 88 Z"/></g>'
        '<path class="pl-body" d="M66 224 C70 198 112 168 188 162 C260 158 820 158 900 160 C990 162 1070 170 1136 184 Q1146 188 1136 194 C1060 228 960 260 860 263 L196 265 C116 264 62 250 66 224 Z"/>'
        '<path class="pl-belly" d="M70 236 C200 246 800 246 1010 238 C960 252 910 262 860 263 L196 265 C126 264 80 254 70 236 Z"/>'
        '<path class="pl-glass" d="M112 194 C124 184 140 177 158 173 L166 192 L114 200 Z"/><path class="pl-line" d="M136 180 L141 196"/>'
        '<g class="pl-win">%s</g>'
        '<g class="pl-door"><rect x="203" y="181" width="24" height="56" rx="6"/><rect x="567" y="185" width="17" height="32" rx="5"/><rect x="896" y="181" width="24" height="56" rx="6"/></g>'
        '<rect class="pl-hold" x="752" y="234" width="80" height="24" rx="4"/>'
        '<path class="pl-stab" d="M1000 196 L1126 218 Q1140 220 1152 218 L1098 192 Z"/>'
        '<path class="pl-slide" d="M205 238 L227 238 L172 372 L118 372 Z"/><path class="pl-line pl-slide-l" d="M214 240 L144 370"/>'
        '<path class="pl-wing" d="M448 243 L690 322 L742 300 L748 322 L762 322 L640 243 Z"/>'
        '<g class="pl-eng"><path d="M494 282 Q560 270 634 292 L634 306 Q560 334 494 324 Q482 303 494 282 Z"/><path class="pl-line" d="M508 281 Q498 303 508 325"/></g>'
        '<path class="pl-ground" d="M40 373 H1170"/></svg>') % _windows

# x %, y %, nom, a quoi ca sert, ce que fait Bigata, page
_ITEMS = [
    (8.2, 46, "[[Masque des pilotes||Pilots' mask||Маска пилотов]]", "[[Si l'air manque ou s'il y a de la fumée dans le poste de pilotage, le pilote l'enfile d'une seule main, en quelques secondes.||If air runs short or smoke enters the cockpit, the pilot puts it on with one hand, in seconds.||При нехватке воздуха или дыме в кабине пилот надевает её одной рукой за секунды.]]",
     "[[Nous réparons le masque et son régulateur, puis nous le testons au banc.||We repair the mask and its regulator, then test it on the bench.||Ремонтируем маску и её регулятор, затем испытываем на стенде.]]", "oxygen-systems-mro"),
    (33, 38, "[[Oxygène des passagers||Passenger oxygen||Кислород для пассажиров]]", "[[Ce sont les masques qui tombent du plafond quand la pression baisse dans la cabine.||These are the masks that drop from the ceiling when cabin pressure falls.||Это маски, которые выпадают с потолка при падении давления в салоне.]]",
     "[[Nous révisons les masques, les régulateurs et les bouteilles d'oxygène.||We overhaul the masks, regulators and oxygen cylinders.||Ремонтируем маски, регуляторы и кислородные баллоны.]]", "oxygen-systems-mro"),
    (9.6, 79, "[[Toboggan d'évacuation||Escape slide||Аварийный трап]]", "[[Il se gonfle à l'ouverture de la porte pour faire descendre les passagers très vite.||It inflates when the door opens so passengers can get out fast.||Надувается при открытии двери, чтобы пассажиры быстро покинули самолёт.]]",
     "[[Nous testons et rechargeons la bouteille de gaz qui le gonfle.||We test and recharge the gas cylinder that inflates it.||Испытываем и заряжаем газовый баллон, который его надувает.]]", "evacuation-equipment-mro"),
    (24, 55, "[[Extincteur de cabine||Cabin extinguisher||Огнетушитель в салоне]]", "[[L'équipage s'en sert pour éteindre un départ de feu à bord.||The crew uses it to put out a small fire on board.||Экипаж тушит им возгорание на борту.]]",
     "[[Nous le contrôlons, le pesons et le rechargeons.||We inspect it, weigh it and recharge it.||Проверяем, взвешиваем и перезаряжаем.]]", "fire-extinguisher-mro"),
    (46, 77, "[[Extincteur de moteur||Engine extinguisher||Система пожаротушения двигателя]]", "[[En cas de feu moteur, le pilote le déclenche depuis son siège.||If an engine catches fire, the pilot triggers it from the cockpit.||При пожаре двигателя пилот включает её со своего места.]]",
     "[[Nous révisons la bouteille et nous testons son déclencheur.||We overhaul the bottle and test its trigger.||Ремонтируем баллон и проверяем его пусковое устройство.]]", "fire-extinguisher-mro"),
    (53.5, 44, "[[Gilet de sauvetage||Life vest||Спасательный жилет]]", "[[Rangé près de votre siège, il se gonfle en une seconde grâce à une petite cartouche de gaz.||Stored by your seat, it inflates in a second thanks to a small gas cartridge.||Хранится у вашего кресла и мгновенно надувается от маленького баллончика с газом.]]",
     "[[Nous testons les dispositifs de gonflage au CO2, pour les gilets comme pour les radeaux.||We test the CO2 inflation devices, for vests and for rafts.||Испытываем системы надувания CO2 для жилетов и плотов.]]", "evacuation-equipment-mro"),
    (66.6, 61, "[[Extincteur de soute||Cargo hold extinguisher||Пожаротушение багажного отсека]]", "[[Personne ne peut aller dans la soute pendant le vol : ce sont des bouteilles fixes qui y éteignent le feu.||Nobody can enter the hold in flight, so fixed bottles put out a fire there.||В полёте в отсек не попасть, поэтому огонь там тушат стационарные баллоны.]]",
     "[[Nous les révisons et nous vérifions leur solidité sous pression.||We overhaul them and check their strength under pressure.||Ремонтируем их и проверяем прочность под давлением.]]", "hydrostatic-test-cylinder-requalification"),
]

PLANE = ('<div class="plane" data-plane data-reveal><div class="plane-stage">' + _SVG + "".join(
    '<button type="button" class="pin" style="left:%s%%;top:%s%%" aria-controls="plane-%d" aria-label="%s">%d</button>' % (x, y, n, t, n)
    for n, (x, y, t, *_r) in enumerate(_ITEMS, 1)) + '</div><div class="plane-names" aria-hidden="true">' + "".join(
    '<button type="button" tabindex="-1" data-pin="%d"><b>%d</b> %s</button>' % (n, n, it[2]) for n, it in enumerate(_ITEMS, 1)) + '</div><div class="plane-info" aria-live="polite">' + "".join(
    '<article class="plane-item" id="plane-%d"><h3><b>%d</b> %s</h3><div><h4>[[À quoi ça sert||What it is for||Для чего это]]</h4><p>%s</p></div><div><h4>[[Ce que nous faisons||What we do||Что делаем мы]]</h4><p>%s</p><a class="link-arrow" href="@%s">[[En savoir plus||Learn more||Подробнее]] %s</a></div></article>'
    % (n, n, t, a, b, s, ARROW) for n, (_x, _y, t, a, b, s) in enumerate(_ITEMS, 1)) + '</div></div>')
