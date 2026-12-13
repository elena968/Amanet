/**
 * North Macedonia's 8 statistical regions, approximate centers/colors,
 * and well-known cities & villages (with English & Macedonian names).
 */
window.AMANET_REGIONS = [
  {
    id: "skopje",
    nameEn: "Skopje",
    nameMk: "Скопски",
    center: [41.9981, 21.4254],
    color: "#9f2a2b",
    blurbEn: "The capital region, home to the Old Bazaar, Matka canyon and centuries of layered urban heritage.",
    blurbMk: "???????? ??????? ?????? ? ??????? ???????, ??????? ????? ? ?????? ???????? ?????? ??????????.",
    villages: [
      { name: "Skopje (Old Bazaar)", nameMk: "Скопје (Стара чаршија)", lat: 42.0014, lng: 21.4368 },
      { name: "Gorno Nerezi", nameMk: "Горно Нерези", lat: 41.9767, lng: 21.3744 },
      { name: "Matka", nameMk: "Матка", lat: 41.9519, lng: 21.2981 },
      { name: "Kuchevishte", nameMk: "Кучевиште", lat: 42.1114, lng: 21.4192 }
    ]
  },
  {
    id: "pelagonia",
    nameEn: "Pelagonia",
    nameMk: "Пелагониски",
    center: [41.15, 21.35],
    color: "#b45309",
    blurbEn: "Fertile plain of Bitola, Prilep and Krushevo, known for old bazaars, monasteries and traditional crafts.",
    blurbMk: "?????? ??????? ????? ??????, ?????? ? ??????? ? ????? ??????, ????????? ? ????????????? ???????.",
    villages: [
      { name: "Bitola", nameMk: "Битола", lat: 41.0314, lng: 21.3347 },
      { name: "Krushevo", nameMk: "Крушево", lat: 41.3703, lng: 21.2489 },
      { name: "Prilep", nameMk: "Прилеп", lat: 41.3451, lng: 21.555 },
      { name: "Brajchino", nameMk: "Брајчино", lat: 40.9056, lng: 21.1592 },
      { name: "Resen", nameMk: "Ресен", lat: 41.0894, lng: 21.0122 },
      { name: "Nizhepole", nameMk: "Нижеполе", lat: 41.0108, lng: 21.2464 }
    ]
  },
  {
    id: "southwest",
    nameEn: "Southwest",
    nameMk: "Југозападен",
    center: [41.25, 20.75],
    color: "#1e5f74",
    blurbEn: "Lake Ohrid and Struga, with lakeside villages, old churches and living fishing traditions.",
    blurbMk: "?????????? ????? ? ?????? ? ?????????? ????, ????? ????? ? ???? ???????? ????????.",
    villages: [
      { name: "Vevchani", nameMk: "Вевчани", lat: 41.2406, lng: 20.5931 },
      { name: "Ohrid", nameMk: "Охрид", lat: 41.1172, lng: 20.8016 },
      { name: "Struga", nameMk: "Струга", lat: 41.1778, lng: 20.6789 },
      { name: "Trpejca", nameMk: "Трпејца", lat: 40.9606, lng: 20.7836 },
      { name: "Radozhda", nameMk: "Радожда", lat: 41.1031, lng: 20.6336 },
      { name: "Belica", nameMk: "Белица", lat: 41.4044, lng: 20.6489 }
    ]
  },
  {
    id: "polog",
    nameEn: "Polog",
    nameMk: "Полошки",
    center: [41.79, 20.92],
    color: "#3f6212",
    blurbEn: "Mountain region of Tetovo and Gostivar, famous for Galichnik, Lazaropole and Mijak craft traditions.",
    blurbMk: "????????? ?????? ????? ?????? ? ????????, ?????? ?? ????????, ?????????? ? ????????? ???????.",
    villages: [
      { name: "Galichnik", nameMk: "Галичник", lat: 41.5928, lng: 20.6542 },
      { name: "Lazaropole", nameMk: "Лазарополе", lat: 41.5356, lng: 20.6956 },
      { name: "Tetovo", nameMk: "Тетово", lat: 42.0069, lng: 20.9715 },
      { name: "Gostivar", nameMk: "Гостивар", lat: 41.8026, lng: 20.9089 },
      { name: "Janche", nameMk: "Јанче", lat: 41.5881, lng: 20.6311 }
    ]
  },
  {
    id: "vardar",
    nameEn: "Vardar",
    nameMk: "Вардарски",
    center: [41.55, 21.95],
    color: "#7c3aed",
    blurbEn: "Central valley along the Vardar river, with Veles, Kavadarci vineyards and old town quarters.",
    blurbMk: "????????? ?????? ?????? ?????? ? ?????, ????????????? ????? ? ??????? ??????? ?????.",
    villages: [
      { name: "Veles", nameMk: "Велес", lat: 41.7156, lng: 21.7756 },
      { name: "Kavadarci", nameMk: "Кавадарци", lat: 41.4331, lng: 22.0119 },
      { name: "Negotino", nameMk: "Неготино", lat: 41.4844, lng: 22.0906 },
      { name: "Demir Kapija", nameMk: "Демир Капија", lat: 41.4061, lng: 22.2422 },
      { name: "Bogomila", nameMk: "Богомила", lat: 41.5936, lng: 21.4719 }
    ]
  },
  {
    id: "east",
    nameEn: "East",
    nameMk: "Источен",
    center: [41.78, 22.45],
    color: "#0f766e",
    blurbEn: "Rolling hills and forests around Shtip, Kochani and Berovo, rich in monasteries and rural memory.",
    blurbMk: "????? ? ???? ????? ????, ?????? ? ?????? ? ?????? ?? ????????? ? ?????? ????????.",
    villages: [
      { name: "Berovo", nameMk: "Берово", lat: 41.7031, lng: 22.8578 },
      { name: "Shtip", nameMk: "Штип", lat: 41.7458, lng: 22.1958 },
      { name: "Kochani", nameMk: "Кочани", lat: 41.9164, lng: 22.4128 },
      { name: "Lesnovo", nameMk: "Лесново", lat: 42.0133, lng: 22.2278 },
      { name: "Pehchevo", nameMk: "Пехчево", lat: 41.7622, lng: 22.8875 }
    ]
  },
  {
    id: "southeast",
    nameEn: "Southeast",
    nameMk: "Југоисточен",
    center: [41.42, 22.65],
    color: "#be123c",
    blurbEn: "Warm south around Strumica, Gevgelija and Dojran, known for markets, vineyards and lake stories.",
    blurbMk: "??????? ??? ????? ????????, ????????? ? ?????? ? ??????, ????? ? ??????? ????????.",
    villages: [
      { name: "Koleshino", nameMk: "Колешино", lat: 41.3853, lng: 22.8114 },
      { name: "Strumica", nameMk: "Струмица", lat: 41.4378, lng: 22.6427 },
      { name: "Smolari", nameMk: "Смолари", lat: 41.3728, lng: 22.9056 },
      { name: "Gevgelija", nameMk: "Гевгелија", lat: 41.1417, lng: 22.5014 },
      { name: "Dojran", nameMk: "Дојран", lat: 41.1864, lng: 22.7208 }
    ]
  },
  {
    id: "northeast",
    nameEn: "Northeast",
    nameMk: "Североисточен",
    center: [42.13, 22.05],
    color: "#6b4f35",
    blurbEn: "Kumanovo, Kratovo and Kriva Palanka, with medieval towers, mines and mountain villages.",
    blurbMk: "????????, ??????? ? ????? ??????? ? ????????????? ????, ??????? ? ????????? ????.",
    villages: [
      { name: "Kratovo", nameMk: "Кратово", lat: 42.0786, lng: 22.1778 },
      { name: "Kumanovo", nameMk: "Куманово", lat: 42.1322, lng: 21.7144 },
      { name: "Kriva Palanka", nameMk: "Крива Паланка", lat: 42.2017, lng: 22.3317 },
      { name: "Staro Nagorichane", nameMk: "Старо Нагоричане", lat: 42.1981, lng: 21.8286 }
    ]
  }
];

window.AMANET_CATEGORIES = [
  { id: "all", labelEn: "All Heritage", labelMk: "Сè" },
  { id: "fountains", labelEn: "Fountains & Springs", labelMk: "Чешми и извори" },
  { id: "family", labelEn: "Family History", labelMk: "Семејна историја" },
  { id: "architecture", labelEn: "Architecture & Bridges", labelMk: "Архитектура и мостови" },
  { id: "crafts", labelEn: "Crafts & Textiles", labelMk: "Занаети и вез" },
  { id: "audio_oral", labelEn: "Oral Stories & Songs", labelMk: "Усни преданија и песни" },
  { id: "other", labelEn: "Village Life", labelMk: "Селски живот" }
];
