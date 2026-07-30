/* =========================================================
   ATELIERS BIGATA / i18n  (vanilla, no deps)
   Default language: FR. Switch: FR / EN / RU.
   Translates any element carrying data-i18n="key" (text),
   data-i18n-ph="key" (input placeholder) or
   data-i18n-html="key" (innerHTML, use sparingly).
   Persists choice in localStorage("bigata_lang").
   ========================================================= */
(function () {
  "use strict";

  var DEFAULT = "fr";
  var LANGS = ["fr", "en", "ru"];

  /* ---- Dictionary ------------------------------------------------ */
  var T = {
    /* shared chrome */
    "brand.sub":        { fr: "MRO ÉQUIPEMENTS DE SÉCURITÉ", en: "SAFETY EQUIPMENT MRO", ru: "ТО АВАРИЙНОГО ОБОРУДОВАНИЯ" },
    "nav.aviation":     { fr: "Aviation", en: "Aviation", ru: "Авиация" },
    "nav.capabilities": { fr: "Capacités", en: "Capabilities", ru: "Возможности" },
    "nav.spareparts":   { fr: "Pièces détachées", en: "Spare Parts", ru: "Запчасти" },
    "nav.logistics":    { fr: "Logistique", en: "Logistics", ru: "Логистика" },
    "nav.industry":     { fr: "Industrie", en: "Industry", ru: "Промышленность" },
    "nav.certifications": { fr: "Certifications", en: "Certifications", ru: "Сертификаты" },
    "nav.about":        { fr: "À propos", en: "About", ru: "О компании" },
    "nav.career":       { fr: "Carrières", en: "Career", ru: "Карьера" },
    "nav.contact":      { fr: "Contact", en: "Contact", ru: "Контакты" },
    "btn.quote":        { fr: "Demander un devis", en: "Request a quote", ru: "Запросить расчёт" },

    /* hero */
    "hero.kicker": { fr: "Atelier agréé depuis 1942", en: "Certified repair station since 1942", ru: "Сертифицированная ремонтная станция с 1942 года" },
    "hero.h1":     { fr: "MRO des équipements de sécurité aéronautiques, pièces détachées et logistique.", en: "Aircraft safety equipment MRO, spare parts and logistics.", ru: "ТО авиационного аварийно-спасательного оборудования, запчасти и логистика." },
    "hero.lead":   { fr: "Réparation, essai et révision des systèmes d'oxygène, extincteurs, équipements d'évacuation et composants de sécurité sous pression. Agréé EASA et FAA Part 145.", en: "Repair, test and overhaul of oxygen systems, fire extinguishers, evacuation equipment and pressurized safety components. Approved under EASA and FAA Part 145.", ru: "Ремонт, испытания и капитальный ремонт кислородных систем, огнетушителей, эвакуационного оборудования и защитных компонентов под давлением. Одобрено по EASA и FAA Part 145." },
    "hero.cta_cap": { fr: "Voir les capacités", en: "Check capabilities", ru: "Проверить возможности" },
    "hero.cta_inv": { fr: "Voir le stock", en: "Check inventory", ru: "Проверить наличие" },

    /* proof bar */
    "proof.established":  { fr: "Fondée en", en: "Established", ru: "Основана" },
    "proof.capabilities": { fr: "Capacités", en: "Capabilities", ru: "Возможности" },
    "proof.repairs":      { fr: "Réparations / an", en: "Repairs / year", ru: "Ремонтов в год" },
    "proof.customers":    { fr: "Clients actifs", en: "Active customers", ru: "Активных клиентов" },
    "proof.technicians":  { fr: "Techniciens", en: "Technicians", ru: "Специалистов" },
    "proof.base":         { fr: "Bordeaux-Mérignac", en: "Bordeaux-Mérignac", ru: "Бордо-Мериньяк" },

    /* equipment section */
    "eq.kicker": { fr: "Équipements critiques, support certifié", en: "Critical equipment, certified support", ru: "Критическое оборудование, сертифицированная поддержка" },
    "eq.h2":     { fr: "Cinq familles d'équipements maîtrisées jusqu'à la référence.", en: "Five equipment families we know down to the part number.", ru: "Пять семейств оборудования, которые мы знаем до номера детали." },
    "eq.lead":   { fr: "Nous intervenons sur les équipements sous pression et de survie qui maintiennent l'aéronef en état de navigabilité. Pas un catalogue étendu, un périmètre ciblé traité sous procédures agréées.", en: "We work on the pressurized and life support equipment that keeps aircraft airworthy. Not a broad catalogue, a focused scope handled under approved procedures.", ru: "Мы работаем с оборудованием под давлением и системами жизнеобеспечения, поддерживающими лётную годность воздушного судна. Не широкий каталог, а сфокусированный объём работ по одобренным процедурам." },

    "eq.fire.h": { fr: "Extincteurs", en: "Fire extinguishers", ru: "Огнетушители" },
    "eq.fire.p": { fr: "Bouteilles cabine, moteur, soute et APU. Essai de décharge, recharge, requalification hydrostatique et révision.", en: "Cabin, engine, cargo and APU bottles. Discharge testing, refill, hydrostatic requalification and overhaul.", ru: "Баллоны кабины, двигателя, грузового отсека и ВСУ. Испытание разряда, дозаправка, гидростатическая переаттестация и капремонт." },
    "eq.fire.l1": { fr: "Halon 1211 / 1301", en: "Halon 1211 / 1301", ru: "Halon 1211 / 1301" },
    "eq.fire.l2": { fr: "Test squib", en: "Squib test", ru: "Проверка пиропатрона" },
    "eq.fire.l3": { fr: "Pesée et recharge", en: "Weigh & recharge", ru: "Взвешивание и дозаправка" },

    "eq.oxy.h": { fr: "Systèmes d'oxygène", en: "Oxygen systems", ru: "Кислородные системы" },
    "eq.oxy.p": { fr: "Masques équipage et passagers, régulateurs, bouteilles et valves de remplissage. Réparation, révision et essai en pression.", en: "Crew and passenger masks, regulators, cylinders and filler valves. Repair, overhaul and pressure test.", ru: "Маски экипажа и пассажиров, регуляторы, баллоны и заправочные клапаны. Ремонт, капремонт и испытание давлением." },
    "eq.oxy.l1": { fr: "Bouteilles composites", en: "Composite bottles", ru: "Композитные баллоны" },
    "eq.oxy.l2": { fr: "Régulateurs", en: "Regulators", ru: "Регуляторы" },
    "eq.oxy.l3": { fr: "Masques", en: "Masks", ru: "Маски" },

    "eq.evac.h": { fr: "Systèmes d'évacuation", en: "Evacuation systems", ru: "Системы эвакуации" },
    "eq.evac.p": { fr: "Toboggans d'évacuation, radeaux-toboggans et leurs réservoirs de gonflage. Inspection, essai et requalification des réservoirs.", en: "Escape slides, slide/rafts and their inflation reservoirs. Inspection, test and reservoir requalification.", ru: "Аварийные трапы, трапы-плоты и их баллоны наддува. Инспекция, испытание и переаттестация баллонов." },
    "eq.evac.l1": { fr: "Toboggans", en: "Slides", ru: "Трапы" },
    "eq.evac.l2": { fr: "Radeaux-toboggans", en: "Slide/rafts", ru: "Трапы-плоты" },
    "eq.evac.l3": { fr: "Réservoirs", en: "Reservoirs", ru: "Баллоны" },

    "eq.inf.h": { fr: "Gonflables", en: "Inflatables", ru: "Надувные средства" },
    "eq.inf.p": { fr: "Radeaux et gilets de sauvetage, flotteurs d'hélicoptère. Ensembles de gonflage CO2, bouteilles et contrôles de flottabilité.", en: "Life rafts, life vests and helicopter floats. CO2 inflation assemblies, cylinders and buoyancy checks.", ru: "Спасательные плоты, жилеты и поплавки вертолётов. Узлы наддува CO2, баллоны и проверка плавучести." },
    "eq.inf.l1": { fr: "Radeaux de sauvetage", en: "Life rafts", ru: "Спасательные плоты" },
    "eq.inf.l2": { fr: "Gilets de sauvetage", en: "Life vests", ru: "Спасательные жилеты" },
    "eq.inf.l3": { fr: "Flotteurs", en: "Floats", ru: "Поплавки" },

    "eq.press.h": { fr: "Récipients sous pression", en: "Pressurized vessels", ru: "Сосуды под давлением" },
    "eq.press.p": { fr: "Bouteilles et réservoirs haute pression. Essai hydrostatique US DOT et requalification des bouteilles en interne.", en: "High pressure cylinders and reservoirs. US DOT hydrostatic testing and cylinder requalification in house.", ru: "Баллоны и резервуары высокого давления. Гидростатические испытания US DOT и переаттестация баллонов собственными силами." },
    "eq.press.l1": { fr: "Essai hydrostatique", en: "Hydrostatic test", ru: "Гидростатическое испытание" },
    "eq.press.l2": { fr: "Requalification", en: "Requalification", ru: "Переаттестация" },
    "eq.press.l3": { fr: "Traçabilité", en: "Traceability", ru: "Прослеживаемость" },

    "eq.cta.kicker": { fr: "Non répertorié ?", en: "Not listed?", ru: "Нет в списке?" },
    "eq.cta.h": { fr: "Envoyez-nous une référence.", en: "Send us a part number.", ru: "Пришлите нам номер детали." },
    "eq.cta.p": { fr: "Nos responsables capacités étudient les nouvelles références et confirment le périmètre, la cote et le délai.", en: "Our capability managers review new references and confirm work scope, rating and turnaround.", ru: "Наши менеджеры по возможностям изучают новые референсы и подтверждают объём работ, рейтинг и сроки." },
    "eq.cta.link": { fr: "Soumettre une référence", en: "Submit a PN for review", ru: "Отправить деталь на рассмотрение" },

    /* MRO services */
    "mro.kicker": { fr: "Services MRO", en: "MRO services", ru: "Услуги ТО" },
    "mro.h2":     { fr: "De l'inspection au support AOG, dans un seul atelier.", en: "From inspection to AOG support, handled in one shop.", ru: "От инспекции до поддержки AOG в одном цехе." },
    "mro.lead":   { fr: "Chaque unité est traitée selon des procédures de maintenance agréées, des exigences de traçabilité et les normes aéronautiques applicables. Le délai standard est de 2 à 3 semaines. Les travaux urgents sont expédiés en moins de 5 jours ouvrés.", en: "Each unit is processed under approved maintenance procedures, traceability requirements and applicable aviation standards. Standard turnaround is 2 to 3 weeks. Expedited work ships in under 5 working days.", ru: "Каждое изделие обрабатывается по одобренным процедурам ТО, требованиям прослеживаемости и применимым авиационным стандартам. Стандартный срок — 2–3 недели. Срочные работы отгружаются менее чем за 5 рабочих дней." },
    "mro.s1.h": { fr: "Inspection et essai", en: "Inspection & test", ru: "Инспекция и испытание" },
    "mro.s1.p": { fr: "Contrôle à réception, essais fonctionnels et en pression selon les données OEM.", en: "Incoming survey, functional and pressure testing against OEM data.", ru: "Входной контроль, функциональные и пневмоиспытания по данным OEM." },
    "mro.s2.h": { fr: "Réparation et révision", en: "Repair & overhaul", ru: "Ремонт и капремонт" },
    "mro.s2.p": { fr: "Démontage complet, remplacement des pièces à durée de vie limitée, remontage et certification.", en: "Full strip, replacement of life-limited parts, reassembly and certification.", ru: "Полная разборка, замена деталей с ограниченным ресурсом, сборка и сертификация." },
    "mro.s3.h": { fr: "Essai hydrostatique", en: "Hydrostatic test", ru: "Гидростатическое испытание" },
    "mro.s3.p": { fr: "Requalification de bouteilles agréée US DOT, RIN C968, avec procès-verbaux poinçonnés.", en: "US DOT approved cylinder requalification, RIN C968, with stamped records.", ru: "Переаттестация баллонов, одобренная US DOT, RIN C968, с клеймёнными протоколами." },
    "mro.s4.h": { fr: "Échange et prêt", en: "Exchange & loan", ru: "Обмен и аренда" },
    "mro.s4.p": { fr: "Unités en état de service depuis le stock pour maintenir l'aéronef en vol pendant la réparation.", en: "Serviceable units from stock to keep aircraft flying while yours is worked.", ru: "Исправные изделия со склада, чтобы самолёт летал, пока ваше в работе." },
    "mro.s5.h": { fr: "Délai urgent", en: "Urgent TAT", ru: "Срочный TAT" },
    "mro.s5.p": { fr: "Canal accéléré pour les situations AOG et les délais courts, sous 5 jours.", en: "Expedited channel for AOG and short turnaround requirements, under 5 days.", ru: "Ускоренный канал для AOG и коротких сроков, менее 5 дней." },
    "mro.s6.h": { fr: "Porte-à-porte", en: "Door-to-door", ru: "От двери до двери" },
    "mro.s6.p": { fr: "Transport dédouané, conforme marchandises dangereuses, routé via l'aéroport de BOD.", en: "Customs cleared, dangerous goods compliant transport routed via BOD airport.", ru: "Растаможенная перевозка опасных грузов через аэропорт BOD." },
    "mro.s7.h": { fr: "Traçabilité", en: "Traceability", ru: "Прослеживаемость" },
    "mro.s7.p": { fr: "Documentation complète, EASA Form 1 et FAA 8130-3 selon l'agrément applicable.", en: "Full documentation, EASA Form 1 and FAA 8130-3 as applicable per approval.", ru: "Полная документация, EASA Form 1 и FAA 8130-3 согласно применимому одобрению." },
    "mro.all": { fr: "Tous les services MRO", en: "All MRO services", ru: "Все услуги ТО" },

    /* capabilities search */
    "cap.kicker": { fr: "Recherche de capacités", en: "Capabilities search", ru: "Поиск возможностей" },
    "cap.h2":     { fr: "Vérifiez une référence avant de l'envoyer.", en: "Check a part number before you send it.", ru: "Проверьте деталь перед отправкой." },
    "cap.lead":   { fr: "Recherchez plus de 3 000 références agréées par numéro de pièce, OEM ou chapitre ATA. Chaque ligne indique les travaux autorisés et la cote EASA et FAA. Si une référence n'est pas listée, soumettez-la pour étude.", en: "Search 3,000+ approved references by part number, OEM or ATA chapter. Each line shows the work allowed and the rating under EASA and FAA. If a reference is not listed, submit it for review.", ru: "Ищите более 3 000 одобренных референсов по номеру детали, OEM или главе ATA. В каждой строке указаны допустимые работы и рейтинг по EASA и FAA. Если референса нет в списке, отправьте его на рассмотрение." },
    "cap.ph":     { fr: "Rechercher par référence, OEM ou désignation", en: "Search part number, OEM or designation", ru: "Поиск по детали, OEM или обозначению" },
    "cap.alloem": { fr: "Tous les OEM", en: "All OEMs", ru: "Все OEM" },
    "cap.allata": { fr: "Tous les ATA", en: "All ATA", ru: "Все ATA" },
    "cap.th.pn":  { fr: "Référence", en: "Part number", ru: "Номер детали" },
    "cap.th.des": { fr: "Désignation", en: "Designation", ru: "Обозначение" },
    "cap.th.oem": { fr: "OEM", en: "OEM", ru: "OEM" },
    "cap.th.ata": { fr: "ATA", en: "ATA", ru: "ATA" },
    "cap.th.easa": { fr: "Cote EASA", en: "Rating EASA", ru: "Рейтинг EASA" },
    "cap.th.work": { fr: "Travaux autorisés", en: "Work allowed", ru: "Допустимые работы" },
    "cap.th.faa": { fr: "Cote FAA", en: "Rating FAA", ru: "Рейтинг FAA" },
    "cap.empty":  { fr: "Aucune référence correspondante dans la liste publique.", en: "No matching reference in the public list.", ru: "Нет подходящего референса в публичном списке." },
    "cap.empty.btn": { fr: "Soumettre une référence pour étude", en: "Submit a PN for capability review", ru: "Отправить деталь на оценку возможности" },

    /* inventory */
    "inv.kicker": { fr: "Stock", en: "Inventory", ru: "Наличие" },
    "inv.h2":     { fr: "Pièces neuves et en état de service, prêtes à expédier.", en: "Serviceable and new spare parts, ready to ship.", ru: "Новые и исправные запчасти, готовые к отгрузке." },
    "inv.lead":   { fr: "Composants de sécurité rotables tenus en stock, avec état, traçabilité et emplacement sur chaque ligne. Besoin de plusieurs références à la fois ? Envoyez votre liste de pièces déposées et nous chiffrons le lot.", en: "Rotable safety components held in stock with condition, trace and location on every line. Need several references at once? Send us your removed parts list and we quote the batch.", ru: "Оборотные защитные компоненты на складе с указанием состояния, прослеживаемости и места хранения в каждой строке. Нужно несколько референсов сразу? Пришлите список снятых деталей — рассчитаем партию." },
    "inv.ph":     { fr: "Rechercher le stock par référence", en: "Search stock by part number", ru: "Поиск склада по номеру детали" },
    "inv.allcond": { fr: "Tous les états", en: "All conditions", ru: "Все состояния" },
    "inv.th.pn":  { fr: "Référence", en: "Part number", ru: "Номер детали" },
    "inv.th.id":  { fr: "Identification", en: "Identification", ru: "Идентификация" },
    "inv.th.stock": { fr: "Stock", en: "Stock", ru: "Склад" },
    "inv.th.cond": { fr: "État", en: "Condition", ru: "Состояние" },
    "inv.th.trace": { fr: "Traçabilité", en: "Trace", ru: "Прослеживаемость" },
    "inv.th.action": { fr: "Action", en: "Action", ru: "Действие" },
    "inv.empty":  { fr: "Absent de la liste de stock publiée.", en: "Not in the published stock list.", ru: "Отсутствует в опубликованном списке склада." },
    "inv.empty.btn": { fr: "Demander un devis pièces détachées", en: "Request a spare parts quote", ru: "Запросить расчёт на запчасти" },
    "inv.open": { fr: "Ouvrir le stock complet", en: "Open full inventory", ru: "Открыть весь склад" },
    "inv.send": { fr: "Envoyer une liste de pièces déposées", en: "Send a removed parts list", ru: "Отправить список снятых деталей" },

    /* certifications */
    "cert.kicker": { fr: "Certifications et agréments", en: "Certifications and approvals", ru: "Сертификаты и одобрения" },
    "cert.h2":     { fr: "Des agréments téléchargeables, pas seulement revendiqués.", en: "Approvals you can download, not just claim.", ru: "Одобрения, которые можно скачать, а не только заявить." },
    "cert.lead":   { fr: "Notre statut d'atelier agréé et notre système qualité sont auditables. Les certificats sont publics et tenus à jour.", en: "Our repair station status and quality system are auditable. Certificates are public and kept current.", ru: "Наш статус ремонтной станции и система качества подлежат аудиту. Сертификаты общедоступны и поддерживаются в актуальном состоянии." },
    "cert.maint": { fr: "MAINTENANCE", en: "MAINTENANCE", ru: "ТО" },
    "cert.quality": { fr: "QUALITÉ", en: "QUALITY", ru: "КАЧЕСТВО" },
    "cert.pressure": { fr: "PRESSION", en: "PRESSURE", ru: "ДАВЛЕНИЕ" },
    "cert.easa.p": { fr: "Organisme de maintenance agréé pour les équipements de sécurité.", en: "Approved maintenance organisation for safety equipment.", ru: "Одобренная организация по ТО аварийного оборудования." },
    "cert.faa.p": { fr: "Atelier de réparation agréé selon la réglementation FAA.", en: "Approved repair station under FAA regulations.", ru: "Одобренная ремонтная станция по правилам FAA." },
    "cert.iso.ref": { fr: "Maintenance et négoce", en: "Maintenance & trade", ru: "ТО и торговля" },
    "cert.iso.p": { fr: "Système qualité pour la maintenance et le négoce de pièces aéronautiques.", en: "Quality system for the maintenance and trade of aeronautical parts.", ru: "Система качества для ТО и торговли авиационными деталями." },
    "cert.dot.h": { fr: "Hydrostatique US DOT", en: "US DOT hydrostatic", ru: "Гидростатика US DOT" },
    "cert.dot.p": { fr: "Installation agréée pour l'essai hydrostatique et la requalification des bouteilles.", en: "Approved facility for hydrostatic test and cylinder requalification.", ru: "Одобренный участок для гидростатических испытаний и переаттестации баллонов." },
    "cert.open": { fr: "Ouvrir le centre de certification", en: "Open certification centre", ru: "Открыть центр сертификации" },

    /* logistics */
    "logi.kicker": { fr: "Logistique et marchandises réglementées", en: "Logistics and regulated goods", ru: "Логистика и регулируемые грузы" },
    "logi.h2":     { fr: "Les formalités que la plupart des transitaires refusent.", en: "The paperwork most freight forwarders will not touch.", ru: "Оформление, за которое большинство экспедиторов не берётся." },
    "logi.lead":   { fr: "Les équipements de sécurité voyagent en marchandises dangereuses. Notre équipe est formée ADR et IATA et détient les habilitations pour transporter ce que d'autres déclinent.", en: "Safety equipment travels as dangerous goods. Our team is ADR and IATA trained and holds the licensing to move what others decline.", ru: "Аварийное оборудование перевозится как опасный груз. Наша команда обучена по ADR и IATA и имеет разрешения перевозить то, от чего другие отказываются." },
    "logi.c1.h": { fr: "Marchandises dangereuses", en: "Dangerous goods", ru: "Опасные грузы" },
    "logi.c1.p": { fr: "Gaz de classe 2 et matières dangereuses associées, déclarés et emballés selon l'IATA DGR.", en: "Class 2 gases and related hazmat, declared and packed to IATA DGR.", ru: "Газы класса 2 и связанные опасные вещества, декларированные и упакованные по IATA DGR." },
    "logi.c2.h": { fr: "Halon et explosifs", en: "Halon & explosives", ru: "Halon и взрывчатые вещества" },
    "logi.c2.p": { fr: "Habilitation à manipuler les gaz halon et les dispositifs pyrotechniques (squibs).", en: "Licensing to handle halon gases and pyrotechnic squib devices.", ru: "Разрешение на обращение с газами halon и пиротехническими пиропатронами." },
    "logi.c3.h": { fr: "Conteneurs DOT31FP", en: "DOT31FP containers", ru: "Контейнеры DOT31FP" },
    "logi.c3.p": { fr: "Conteneurs agréés d'expédition de bouteilles d'oxygène tenus en stock pour l'envoi.", en: "Approved oxygen bottle shipping containers held in stock for outbound.", ru: "Одобренные контейнеры для отправки кислородных баллонов на складе." },
    "logi.c4.h": { fr: "Douane et routage BOD", en: "Customs & BOD routing", ru: "Таможня и маршрутизация BOD" },
    "logi.c4.p": { fr: "Dédouané porte à porte avec lettres de transport aérien routées via Bordeaux-Mérignac.", en: "Cleared door to door with airwaybills routed via Bordeaux-Mérignac.", ru: "Растаможено от двери до двери с авианакладными через Бордо-Мериньяк." },
    "logi.see": { fr: "Voir la capacité logistique", en: "See logistics capability", ru: "Смотреть логистические возможности" },

    /* industry */
    "ind.kicker": { fr: "Industrie", en: "Industry", ru: "Промышленность" },
    "ind.h2":     { fr: "Travaux sous pression hors aéronautique, sur un périmètre ciblé.", en: "Non-aviation pressure work, on a focused scope.", ru: "Работы под давлением вне авиации, в сфокусированном объёме." },
    "ind.lead":   { fr: "Depuis septembre 2024, notre activité industrielle se concentre sur deux services pour les pièces usinées, avec les mêmes procédures et la même traçabilité que nos travaux aéronautiques.", en: "Since September 2024, our industrial activity is centred on two services for machined parts, delivered with the same procedures and traceability as our aviation work.", ru: "С сентября 2024 года наша промышленная деятельность сосредоточена на двух услугах для обработанных деталей с теми же процедурами и прослеживаемостью, что и в авиации." },
    "ind.f1.h": { fr: "Décontamination des pièces usinées", en: "Decontamination of machined parts", ru: "Дезактивация обработанных деталей" },
    "ind.f1.p": { fr: "Nettoyage contrôlé des composants pour service pression et oxygène.", en: "Controlled cleaning of components for pressure and oxygen service.", ru: "Контролируемая очистка компонентов для работы под давлением и с кислородом." },
    "ind.f2.h": { fr: "Essai en pression des pièces usinées", en: "Pressure testing of machined parts", ru: "Испытание обработанных деталей давлением" },
    "ind.f2.p": { fr: "Essai de tenue et d'étanchéité avec résultats enregistrés.", en: "Proof and leak testing with recorded results.", ru: "Испытания на прочность и герметичность с записью результатов." },
    "ind.btn": { fr: "Services industrie", en: "Industry services", ru: "Промышленные услуги" },

    /* about */
    "about.kicker": { fr: "À propos", en: "About", ru: "О компании" },
    "about.h2":     { fr: "Quatre-vingts ans sur un seul problème : la pression et la sécurité.", en: "Eighty years on one problem: pressure and safety.", ru: "Восемьдесят лет над одной задачей: давление и безопасность." },
    "about.lead":   { fr: "Bigata répare les équipements de sécurité aéronautiques depuis 1942, depuis un site unique près de Bordeaux-Mérignac. Cinquante techniciens, un atelier, un périmètre assez étroit pour être maîtrisé et assez large pour maintenir un opérateur soutenu.", en: "Bigata has repaired aircraft safety equipment since 1942 from a single site near Bordeaux-Mérignac. Fifty technicians, one workshop, a scope narrow enough to master and broad enough to keep an operator supported.", ru: "Bigata ремонтирует авиационное аварийное оборудование с 1942 года на единственной площадке рядом с Бордо-Мериньяк. Пятьдесят специалистов, один цех, объём достаточно узкий, чтобы им владеть, и достаточно широкий, чтобы поддерживать эксплуатанта." },
    "about.k1": { fr: "RÉPARATIONS PAR AN", en: "REPAIRS PER YEAR", ru: "РЕМОНТОВ В ГОД" },
    "about.k2": { fr: "CLIENTS ACTIFS", en: "ACTIVE CUSTOMERS", ru: "АКТИВНЫХ КЛИЕНТОВ" },
    "about.btn": { fr: "Lire l'histoire", en: "Read the story", ru: "Читать историю" },

    /* mission cta */
    "mc.kicker": { fr: "Contrôle de mission", en: "Mission control", ru: "Центр управления" },
    "mc.h2":     { fr: "Dites-nous ce dont l'aéronef a besoin. Nous prenons le relais.", en: "Tell us what the aircraft needs. We route it from here.", ru: "Скажите, что нужно воздушному судну. Дальше — за нами." },
    "mc.lead":   { fr: "Une seule équipe pour les vérifications de capacité, les pièces détachées, la logistique réglementée et le support technique. Choisissez un canal et joignez le bon interlocuteur dès le premier message.", en: "One team for capability checks, spare parts, regulated logistics and technical support. Pick a channel and reach the right desk on the first message.", ru: "Одна команда для проверки возможностей, запчастей, регулируемой логистики и техподдержки. Выберите канал и попадите на нужный отдел с первого сообщения." },
    "mc.c1.h": { fr: "Vérifier une capacité", en: "Check a capability", ru: "Проверить возможность" },
    "mc.c1.p": { fr: "Soumettez une référence et obtenez les travaux autorisés, la cote et le délai.", en: "Submit a part number and get the work allowed, rating and turnaround.", ru: "Отправьте номер детали и получите допустимые работы, рейтинг и сроки." },
    "mc.c2.h": { fr: "Chiffrer une pièce", en: "Quote a spare part", ru: "Рассчитать запчасть" },
    "mc.c2.p": { fr: "Envoyez une liste de pièces déposées et nous chiffrons le lot avec état et traçabilité.", en: "Send a removed parts list and we price the batch with condition and trace.", ru: "Пришлите список снятых деталей — рассчитаем партию с состоянием и прослеживаемостью." },
    "mc.c3.h": { fr: "Joindre la logistique", en: "Reach the logistics team", ru: "Связаться с логистикой" },
    "mc.c3.p": { fr: "Transport de marchandises dangereuses, halon et bouteilles sous pression, dédouané porte à porte.", en: "Move dangerous goods, halon and pressurized cylinders, cleared door to door.", ru: "Перевозка опасных грузов, halon и баллонов под давлением, растаможено от двери до двери." },
    "mc.c4.h": { fr: "Envoyer une demande technique", en: "Send a technical request", ru: "Отправить техническую заявку" },
    "mc.c4.p": { fr: "Délai urgent, support AOG ou question documentaire pour l'atelier.", en: "Urgent turnaround, AOG support or a documentation question for the shop.", ru: "Срочный срок, поддержка AOG или вопрос по документации для цеха." },
    "mc.open": { fr: "Ouvrir", en: "Open", ru: "Открыть" },

    /* footer */
    "foot.about": { fr: "Atelier agréé pour les systèmes d'oxygène, extincteurs, équipements d'évacuation et composants de sécurité sous pression des aéronefs, depuis 1942.", en: "Certified repair station for aircraft oxygen systems, fire extinguishers, evacuation equipment and pressurized safety components since 1942.", ru: "Сертифицированная ремонтная станция для кислородных систем, огнетушителей, эвакуационного оборудования и защитных компонентов под давлением воздушных судов с 1942 года." },
    "foot.h.mro": { fr: "MRO", en: "MRO", ru: "ТО" },
    "foot.h.company": { fr: "Entreprise", en: "Company", ru: "Компания" },
    "foot.h.contact": { fr: "Contact", en: "Contact", ru: "Контакты" },
    "foot.aviation": { fr: "MRO Aviation", en: "Aviation MRO", ru: "ТО авиации" },
    "foot.spareparts": { fr: "Pièces détachées", en: "Spare parts", ru: "Запчасти" },
    "foot.rights": { fr: "Tous droits réservés.", en: "All rights reserved.", ru: "Все права защищены." },
    "foot.legal": { fr: "Mentions légales", en: "Legal notice", ru: "Правовая информация" },
    "foot.terms": { fr: "Conditions de vente", en: "Terms of sale", ru: "Условия продажи" },
    "foot.eu": { fr: "Cofinancement UE", en: "EU co-financing", ru: "Софинансирование ЕС" },

    /* dynamic table strings (used by main.js) */
    "tbl.reqquote":     { fr: "Demander un devis", en: "Request quote", ru: "Запросить расчёт" },
    "tbl.cap.one":      { fr: "capacité", en: "capability", ru: "возможность" },
    "tbl.cap.many":     { fr: "capacités", en: "capabilities", ru: "возможностей" },
    "tbl.ref.one":      { fr: "référence", en: "reference", ru: "референс" },
    "tbl.ref.many":     { fr: "références", en: "references", ru: "референсов" },
    "tbl.prev":         { fr: "Préc.", en: "Prev", ru: "Назад" },
    "tbl.next":         { fr: "Suiv.", en: "Next", ru: "Вперёд" }
  };

  /* ---- Engine ---------------------------------------------------- */
  function tr(key, lang) {
    var e = T[key];
    if (!e) return null;
    return e[lang] != null ? e[lang] : e[DEFAULT];
  }

  function apply(lang) {
    if (LANGS.indexOf(lang) === -1) lang = DEFAULT;
    document.documentElement.setAttribute("lang", lang);

    document.querySelectorAll("[data-i18n]").forEach(function (n) {
      var v = tr(n.getAttribute("data-i18n"), lang);
      if (v != null) n.textContent = v;
    });
    document.querySelectorAll("[data-i18n-html]").forEach(function (n) {
      var v = tr(n.getAttribute("data-i18n-html"), lang);
      if (v != null) n.innerHTML = v;
    });
    document.querySelectorAll("[data-i18n-ph]").forEach(function (n) {
      var v = tr(n.getAttribute("data-i18n-ph"), lang);
      if (v != null) n.setAttribute("placeholder", v);
    });

    document.querySelectorAll("[data-lang-btn]").forEach(function (b) {
      b.setAttribute("aria-current", String(b.getAttribute("data-lang-btn") === lang));
    });

    try { localStorage.setItem("bigata_lang", lang); } catch (e) {}
    window.__bigataLang = lang;
    document.dispatchEvent(new CustomEvent("i18n:changed", { detail: { lang: lang } }));
  }

  function buildSwitcher(container, extraClass) {
    container.innerHTML = "";
    container.classList.add("lang-switch");
    if (extraClass) container.classList.add(extraClass);
    LANGS.forEach(function (l) {
      var a = document.createElement("button");
      a.type = "button";
      a.setAttribute("data-lang-btn", l);
      a.textContent = l.toUpperCase();
      a.addEventListener("click", function () { apply(l); });
      container.appendChild(a);
    });
  }

  function init() {
    var saved;
    try { saved = localStorage.getItem("bigata_lang"); } catch (e) {}
    var lang = LANGS.indexOf(saved) !== -1 ? saved : DEFAULT;

    // header switcher (upgrade the existing .lang-switch)
    var headerSwitch = document.querySelector(".header-cta .lang-switch");
    if (headerSwitch) buildSwitcher(headerSwitch);

    // mobile switcher inside the nav panel
    var nav = document.getElementById("primary-nav");
    if (nav && !nav.querySelector(".nav-lang")) {
      var m = document.createElement("div");
      m.className = "nav-lang";
      buildSwitcher(m, "nav-lang");
      nav.appendChild(m);
    }

    apply(lang);
  }

  // public API for other scripts (e.g. main.js data tables)
  window.BigataI18n = {
    tr: tr,
    apply: apply,
    lang: function () { return window.__bigataLang || DEFAULT; }
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }

  // re-apply translation to dynamically rendered table rows
  document.addEventListener("i18n:tableRendered", function () {
    apply(window.__bigataLang || DEFAULT);
  });
})();
