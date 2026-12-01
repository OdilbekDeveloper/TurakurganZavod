"""
Idempotent demo data seeder for Turakurgan Mechanical & Foundry Plant.
Seeds all 57 real industrial products (with EN/RU/UZ translations, GOST codes,
materials, and categories), factory gallery photos, hero banners, sanitized
demo contacts, realistic metrics, and developer profiles.
"""

from django.core.management.base import BaseCommand

from Main.models import (
    About_model,
    Category,
    Client,
    Info,
    Picture,
    Product,
    Programmer,
    Slider,
    Statistics,
    TeamMember,
)

CATEGORIES = [
    {
        'slug': 'wagon-parts',
        'order': 1,
        'icon': 'train',
        'title': 'Запчасти грузовых вагонов',
        'title_en': 'Railway Wagon Spare Parts',
        'title_uz': "Yuk vagonlari ehtiyot qismlari",
        'text': 'Тормозные колодки, фрикционные клинья, тяговые хомуты, поглощающие аппараты и узлы полувагонов по ГОСТ.',
        'text_en': 'Cast brake shoes, friction wedges, draft yokes, draft gears, and gondola car assemblies manufactured to GOST standards.',
        'text_uz': "GOST standartidagi tormoz kolodkalari, friksion klinlar, tortish xomutlari va yarim vagon qismlari.",
    },
    {
        'slug': 'fasteners-tools',
        'order': 2,
        'icon': 'wrench',
        'title': 'Путевой крепёж и инструмент',
        'title_en': 'Track Fasteners & Rail Tools',
        'title_uz': "Yo'l mahkamlagichlari va asboblar",
        'text': 'Закладные болты, гайки М-22, путевые костыли, шайбы, ломы, кувалды и слесарно-путевой инструмент.',
        'text_en': 'Railroad track bolts, M22 nuts, track spikes, square washers, crowbars, pry bars, and heavy-duty maintenance tools.',
        'text_uz': "Temir yo'l boltlari, M22 gaykalari, yo'l mixlari, shaybalar, lomlar, kuvaldalar va ta'mirlash asboblari.",
    },
    {
        'slug': 'valves-castings',
        'order': 3,
        'icon': 'layers',
        'title': 'Арматура, фланцы и люки',
        'title_en': 'Valves, Flanges & Municipal Castings',
        'title_uz': "Armatura, flaneslar va kommunal quymalar",
        'text': 'Стальные и чугунные задвижки, трубопроводные фланцы, канализационные и телекоммуникационные люки, решётки.',
        'text_en': 'Steel and cast-iron gate valves, pipeline flanges, sewer and telecom manholes, and heavy drainage grates.',
        'text_uz': "Po'lat va cho'yan zadvijkalar, quvur flaneslari, kanalizatsiya hamda aloqa lyuklari, ariq panjaralari.",
    },
    {
        'slug': 'excavator-buckets',
        'order': 4,
        'icon': 'shield',
        'title': 'Ковши и навесное оборудование',
        'title_en': 'Excavator Buckets & Attachments',
        'title_uz': "Ekskavator kovshlari va osma jihozlar",
        'text': 'Стандартные, усиленные, скальные, траншейные, планировочные и решётчатые ковши, зубья ЭКГ-5 и квик-каплеры.',
        'text_en': 'Standard, heavy-duty, rock, trench, grading, and skeleton excavator buckets, EKG-5 teeth, blades, and quick couplers.',
        'text_uz': "Standart, kuchaytirilgan, qoyatosh, transheya va rejalashtirish kovshlari, EKG-5 tishlari hamda kvik-kaplerlar.",
    },
]

# All 57 authentic factory catalog items:
# (id, cat_slug, img, name_ru, name_en, name_uz, gost_code, material, desc_ru, desc_en, desc_uz, featured)
PRODUCTS = [
    (50, 'wagon-parts', 'product/01_4pPmAcD.jpg',
     'Колодка тормозная вагонная', 'Railway Wagon Brake Shoe', 'Vagon tormoz kolodkasi',
     'ГОСТ 1205-73', 'SCh 18-36 Cast Iron (GOST 1412-85)',
     'ГОСТ 1205-73. Материал изготовления: СЧ 18-36 ГОСТ 1412-85. Применение: применяется для торможения грузового вагона.',
     'Cast iron railway brake shoe manufactured to GOST 1205-73 from SCh 18-36 grey iron for freight wagon braking systems.',
     "GOST 1205-73 bo'yicha SCh 18-36 kulrang cho'yandan quyilgan yuk vagonlari tormoz kolodkasi.", True),

    (51, 'wagon-parts', 'product/02_1Ac9kWr.jpg',
     'Клин тягового хомута', 'Draft Yoke Key / Wedge', 'Tortish xomuti klini',
     '106.00.002-2', 'Alloy Steel St. 38KhS',
     '№ чертежа: 106.00.002-2. Материал изготовления: Ст. 38 ХС. Применение: соединение с хвостовиком автосцепки.',
     'Forged alloy steel wedge (Drawing 106.00.002-2) used to couple the draft yoke with the automatic coupler shank.',
     "106.00.002-2 chizma bo'yicha St. 38XS po'latidan tayyorlangan avtossepka ulash klini.", True),

    (52, 'wagon-parts', 'product/03_RnrLX4h.jpg',
     'Планка фрикционная', 'Friction Wear Plate', 'Friksion planka',
     '11607-N', 'Carbon Steel St. 45 (GOST 1050-88)',
     '№ чертежа: 11607 Н. Материал изготовления: Ст. 45 ГОСТ 1050-88. Применение: деталь узла фрикционного гасителя колебаний.',
     'Hardened steel friction plate (Drawing 11607-N) for railway bogie friction vibration damper assemblies.',
     "11607-N chizma bo'yicha St. 45 po'latidan tayyorlangan tebranish so'ndirgich friksion plankasi.", False),

    (53, 'wagon-parts', 'product/04_XagbjPE.jpg',
     'Крышка крепительная', 'Axle Box Retaining Cover', 'Buksa mahkamlash qopqog‘i',
     '100.100.002.03', 'Cast Steel St. 45 (GOST 977-88)',
     '№ чертежа: 100.100.002.03. Материал изготовления: Ст. 45 ГОСТ 977-88. Применение: крепление буксы колёсных пар.',
     'Cast steel retaining cover (Drawing 100.100.002.03) engineered to secure railway wheelset axle boxes.',
     "100.100.002.03 chizma bo'yicha g'ildirak juftlari buksasini mahkamlovchi po'lat qopqoq.", False),

    (54, 'fasteners-tools', 'product/05_wuW5KO6.jpg',
     'Гайка М-22 путевая', 'Track Nut M22', 'Yo‘l gaykasi M-22',
     'ГОСТ 16018-79', 'Carbon Steel St. 20 (GOST 1050-88)',
     'ГОСТ 16018-79. Материал изготовления: Ст. 20 ГОСТ 1050-88. Применение: деталь крепления верхнего строения пути.',
     'Heavy hex track nut M22 compliant with GOST 16018-79 for permanent way rail fastening systems.',
     "GOST 16018-79 bo'yicha St. 20 po'latidan tayyorlangan temir yo'l ustki qismi M-22 gaykasi.", False),

    (55, 'fasteners-tools', 'product/06_WEmeOlT.jpg',
     'Болт закладной', 'Embedded Rail Track Bolt', 'Zakladnoy temir yo‘l bolti',
     'ГОСТ 16017-79', 'Carbon Steel St. 20 (GOST 1050-88)',
     'ГОСТ 16017-79. Материал изготовления: Ст. 20 ГОСТ 1050-88. Применение: деталь крепления верхнего строения пути.',
     'T-head embedded track bolt (GOST 16017-79) for fastening railway baseplates to reinforced concrete sleepers.',
     "GOST 16017-79 standartidagi temir yo'l tagliklarini mahkamlash uchun zakladnoy bolt.", True),

    (56, 'fasteners-tools', 'product/07_5tcSN4Q.jpg',
     'Костыль путевой', 'Railroad Track Spike', 'Temir yo‘l kostili (mixi)',
     'ГОСТ 5812-82', 'Carbon Steel St. 4 (GOST 380-94)',
     'ГОСТ 5812-82. Материал изготовления: Ст. 4 ГОСТ 380-94. Применение: крепление железнодорожных рельсов к деревянным шпалам.',
     'Forged railway dog spike (GOST 5812-82) designed for anchoring steel rails to wooden sleepers.',
     "GOST 5812-82 bo'yicha relslarni yog'och shpallarga mahkamlash uchun zarb qilingan yo'l kostili.", False),

    (57, 'fasteners-tools', 'product/08_Utk91WB.jpg',
     'Шайба плоская квадратная', 'Flat Square Track Washer', 'Yassi kvadrat shayba',
     'CB 11 001', 'Sheet Steel (GOST 16523-89)',
     '№ чертежа: CB 11 001. Материал изготовления: Сталь ГОСТ 16523-89. Применение: деталь верхнего строения пути.',
     'Stamped flat square washer (Drawing CB 11 001) distributing clamping loads across rail fasteners.',
     "CB 11 001 chizma bo'yicha temir yo'l mahkamlagichlari uchun yassi kvadrat shayba.", False),

    (58, 'fasteners-tools', 'product/01_9zKzJpN.jpg',
     'Гвоздодёр промышленный', 'Industrial Nail Puller / Pry Bar', 'Sanoat mix sug‘urgich',
     '00.00.05', 'Round Bar 20 / St. 20 (GOST 1050-88)',
     '№ чертежа: 00.00.05. Материал изготовления: Круг 20 ГОСТ 2590-88, Ст. 20 ГОСТ 1050-88.',
     'Heavy-duty forged steel nail puller (Drawing 00.00.05) crafted from 20mm round bar stock.',
     "00.00.05 chizma bo'yicha 20 mm po'lat chiviqdan zarb qilingan mustahkam mix sug'urgich.", False),

    (59, 'fasteners-tools', 'product/02_DDjTIRE.jpg',
     'Монтировка усиленная', 'Heavy-Duty Tire & Track Lever', 'Kuchaytirilgan montirovka',
     '00.00.08', 'Round Bar 25 / St. 20 (GOST 1050-88)',
     '№ чертежа: 00.00.08. Материал изготовления: Круг 25 ГОСТ 2590-88, Ст. 20 ГОСТ 1050-88.',
     'Forged 25mm steel pry lever (Drawing 00.00.08) for industrial workshop and track maintenance.',
     "00.00.08 chizma bo'yicha 25 mm St. 20 po'latidan tayyorlangan sanoat montirovkasi.", False),

    (60, 'fasteners-tools', 'product/03_t8HaCRK.jpg',
     'Штырь с кольцом', 'Anchor Pin with Ring', 'Halqali po‘lat shtir',
     '00.00.09 СБ', 'Structural Carbon Steel',
     '№ чертежа: 00.00.09 СБ. Сварно-кованое изделие промышленного назначения.',
     'Heavy steel anchor pin with welded ring assembly (Drawing 00.00.09 SB) for rigging and utility work.',
     "00.00.09 SB chizma bo'yicha sanoat va yuk ishlari uchun halqali po'lat shtir.", False),

    (61, 'fasteners-tools', 'product/04_f46dHFh.jpg',
     'Щипцы для угля', 'Industrial Coal & Forge Tongs', 'Ko‘mir va temirchilik qisqichi',
     '00.00.01', 'Sheet Steel 2mm / St. 3 (GOST 14637-79)',
     '№ чертежа: 00.00.01. Материал изготовления: Лист 2 ГОСТ 19903-90, Ст. 3 ГОСТ 14637-79.',
     'Forged workshop tongs (Drawing 00.00.01) fabricated from 2mm St. 3 structural steel sheet.',
     "00.00.01 chizma bo'yicha 2 mm St. 3 po'lat listidan tayyorlangan qisqich.", False),

    (62, 'fasteners-tools', 'product/05_kZiJRxP.jpg',
     'Лом строительный', 'Heavy Steel Crowbar', 'Og‘ir po‘lat lom',
     '00.00.07', 'Round Bar 25 / St. 20 (GOST 1050-88)',
     '№ чертежа: 00.00.07. Материал изготовления: Круг 25 ГОСТ 2590-86, Ст. 20 ГОСТ 1050-88.',
     'Solid 25mm forged steel crowbar (Drawing 00.00.07) built for rail, quarry, and demolition operations.',
     "00.00.07 chizma bo'yicha 25 mm yaxlit po'latdan zarb qilingan qurilish va yo'l lomi.", False),

    (63, 'fasteners-tools', 'product/06_9Zlyu0D.jpg',
     'Лом лапчатый', 'Spike-Puller Claw Crowbar', 'Panjali yo‘l lomi',
     '00.00.11', 'Carbon Steel St. 20 (GOST 1050-88)',
     '№ чертежа: 00.00.11. Материал изготовления: Ст. 20 ГОСТ 1050-88. Для извлечения путевых костылей.',
     'Claw-end railroad crowbar (Drawing 00.00.11) engineered for extracting embedded track spikes.',
     "00.00.11 chizma bo'yicha temir yo'l kostillarini sug'urish uchun panjali lom.", False),

    (64, 'fasteners-tools', 'product/07_ydwW0gA.jpg',
     'Кувалда промышленная', 'Forged Industrial Sledgehammer', 'Sanoat kuvaldasi',
     '00.00.03', 'Carbon Steel St. 20 (GOST 1050-88)',
     '№ чертежа: 00.00.03. Материал изготовления: Ст. 20 ГОСТ 1050-88.',
     'Heavy-duty forged sledgehammer head (Drawing 00.00.03) manufactured from heat-treated St. 20 steel.',
     "00.00.03 chizma bo'yicha St. 20 po'latidan zarb qilingan og'ir sanoat kuvaldasi.", False),

    (65, 'fasteners-tools', 'product/08_nrA3gIw.jpg',
     'Ограждение защитное', 'Industrial Safety Barrier', 'Sanoat himoya to‘sig‘i',
     '00.00.06 СБ', 'Welded Structural Steel',
     '№ чертежа: 00.00.06 СБ. Сварное металлическое ограждение промышленного назначения.',
     'Welded steel safety barrier assembly (Drawing 00.00.06 SB) for railway yards and industrial sites.',
     "00.00.06 SB chizma bo'yicha payvandlangan po'lat sanoat himoya to'sig'i.", False),

    (66, 'valves-castings', 'product/01_Kjzd1Sl.jpg',
     'Задвижки стальные 30с65нж', 'Steel Gate Valve 30s65nzh', 'Po‘lat zadvijka 30s65nj',
     '30с65нж · DN 100–300', 'Carbon Steel St. 3ps (GOST 380-94)',
     'Задвижки стальные штампосварные двухдисковые с выдвижным шпинделем. Ду 100–300, Ру 1,6–2,5 МПа. Рабочая среда: нефть, вода, пар, газ (+20°C до +300°C).',
     'Stamped-welded double-disc rising-stem steel gate valves (DN 100–300, PN 1.6–2.5 MPa) for oil, water, steam, and gas pipelines up to +300°C.',
     "DN 100–300, PN 1,6–2,5 MPa bosimli neft, suv, bug' va gaz quvurlari uchun (+300°C gacha) po'lat zadvijkalar.", True),

    (67, 'valves-castings', 'product/02_EUBC5R6.jpg',
     'Задвижки чугунные 31ч6бр', 'Cast Iron Gate Valve 31ch6br', 'Cho‘yan zadvijka 31ch6br',
     '31ч6бр · DN 50–400', 'Grey Cast Iron SCh 18 (GOST 1412-81)',
     'Задвижки чугунные клиновые с выдвижным шпинделем фланцевые. Ду 50–400, Ру 1,0 МПа. Температура рабочей среды от +20°C до +225°C.',
     'Flanged wedge-type rising-stem cast iron gate valves (DN 50–400, PN 1.0 MPa) rated up to +225°C for industrial pipelines.',
     "DN 50–400, PN 1,0 MPa bosimli sanoat quvurlari uchun (+225°C gacha) flanesli cho'yan zadvijkalar.", False),

    (68, 'valves-castings', 'product/03_K7EKlf5.jpg',
     'Фланцы трубопроводные', 'Industrial Pipeline Flanges', 'Quvur flaneslari',
     'DN 25–2000 · PN 1.6–2.5 MPa', 'Forged / Cast Carbon Steel',
     'Фланцы предназначены для соединения трубопроводов. Ду 25–2000, давление Ру 1,6–2,5 МПа. Температура среды до +300°C.',
     'Precision-machined steel pipeline flanges (DN 25–2000, PN 1.6–2.5 MPa) rated for oil, steam, water, and gas lines up to +300°C.',
     "DN 25–2000, PN 1,6–2,5 MPa bosimli neft, suv va bug' quvurlarini ulash uchun po'lat flaneslar.", False),

    (69, 'valves-castings', 'product/04_4vERNwQ.jpg',
     'Люк ГТС, тип Л / Т', 'Telecom Cable Manhole Cover (GTS)', 'Aloqa qudug‘i lyuki (GTS)',
     'ГОСТ 8591-76', 'Grey Cast Iron',
     'ГОСТ 8591-76. Применение: для кабельных колодцев телефонной и телекоммуникационной канализации.',
     'Cast iron utility manhole cover (GOST 8591-76, Light & Heavy grades) for underground telecom cable chambers.',
     "GOST 8591-76 bo'yicha yer osti aloqa va kabel quduqlari uchun cho'yan lyuk.", False),

    (70, 'valves-castings', 'product/05_Zt3WVK6.jpg',
     'Люк канализационный', 'Heavy Cast Iron Sewer Manhole', 'Kanalizatsiya cho‘yan lyuki',
     'ГОСТ 3634-89', 'Grey Cast Iron',
     'ГОСТ 3634-89. Применение: устанавливается на канализационные и водопроводные колодцы.',
     'Heavy-duty cast iron municipal sewer manhole cover and frame manufactured to GOST 3634-89.',
     "GOST 3634-89 standartidagi shahar kanalizatsiya va suv quduqlari uchun cho'yan lyuk.", False),

    (71, 'valves-castings', 'product/06_g2bvki3.jpg',
     'Арычная решётка', 'Cast Iron Drainage Grate', 'Ariq va drenaj panjarasi',
     '630×390 mm · 42 kg', 'Heavy Cast Iron',
     'Параметры: 630×390 мм. Вес: 42 кг. Применение: устанавливается на арычные лотки и ливневую канализацию.',
     'Heavy-duty 42 kg cast iron stormwater drainage grate (630×390 mm) for municipal channels and roadsides.',
     "630×390 mm o'lchamli, 42 kg og'irlikdagi ariq va yomg'ir suvi drenaj cho'yan panjarasi.", False),

    (72, 'wagon-parts', 'product/01_EDiymMr.jpg',
     'Аппарат поглощающий 73ZW-ТЗ', 'Draft Gear Shock Absorber 73ZW-TZ', 'Yutuvchi apparat 73ZW-TZ',
     '110100-5-0092', 'High-Strength Alloy Steel',
     'Аппарат поглощающий 73ZW (110100-5-0092) — ТЗ. Энергопоглощающий узел автосцепного устройства грузовых вагонов.',
     'High-capacity 73ZW-TZ freight wagon draft gear (Drawing 110100-5-0092) absorbing longitudinal coupling impacts.',
     "110100-5-0092 chizma bo'yicha yuk vagonlari avtossepkasi uchun 73ZW-TZ zarba yutuvchi apparat.", True),

    (73, 'wagon-parts', 'product/02_Vb9nX5m.jpg',
     'Упор с надпятником (с м/о)', 'Center Plate Stop Casting (Machined)', 'Taglikli orqa tirgak (ishlov berilgan)',
     '1167.00.002', 'Cast Structural Steel',
     'Упор с надпятником (с механической обработкой) 1167.00.002. Ответственная литая деталь рамы грузового вагона.',
     'CNC-machined rear draft stop with center plate (Drawing 1167.00.002) for freight wagon underframes.',
     "1167.00.002 chizma bo'yicha yuk vagoni ramasi uchun mexanik ishlov berilgan tirgak.", False),

    (74, 'wagon-parts', 'product/03_deVMlsf.jpg',
     'Серьга СРС 7-16', 'Suspension Shackle SRS 7-16', 'Osma sirg‘a SRS 7-16',
     'СРС 7-16', 'Forged Structural Steel',
     'Серьга СРС 7-16. Силовой соединительный элемент для подвесных и линейных узлов.',
     'Forged steel suspension link SRS 7-16 for high-tension railway and overhead line hardware.',
     "Yuqori yuklamali osma va liniya armaturalari uchun SRS 7-16 zarb qilingan sirg'a.", False),

    (75, 'excavator-buckets', 'product/04_xoNK8QA.jpg',
     'Зуб ковша ЭКГ-5', 'EKG-5 Mining Shovel Bucket Tooth', 'EKG-5 ekskavator kovsh tishi',
     'ЭКГ-5', 'High-Manganese Wear Steel (110G13L)',
     'Зуб ЭКГ-5. Износостойкое стальное литьё для карьерных экскаваторов ЭКГ-5.',
     'Abrasion-resistant cast manganese steel bucket tooth engineered for EKG-5 quarry mining shovels.',
     "EKG-5 karyer ekskavatorlari uchun yeyilishga chidamli po'latdan quyilgan kovsh tishi.", False),

    (76, 'wagon-parts', 'product/05_FnQQHfe.jpg',
     'Рольганг промышленный', 'Heavy Industrial Roller Conveyor', 'Sanoat rolgangi',
     'Series TZ', 'Machined Steel Rollers',
     'Рольганг промышленного назначения для транспортировки тяжёлых грузов и металлопроката.',
     'Heavy-duty steel roller table assembly for moving castings, billets, and railway components.',
     "Og'ir metall buyumlar va detallarni tashish uchun mo'ljallangan sanoat rolgangi.", False),

    (77, 'wagon-parts', 'product/06_ZdZZ0TN.jpg',
     'Ролик КСО-400', 'Heavy Conveyor Roller KSO-400', 'KSO-400 sanoat roligi',
     '4.21.110', 'Cast & Machined Steel',
     'Ролик КСО-400 (чертёж 4.21.110). Износостойкий опорный ролик промышленного оборудования.',
     'Machined steel support roller KSO-400 (Drawing 4.21.110) for heavy transport and foundry lines.',
     "4.21.110 chizma bo'yicha sanoat liniyalari uchun KSO-400 tayanch roligi.", False),

    (78, 'wagon-parts', 'product/07_m9fquIc.jpg',
     'Пятник грузового вагона', 'Freight Wagon Center Bowl / Plate', 'Yuk vagoni pyatnigi',
     '132.01.02.032-0', 'Cast Alloy Steel',
     'Пятник 132.01.02.032-0. Несущая опора кузова вагона на тележку.',
     'Cast steel freight car center plate (Drawing 132.01.02.032-0) transferring body loads to the bogie bolster.',
     "132.01.02.032-0 chizma bo'yicha vagon kuzovini telejkaga tayanchlovchi po'lat pyatnik.", False),

    (79, 'excavator-buckets', 'product/08_YwwpC8g.jpg',
     'Зубья ковшей (ассортимент)', 'Assorted Excavator Bucket Teeth', 'Ekskavator kovsh tishlari',
     'Multi-Series', 'Wear-Resistant Cast Steel',
     'Зубья различных типоразмеров для строительных и карьерных экскаваторов.',
     'Complete line of cast wear-resistant bucket teeth in multiple profiles for earthmoving and mining machinery.',
     "Qurilish va karyer ekskavatorlari uchun turli o'lchamdagi yeyilishga chidamli kovsh tishlari.", False),

    (80, 'wagon-parts', 'product/09_qeRYS0W.jpg',
     'Закидка люка полувагона', 'Gondola Hatch Locking Latch', 'Yarim vagon lyuk qulfi (zakidka)',
     '1000.45.008-0 · 3.3 kg', 'Cast Carbon Steel',
     'Закидка люка полувагона. Номер чертежа: 1000.45.008-0. Вес: 3,3 кг. Деталь запирающего механизма крышек люков.',
     'Cast steel gondola car hatch latch (Drawing 1000.45.008-0, 3.3 kg) for bottom discharge hatch locking.',
     "1000.45.008-0 chizma bo'yicha 3,3 kg og'irlikdagi yarim vagon lyuk qulflash detali.", False),

    (81, 'wagon-parts', 'product/10_sK888Y7.jpg',
     'Зажим натяжной болтовой НБ-2-6', 'Bolted Tension Clamp NB-2-6', 'Boltli tortish qisqichi NB-2-6',
     'НБ-2-6', 'Malleable Cast Iron / Steel',
     'Зажим натяжной болтовой НБ-2-6 для надёжного крепления несущих тросов и проводов.',
     'Bolted tension clamp NB-2-6 engineered for anchoring overhead catenary and power transmission lines.',
     "Kontakt va elektr liniya simlarini ishonchli mahkamlash uchun NB-2-6 boltli qisqich.", False),

    (82, 'wagon-parts', 'product/11_Ky6xZ5g.jpg',
     'Ушко У1-7-16 МЗВА', 'Clevis Eye Fitting U1-7-16', 'Osma halqa U1-7-16 MZVA',
     'У1-7-16 · 00000133', 'Forged Structural Steel',
     'Ушко У1-7-16 МЗВА 00000133. Соединительная сцепная арматура повышенной прочности.',
     'High-strength forged clevis eye fitting U1-7-16 (Ref. 00000133) for railway and power line suspension.',
     "U1-7-16 MZVA (00000133) yuqori mustahkamlikdagi biriktiruvchi osma halqa.", False),

    (83, 'wagon-parts', 'product/12_dj1l8I6.jpg',
     'Сектор запора левый', 'Left Hatch Lock Sector', 'Chap qulflash sektori',
     '100.45.008-0', 'Cast Steel',
     'Сектор запора левый (чертёж 100.45.008-0). Элемент запорного узла крышки люка полувагона.',
     'Left-hand cast steel locking sector (Drawing 100.45.008-0) for gondola car discharge hatch assemblies.',
     "100.45.008-0 chizma bo'yicha yarim vagon lyuk qopqog'ining chap qulflash sektori.", False),

    (84, 'wagon-parts', 'product/13_c5BVPN4.jpg',
     'Упор передний (с м/о)', 'Front Draft Stop (Machined)', 'Old tirgak (mexanik ishlovli)',
     '1167.00.002', 'Cast Structural Steel',
     'Упор передний (с механической обработкой) 1167.00.002. Узел автосцепного устройства грузовых вагонов.',
     'Precision-machined front draft gear stop casting (Drawing 1167.00.002) for freight rolling stock.',
     "1167.00.002 chizma bo'yicha yuk vagonlari avtossepkasi uchun mexanik ishlov berilgan old tirgak.", False),

    (85, 'wagon-parts', 'product/14_2Fo9qO1.jpg',
     'Скоба СК-7', 'Forged Shackle SK-7', 'Biriktiruvchi skoba SK-7',
     'СК-7', 'Forged Carbon Steel',
     'Скоба СК-7. Силовая сцепная арматура для железнодорожных и энергетических конструкций.',
     'Heavy-duty forged steel shackle SK-7 for structural coupling and overhead line assemblies.',
     "Temir yo'l va energetika konstruksiyalari uchun zarb qilingan SK-7 skobasi.", False),

    (86, 'wagon-parts', 'product/15.jpg',
     'Привод стояночного тормоза со штурвалом', 'Freight Wagon Handbrake Drive with Wheel', 'Yuk vagoni qo‘l tormozi yuritmasi',
     '904.41.050 СБ', 'Cast Iron & Machined Steel',
     'Привод стояночного тормоза со штурвалом 904.41.050 СБ грузового вагона.',
     'Complete freight wagon mechanical handbrake drive assembly with handwheel (Drawing 904.41.050 SB).',
     "904.41.050 SB chizma bo'yicha yuk vagonining shturvalli to'xtash tormozi yuritmasi.", False),

    (87, 'wagon-parts', 'product/01_DxcDdEh.jpg',
     'Клин фрикционный M1698.00.002', 'Cast Iron Friction Wedge M1698', 'Friksion klin M1698.00.002',
     'M1698.00.002 · 15.8 kg', 'Wear-Resistant Cast Iron',
     'Чугунная литая деталь «Клин фрикционный» (M1698.00.002). Масса: 15,8 кг. Для тележек грузовых вагонов.',
     'Cast iron bogie friction wedge (Drawing M1698.00.002, mass 15.8 kg) for freight wagon suspension damping.',
     "M1698.00.002 chizma bo'yicha 15,8 kg og'irlikdagi vagon telejkasi cho'yan friksion klini.", False),

    (88, 'wagon-parts', 'product/02_USJcj9L.jpg',
     'Хомут тяговый / клапан сливного прибора', 'Draft Yoke & Tank Drain Valve', 'Tortish xomuti / sisterna klapani',
     '1167.00.001 / 505.1001.14A', 'Cast Alloy Steel · 14 kg',
     'Хомут тяговый 1167.00.001 / Клапан сливного прибора цистерн (чертёжный номер 505.1001.14A, вес 14 кг).',
     'Heavy cast steel railway component (Drawings 1167.00.001 / 505.1001.14A, 14 kg) for freight cars and tank drain assemblies.',
     "1167.00.001 / 505.1001.14A chizmalari bo'yicha 14 kg og'irlikdagi vagon va sisterna quyma detali.", False),

    (89, 'wagon-parts', 'product/03_098UzCG.jpg',
     'Петля крышки люка полувагона', 'Gondola Hatch Cover Hinge', 'Yarim vagon lyuk qopqog‘i ilgagi',
     '42536 Н · 2.15 kg', 'Cast Carbon Steel',
     'Петля крышки люка полувагона. Номер чертежа: 42536 Н. Вес: 2,15 кг.',
     'Cast steel hatch cover hinge (Drawing 42536 N, weight 2.15 kg) for open-top freight gondola wagons.',
     "42536 N chizma bo'yicha 2,15 kg og'irlikdagi yarim vagon lyuk qopqog'i ilgagi.", False),

    (90, 'wagon-parts', 'product/04_2XGnHay.jpg',
     'Зажим с ушком КС-040-11', 'Galvanized Eye Clamp KS-040-11', 'Ruxlangan halqali qisqich KS-040-11',
     'КС-040-11 · ГОСТ 977-78', 'Cast Steel St. 20GL (Hot-Dip Galvanized)',
     'Допускаемая нагрузка до 3,5 кН, разрушающая 10,5 кН. Масса: 0,88 кг. Сталь Ст20ГЛ ГОСТ 977-78, горячее цинкование.',
     'Hot-dip galvanized St. 20GL cast steel clamp (0.88 kg, working load 3.5 kN, breaking load 10.5 kN, GOST 977-78).',
     "GOST 977-78 bo'yicha issiq ruxlangan St. 20GL po'lat qisqich (0,88 kg, ish yuklamasi 3,5 kN, uzilish 10,5 kN).", False),

    (91, 'valves-castings', 'product/05_ZyqVwES.jpg',
     'Габаритная решётка', 'Heavy Municipal Protective Grate', 'Gabarit cho‘yan panjarasi',
     '820×920 mm · 73 kg', 'Heavy Cast Iron',
     'Параметры: 820×920 мм. Вес: 73 кг. Применение: устанавливается в качестве ограждения газонов, тротуаров и городской инфраструктуры.',
     '73 kg architectural cast iron municipal grate (820×920 mm) for urban streetscapes, walkways, and tree guards.',
     "820×920 mm o'lchamli, 73 kg og'irlikdagi shahar infratuzilmasi va trotuarlar uchun cho'yan panjara.", False),

    (92, 'excavator-buckets', 'product/06_KSNXzkg.jpg',
     'Нож отвала средний', 'Center Bulldozer / Grader Cutting Blade', 'Buldozer o‘rta pichog‘i',
     'Heavy Wear Plate', 'Hardened Alloy Wear Steel',
     'Нож отвала средний. Износостойкая стальная режущая кромка для бульдозеров и автогрейдеров.',
     'Hardened center cutting edge blade manufactured for heavy earthmoving bulldozers and motor graders.',
     "Buldozer va avtogreyderlar uchun yeyilishga chidamli po'latdan tayyorlangan o'rta pichoq.", False),

    (93, 'wagon-parts', 'product/07_rIN7uQv.jpg',
     'Крышка-клапан сливного прибора (комплект)', 'Tank Car Drain Valve & Cover Kit', 'Sisterna to‘kish klapani to‘plami',
     'Tank Car Series', 'Cast Steel & Sealed Assembly',
     'Крышка-клапан сливного прибора для вагона-цистерны в сборе (комплект).',
     'Complete cast steel drain valve and sealing cover kit engineered for railway tank wagons.',
     "Temir yo'l sisterna vagonlari uchun to'kish qurilmasi qopqoq-klapan to'plami.", False),

    (94, 'wagon-parts', 'product/08_4Hbx8VL.jpg',
     'Стойка для цистерны (комплект)', 'Tank Car Support Post Assembly', 'Sisterna tayanch ustuni to‘plami',
     'Tank Car Series', 'Structural Welded Steel',
     'Стойка для вагона-цистерны (комплект). Усиленный несущий элемент крепления.',
     'Reinforced steel support post assembly kit for railway tank car structural mounting.',
     "Temir yo'l sisterna vagonlari uchun kuchaytirilgan po'lat tayanch ustuni to'plami.", False),

    (95, 'excavator-buckets', 'product/01_6Fm5gIs.jpg',
     'Ковш стандартный', 'Standard Excavator Bucket', 'Standart ekskavator kovshi',
     'GP Series', 'High-Strength Structural & Wear Steel',
     'Ковш стандартный общеземельного назначения для погрузки и разработки грунтов средней плотности.',
     'General-purpose welded steel excavator bucket designed for soil, clay, sand, and medium-density excavation.',
     "O'rtacha zichlikdagi tuproq, qum va loy qazish ishlari uchun standart ekskavator kovshi.", False),

    (96, 'excavator-buckets', 'product/02_4Pmap2t.jpg',
     'Ковш усиленный', 'Heavy-Duty Reinforced Bucket', 'Kuchaytirilgan ekskavator kovshi',
     'HD Series', 'Hardox-Class Abrasion-Resistant Steel',
     'Ковш усиленный с дополнительными футеровочными накладками для тяжёлых абразивных грунтов.',
     'Reinforced heavy-duty excavator bucket with wear strips and thicker side cutters for abrasive ground conditions.',
     "Og'ir va abraziv tuproqlarda ishlash uchun qo'shimcha qoplamali kuchaytirilgan kovsh.", False),

    (97, 'excavator-buckets', 'product/03_t954RoJ.jpg',
     'Ковш скальный', 'Extreme-Duty Rock Excavator Bucket', 'Qoyatosh ekskavator kovshi',
     'Rock-HD Series', 'High-Wear Alloy Steel',
     'Ковш скальный особо прочной конструкции для работы с гранитными и скальными породами в карьерах.',
     'Extreme-duty quarry rock bucket featuring armored bottom plates, corner shrouds, and heavy rock teeth.',
     "Karyer va qoyatosh jinslarini qazish uchun o'ta mustahkam qoyatosh ekskavator kovshi.", True),

    (98, 'excavator-buckets', 'product/04_d6eIYkN.jpg',
     'Ковш-рыхлитель', 'Ripper Excavator Bucket', 'Yumshatuvchi kovsh-rixlitel',
     'Ripper Series', 'Alloy Wear Steel',
     'Ковш-рыхлитель со ступенчатым расположением зубьев для разработки мёрзлых и плотных каменистых грунтов.',
     'Staggered-tooth ripper bucket engineered to break through frozen ground, shale, and compacted rock.',
     "Muzlagan va qattiq toshloq gruntlarni yumshatib qazish uchun zinapoyasimon tishli kovsh-rixlitel.", False),

    (99, 'excavator-buckets', 'product/05_8e9lEJO.jpg',
     'Ковш траншейный', 'Narrow Trenching Bucket', 'Transheya kovshi',
     'Trench Series', 'Structural Wear Steel',
     'Ковш траншейный узкого профиля для прокладки кабельных линий, трубопроводов и инженерных коммуникаций.',
     'Narrow-profile trenching bucket designed for utility conduits, pipelines, and precision drainage trenches.',
     "Kabel liniyalari, quvurlar va muhandislik kommunikatsiyalari uchun tor transheya kovshi.", False),

    (100, 'excavator-buckets', 'product/06_J39BMzZ.jpg',
     'Переходная плита под гидрооборудование', 'Hydraulic Attachment Adapter Plate', 'Gidromolot o‘tish plitasi',
     'Hydraulic Adapter', 'Heavy Structural Steel Plate',
     'Переходная плита под гидравлическое навесное оборудование (гидромолот, вибротрамбовка, грейфер).',
     'Heavy welded mounting adapter plate for hydraulic breakers, vibratory compactors, and excavator attachments.',
     "Gidromolot, vibrotrambovka va boshqa gidravlik osma uskunalar uchun o'tish plitasi.", False),

    (101, 'excavator-buckets', 'product/07_121515.jpg',
     'Ковш планировочный', 'Wide Ditching & Grading Bucket', 'Rejalashtirish kovshi',
     'Grading Series', 'Structural Steel with Bolt-On Edge',
     'Ковш планировочный широкозахватный для выравнивания откосов, очистки каналов и ландшафтных работ.',
     'Wide smooth-edge grading bucket engineered for slope finishing, ditch cleaning, and site leveling.',
     "Nishablarni tekislash, kanallarni tozalash va yer rejalashtirish ishlari uchun keng kovsh.", False),

    (102, 'excavator-buckets', 'product/08_121516.jpg',
     'Ковш планировочный с регулируемым углом наклона', 'Hydraulic Tilt Grading Bucket', 'Qiyaligi sozlanuvchi kovsh',
     'Tilt-45° Series', 'Hydraulic Cylinders + Wear Steel',
     'Ковш планировочный с гидравлической регулировкой угла наклона для высокоточного профилирования откосов.',
     'Hydraulic tilting grading bucket allowing precision slope shaping and ditch profiling from a single machine position.',
     "Nishab burchagini gidravlik sozlab aniq tekislash imkonini beruvchi rejalashtirish kovshi.", False),

    (103, 'excavator-buckets', 'product/09_121518.jpg',
     'Профильный ковш экскаватора ZX200', 'ZX200 Trapezoidal Ditch Bucket', 'ZX200 profil kovshi',
     'ZX200 Series', 'Structural Wear Steel',
     'Профильный трапециевидный ковш для экскаваторов класса ZX200 — идеален для ирригационных каналов и кюветов.',
     'Trapezoidal profile bucket tailored for ZX200-class excavators to cut clean irrigation canals and drainage ditches.',
     "ZX200 sinfidagi ekskavatorlar uchun irrigatsiya kanallari va ariqlarni qazish profil kovshi.", False),

    (104, 'excavator-buckets', 'product/10_121520.jpg',
     'Ковш решётчатый', 'Skeleton / Screening Excavator Bucket', 'Panjara (saralash) kovshi',
     'Skeleton Series', 'Hardened Ribbed Steel Bars',
     'Ковш решётчатый (просеивающий) для отделения камней и строительного мусора от сыпучего грунта.',
     'Heavy-duty skeleton screening bucket for sorting rocks, demolition debris, and aggregate directly on site.',
     "Tosh va qurilish chiqindilarini tuproqdan joyida ajratib olish uchun panjarali saralash kovshi.", False),

    (105, 'excavator-buckets', 'product/11_121507.jpg',
     'Однозубый рыхлитель', 'Single-Tooth Excavator Ripper', 'Bir tishli rixlitel',
     'Ripper-1T', 'Forged Heavy Alloy Steel',
     'Однозубый рыхлитель (клык) для разрушения скальных пород, асфальта и промёрзшего грунта.',
     'Heavy-duty single-shank frost and rock ripper tooth for fracturing hard strata prior to excavation.',
     "Qoyatosh, asfalt va muzlagan qatlamlarni parchalash uchun o'ta mustahkam bir tishli rixlitel.", False),

    (106, 'excavator-buckets', 'product/12_121513.jpg',
     'Быстросъёмное устройство (Квик-каплер)', 'Excavator Quick Coupler', 'Tez almashuvchi qurilma (Kvik-kapler)',
     'QC Series', 'High-Tensile Alloy Steel',
     'Быстросъёмное устройство (квик-каплер) для оперативной смены ковшей и навесного оборудования за минуты.',
     'Mechanical/hydraulic excavator quick coupler enabling rapid, safe attachment changes right on the job site.',
     "Ekskavator kovshlari va osma uskunalarini bir necha daqiqada almashtirish uchun kvik-kapler.", True),
]

GALLERY_PHOTOS = [
    ('gallery/gallery1.jpg',
     'Главные ворота Туракурганского механического завода',
     'Main Entrance of Turakurgan Mechanical Plant',
     "To'raqo'rg'on mexanika zavodining asosiy kirish darvozasi"),
    ('gallery/IMG_20240111_235215_836.jpg',
     'Литейный и формовочный цех завода',
     'Foundry Floor & Sand Molding Bay',
     'Zavodning quyish va qoliplash sexi'),
    ('gallery/IMG_20240111_235215_957.jpg',
     'Производственный участок плавки и разливки металла',
     'Smelting & Casting Production Section',
     'Metall eritish va quyish uchastkasi'),
    ('gallery/IMG_20240111_235216_479.jpg',
     'Механосборочный цех и станочный парк',
     'Machining Workshop & Heavy Equipment Bay',
     'Mexanik ishlov berish sexi va stanoklar parki'),
    ('gallery/IMG_20240111_235216_566.jpg',
     'Участок контроля качества и готовой продукции',
     'Finished Castings & Inspection Area',
     'Tayyor mahsulotlar va sifat nazorati maydoni'),
    ('gallery/IMG_20240111_235254_468.jpg',
     'Склад литых деталей и отгрузки заказов',
     'Castings Storage & Dispatch Yard',
     'Quyma detallar ombori va yuklash maydoni'),
    ('gallery/IMG_20240111_235254_182.jpg',
     'Цех обработки и сборки металлоконструкций',
     'Metal Fabrication & Assembly Line',
     'Metall konstruksiyalarni yig‘ish sexi'),
    ('gallery/IMG_20240111_235254_516.jpg',
     'Производственная территория завода',
     'Industrial Plant Grounds',
     'Zavod ishlab chiqarish hududi'),
]


class Command(BaseCommand):
    help = 'Seed clean, multilingual demo data for Turakurgan Mechanical & Foundry Plant.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--reset',
            action='store_true',
            help='Force refresh seeded catalog and content records.',
        )

    def handle(self, *args, **options):
        reset = options.get('reset', False)

        # Fast-path idempotency check for dyno boot speed
        if not reset and Product.objects.count() >= len(PRODUCTS) and Category.objects.count() >= len(CATEGORIES):
            self.stdout.write(self.style.SUCCESS('Demo data already seeded — skipping.'))
            return

        # 1. Info (demo-safe sanitized plant contact details)
        Info.objects.all().delete()
        Info.objects.create(
            name='ТУРАКУРГАНСКИЙ МЕХАНИЧЕСКИЙ ЗАВОД',
            name_en='Turakurgan Mechanical & Foundry Plant',
            name_uz="To'raqo'rg'on mexanika va quyma zavodi",
            location='Наманганская область, г. Туракурган, Промышленная зона (Демо)',
            location_en='Industrial Zone, Turakurgan, Namangan Region, Uzbekistan (Demo)',
            location_uz="Namangan viloyati, To'raqo'rg'on sh., Sanoat zonasi (Demo)",
            phone_uz='+998 (69) 000-19-73',
            phone_ru='+998 (90) 000-19-73',
            phone_2='',
            email='sales@turakurgan-zavod.demo',
            timetable='Пн – Сб: 08:30 – 18:00',
            timetable_en='Mon – Sat: 08:30 – 18:00 (UZT)',
            timetable_uz='Dush – Shan: 08:30 – 18:00',
        )

        # 2. Hero Sliders
        Slider.objects.all().delete()
        Slider.objects.create(
            img='slider/hero-foundry.jpg',
            title='Туракурганский механический литейный завод',
            title_en='Precision Steel & Iron Foundry Since 1973',
            title_uz="1973-yildan beri po'lat va cho'yan quyish zavodi",
            text='Серийное производство чугунного и стального литья, запчастей для грузовых вагонов и промышленного оборудования по стандартам ГОСТ.',
            text_en='GOST-certified steel & grey iron castings, freight railway rolling stock components, and heavy excavator attachments engineered in Uzbekistan.',
            text_uz="GOST standartlari asosida yuk vagonlari ehtiyot qismlari, sanoat quymalari hamda ekskavator kovshlarini seriyali ishlab chiqarish.",
        )
        Slider.objects.create(
            img='slider/hero-railway.jpg',
            title='Запчасти для грузовых вагонов и спецтехники',
            title_en='Certified Railway Wagon Spares & Heavy Attachments',
            title_uz="Yuk vagonlari ehtiyot qismlari va maxsus jihozlar",
            text='57+ наименований в каталоге: тормозные колодки, фрикционные клинья, поглощающие аппараты, стальные задвижки и скальные ковши.',
            text_en='57+ industrial part SKUs in series production: brake shoes, draft gears, friction wedges, steel gate valves, and quarry rock buckets.',
            text_uz="Katalogda 57+ turdagi detal: tormoz kolodkalari, friksion klinlar, yutuvchi apparatlar, po'lat zadvijkalar va qoyatosh kovshlari.",
        )

        # 3. Categories
        cat_map = {}
        for cdata in CATEGORIES:
            cat, _ = Category.objects.update_or_create(
                slug=cdata['slug'],
                defaults=cdata,
            )
            cat_map[cat.slug] = cat

        # 4. Products (all 57 real factory items)
        Product.objects.all().delete()
        product_objs = []
        for (
            pid, cat_slug, img,
            name_ru, name_en, name_uz,
            gost_code, material,
            desc_ru, desc_en, desc_uz,
            featured,
        ) in PRODUCTS:
            product_objs.append(
                Product(
                    id=pid,
                    category=cat_map[cat_slug],
                    img=img,
                    name=name_ru,
                    name_en=name_en,
                    name_uz=name_uz,
                    gost_code=gost_code,
                    material=material,
                    description=desc_ru,
                    description_en=desc_en,
                    description_uz=desc_uz,
                    is_featured=featured,
                )
            )
        Product.objects.bulk_create(product_objs)

        # 5. About
        About_model.objects.all().delete()
        About_model.objects.create(
            img='slider/hero-foundry.jpg',
            title='Более 50 лет надёжного литейного и механического производства',
            title_en='Over 50 Years of Reliable Foundry & Mechanical Production',
            title_uz="50 yildan ortiq ishonchli quyma va mexanika tajribasi",
            text=(
                'Основанный в 1973 году, Туракурганский механический завод специализируется на производстве '
                'ответственных чугунных и стальных отливок, запасных частей для железнодорожных грузовых вагонов, '
                'трубопроводной арматуры и усиленного навесного оборудования для экскаваторов. '
                'Каждая партия проходит геометрический и прочностной контроль в соответствии с ГОСТ.'
            ),
            text_en=(
                'Founded in 1973 in Uzbekistan\'s Fergana Valley, Turakurgan Mechanical & Foundry Plant specializes in '
                'high-integrity cast iron and carbon/alloy steel components for freight railways, municipal utilities, '
                'and mining earthmoving equipment. Every production batch undergoes strict dimensional inspection '
                'and material verification against GOST engineering drawings.'
            ),
            text_uz=(
                "1973-yilda tashkil etilgan To'raqo'rg'on mexanika zavodi yuk temir yo'l vagonlari uchun mas'uliyatli "
                "po'lat va cho'yan quymalar, quvur armaturalari hamda ekskavatorlar uchun kuchaytirilgan kovshlar "
                "ishlab chiqarishga ixtisoslashgan. Har bir partiya GOST chizmalari bo'yicha qat'iy nazoratdan o'tadi."
            ),
        )

        # 6. Realistic Statistics
        Statistics.objects.all().delete()
        Statistics.objects.create(
            project_finished=53,   # Years in operation since 1973
            client=120,            # Industrial partners
            hour_work=57,          # Active catalog SKUs
            award_won=100,         # % GOST QC
        )

        # 7. Gallery (8 real factory photos)
        Picture.objects.all().delete()
        Picture.objects.bulk_create([
            Picture(img=img, caption=cap_ru, caption_en=cap_en, caption_uz=cap_uz)
            for img, cap_ru, cap_en, cap_uz in GALLERY_PHOTOS
        ])

        # 8. Team (demo-safe sanitized titles, keeping original plant team photos)
        TeamMember.objects.all().delete()
        TeamMember.objects.create(
            img='team_members/worker.jpg',
            name='Ulugbek Yuldashev',
            job='Директор завода',
            job_en='Plant Director',
            job_uz='Zavod direktori',
        )
        TeamMember.objects.create(
            img='team_members/worker_8YJ51cL.jpg',
            name='Murodjon Karimov',
            job='Руководитель производства и ОТК',
            job_en='Head of Foundry Operations & QC',
            job_uz='Ishlab chiqarish va sifat nazorati rahbari',
        )

        # 9. Clean, realistic B2B industrial testimonials
        Client.objects.all().delete()
        Client.objects.create(
            name='Timur Akhmedov',
            role='Главный инженер, Вагоноремонтное депо',
            role_en='Chief Engineer, Regional Freight Car Depot',
            role_uz='Bosh muhandis, Vagon ta’mirlash deposi',
            idea='Стабильное качество литья тормозных колодок и фрикционных клиньев. Все партии приходят строго по чертежам и точно в срок.',
            idea_en='Consistent metallurgical quality across brake shoes and friction wedges. Every shipment arrives strictly to GOST drawings and on schedule.',
            idea_uz='Tormoz kolodkalari va friksion klinlar sifati doimiy yuqori. Barcha partiyalar chizmalarga mos va o‘z vaqtida yetkaziladi.',
            rate=5,
        )
        Client.objects.create(
            name='Sergey Volkov',
            role='Директор по закупкам, ЖД Логистика СНГ',
            role_en='Procurement Director, CIS Rail Logistics',
            role_uz='Xaridlar direktori, MDH Temir yo‘l logistikasi',
            idea='Закупаем закладные болты, поглощающие аппараты 73ZW и комплектующие полувагонов уже третий год — отличное соотношение цены и ресурса.',
            idea_en='We have sourced embedded track bolts, 73ZW draft gears, and gondola hardware for three years running — dependable durability and fair lead times.',
            idea_uz='Uch yildan beri zakladnoy boltlar, 73ZW yutuvchi apparatlar va yarim vagon qismlarini xarid qilamiz — ishonchli sifat.',
            rate=5,
        )
        Client.objects.create(
            name='Azizbek Rakhimov',
            role='Руководитель парка спецтехники, КарьерСтрой',
            role_en='Fleet Manager, Quarry & Earthworks Co.',
            role_uz='Maxsus texnika parki rahbari, KaryerQurilish',
            idea='Скальный ковш и зубья ЭКГ-5 отлично выдерживают абразивную породу. Сварные швы и сталь на высоком промышленном уровне.',
            idea_en='Their quarry rock bucket and EKG-5 teeth hold up remarkably well in abrasive stone. Solid welds, thick wear plates, and responsive engineering.',
            idea_uz='Qoyatosh kovshi va EKG-5 tishlari qattiq jinslarda a’lo darajada ishlamoqda. Mustahkam payvand va sifatli po‘lat.',
            rate=5,
        )

        # 10. Developers (Odilbek refreshed + Khumoyunmirzo credited, all links fixed!)
        Programmer.objects.all().delete()
        Programmer.objects.create(
            img='programmers/photo.jpg',
            name='Odilbek Shavkatov',
            job='Full-Stack & DevOps Engineer',
            job_en='Full-Stack & DevOps Engineer',
            job_uz='Full-Stack va DevOps muhandisi',
            text=(
                'Full-Stack и DevOps инженер, специализирующийся на Django, Linux/Ubuntu, Nginx, облачных деплоях '
                'и модернизации продакшн веб-приложений. Отвечает за архитектуру, инфраструктуру и обновление платформы 2026.'
            ),
            text_en=(
                'Full-Stack & DevOps Engineer specializing in Python/Django architecture, Linux/Ubuntu servers, '
                'Nginx, CI/CD, and cloud deployments. Led the 2026 modernization, multilingual catalog UX, and Heroku production setup.'
            ),
            text_uz=(
                "Python/Django arxitekturasi, Linux/Ubuntu serverlari, Nginx, CI/CD va bulutli joylashtirishga ixtisoslashgan "
                "Full-Stack va DevOps muhandisi. 2026-yilgi platforma modernizatsiyasi va Heroku joylashuvi muallifi."
            ),
            skills='Python, Django 5.2, DevOps, Ubuntu, Nginx, Gunicorn, Heroku, Git',
            github='https://github.com/OdilbekDeveloper',
            telegram='https://t.me/d3smon',
            instagram=None,
            facebook=None,
        )
        Programmer.objects.create(
            img='programmers/photo_2024-01-16_00-39-26.jpg',
            name='Khumoyunmirzo Abdukhalimov',
            job='Back-End Developer',
            job_en='Back-End Developer',
            job_uz='Back-End dasturchi',
            text=(
                'Back-End разработчик, специализирующийся на Python, Django, Django REST Framework и PostgreSQL. '
                'Разработал первоначальную структуру моделей, каталога продукции и бэкенд-логики проекта.'
            ),
            text_en=(
                'Back-End Developer focused on Python, Django, Django REST Framework, and PostgreSQL. '
                'Built the original data models, product catalog ingestion, and core backend foundation of the site.'
            ),
            text_uz=(
                'Python, Django, Django REST Framework va PostgreSQL yo‘nalishidagi Back-End dasturchi. '
                'Loyihaning dastlabki modellar tuzilmasi va katalog bazasini yaratgan.'
            ),
            skills='Python, Django, DRF, PostgreSQL, REST API, HTML/CSS',
            github='https://github.com/Khumoyunm1rzo01/',
            telegram='https://t.me/Backend_Developer_0111',
            instagram='https://www.instagram.com/khumoyunmirzoabdukhalimov/',
            facebook=None,
        )

        self.stdout.write(
            self.style.SUCCESS(
                f'Seeded {Category.objects.count()} categories, '
                f'{Product.objects.count()} products, '
                f'{Picture.objects.count()} gallery photos, '
                f'{Programmer.objects.count()} developers.'
            )
        )
