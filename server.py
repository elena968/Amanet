"""Amanet — Cultural Heritage Map of Macedonia local prototype server."""

from __future__ import annotations

import json
import mimetypes
import os
import re
import sqlite3
import traceback
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, unquote, urlparse

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
DATA_DIR = BASE_DIR / "data"
UPLOADS_DIR = BASE_DIR / "uploads"
DEFAULT_DB_PATH = DATA_DIR / "amanet.db"

MAX_UPLOAD_BYTES = 60 * 1024 * 1024  # 60 MB per submission

ALLOWED_MEDIA_EXTENSIONS = {
    ".jpg": "image",
    ".jpeg": "image",
    ".png": "image",
    ".webp": "image",
    ".gif": "image",
    ".svg": "image",
    ".mp3": "audio",
    ".wav": "audio",
    ".ogg": "audio",
    ".m4a": "audio",
    ".aac": "audio",
    ".mp4": "video",
    ".webm": "video",
    ".mov": "video",
}

SEED_ENTRIES: list[dict[str, Any]] = [
    {
        "title": "The Old Stone Fountain (Gorna Cheshma) & 1924 Gathering",
        "title_mk": "Старата камена чешма (Горна чешма) и собирот од 1924 г.",
        "village": "Vevchani",
        "village_mk": "Вевчани",
        "region": "southwest",
        "lat": 41.2406,
        "lng": 20.5931,
        "era": "1920s",
        "era_mk": "1920-ти",
        "category": "fountains",
        "description": (
            "Built around the cold mountain springs of Jablanica, Gorna Cheshma served as "
            "the daily meeting point for Vevchani families. Women filled copper pitchers at dawn, "
            "while elders negotiated water rights and shared news from Bitola and Ohrid."
        ),
        "description_mk": (
            "Изградена околу студените планински извори на Јабланица, Горна чешма служела како "
            "секојдневно собиралиште на вевчанските семејства. Жените полнеле бакарни ѓумови в зори, "
            "а старите се договарале за редот за вода и разменувале вести од Битола и Охрид."
        ),
        "past_note": (
            "Before the 1968 stone paving, the basin was surrounded by hand-hewn limestone troughs "
            "for livestock and an ancient walnut tree whose shade hosted summer weddings."
        ),
        "past_note_mk": (
            "Пред калдрмисувањето во 1968 година, коритото било опкружено со рачно клесани камени "
            "поила за добиток и стар орев под чија сенка се правеле летни свадби."
        ),
        "contributor_name": "Kosta Poposki",
        "contributor_name_mk": "Коста Попоски",
        "status": "approved",
        "media": [
            {
                "media_type": "image",
                "url": "/static/sample-media/vevchani-fountain.svg",
                "caption": "Archival illustration: Vevchani stone fountain & copper vessels (c. 1924)",
                "caption_mk": "Архивска илустрација: Вевчанската камена чешма и бакарни садови (околу 1924)",
            },
            {
                "media_type": "audio",
                "url": "/static/sample-media/heritage-chime.wav",
                "caption": "Recorded spring ambience & oral memory cue",
                "caption_mk": "Аудио запис од амбиентот на изворот и усно предание",
            },
        ],
    },
    {
        "title": "Vevchani Masquerade Costumes & Hemp Weaving",
        "title_mk": "Вевчанските маски и ткаењето на коноп",
        "village": "Vevchani",
        "village_mk": "Вевчани",
        "region": "southwest",
        "lat": 41.2406,
        "lng": 20.5931,
        "era": "1930s",
        "era_mk": "1930-ти",
        "category": "crafts",
        "description": (
            "Every January, Vevchani households prepared wool and hemp costumes for the "
            "Vasilichari masquerade. Grandmothers wove the thick cloth on wooden looms and "
            "embroidered protective motifs on sleeves and aprons to welcome the new year."
        ),
        "description_mk": (
            "Секој јануари, вевчанските домаќинства подготвувале волнени и конопени костими за "
            "василичарската маскарада. Бабите ткаеле дебела ткаенина на дрвени разбои и везеле "
            "заштитни мотиви на ракавите и престилките за добредојде на новата година."
        ),
        "past_note": (
            "Older costume pieces are still kept in carved wooden chests; some sheep-wool "
            "masks were repaired every generation rather than replaced."
        ),
        "past_note_mk": (
            "Стари делови од костимите сè уште се чуваат во резбани дрвени сандаци; некои "
            "маски од овча волна се поправале секоја генерација наместо да се заменат."
        ),
        "contributor_name": "Evgenija Uzunova",
        "contributor_name_mk": "Евгенија Узунова",
        "status": "approved",
        "media": [
            {
                "media_type": "image",
                "url": "/static/sample-media/krushevo-house.svg",
                "caption": "Woven costume & embroidery motif kept by a Vevchani family (reconstruction)",
                "caption_mk": "Ткаен костим и везен мотив чуван од вевчанско семејство (реконструкција)",
            }
        ],
    },
    {
        "title": "Oral Memory: The 1924 Gathering at Gorna Cheshma",
        "title_mk": "Усно предание: собирот од 1924 г. кај Горна чешма",
        "village": "Vevchani",
        "village_mk": "Вевчани",
        "region": "southwest",
        "lat": 41.2406,
        "lng": 20.5931,
        "era": "1920s",
        "era_mk": "1920-ти",
        "category": "audio_oral",
        "description": (
            "In this recorded family memory, elders describe how the whole neighborhood "
            "gathered at Gorna Cheshma after the summer harvest. Water was shared in a strict "
            "order, and the youngest children carried the first copper pitchers home."
        ),
        "description_mk": (
            "Во ова запишано семејно сеќавање, старите раскажуваат како целото маало се "
            "собирало кај Горна чешма по летната жетва. Водата се делела по строг ред, а "
            "најмалите деца ги носеле првите бакарни ѓумови дома."
        ),
        "past_note": (
            "The recording was made in a family kitchen and still carries the sound of the "
            "fountain trough in the background."
        ),
        "past_note_mk": (
            "Снимката е направена во семејна кујна и во позадината сè уште се слуша звукот "
            "од коритото на чешмата."
        ),
        "contributor_name": "Kosta Poposki",
        "contributor_name_mk": "Коста Попоски",
        "status": "approved",
        "media": [
            {
                "media_type": "audio",
                "url": "/static/sample-media/heritage-chime.wav",
                "caption": "Oral memory: the fountain and the 1924 gathering (sample recording)",
                "caption_mk": "Усно предание: чешмата и собирот од 1924 г. (примерок од запис)",
            }
        ],
    },
    {
        "title": "Bitola Studio Portraits & the Photographers' Guild",
        "title_mk": "Битолските студиски портрети и фотографскиот еснаф",
        "village": "Bitola",
        "village_mk": "Битола",
        "region": "pelagonia",
        "lat": 41.0314,
        "lng": 21.3347,
        "era": "1910s",
        "era_mk": "1910-ти",
        "category": "family",
        "description": (
            "At the start of the twentieth century, Bitola's photographers' guild produced "
            "carefully posed family portraits on Sirok Sokak. Families wore their finest town "
            "clothes, and the finished photographs were sent to relatives working abroad."
        ),
        "description_mk": (
            "На почетокот на дваесеттиот век, битолскиот фотографски еснаф изработувал внимателно "
            "поставени семејни портрети на Широк Сокак. Семејствата носеле најубава градска облека, "
            "а готовите фотографии ги праќале до роднините што работеле во странство."
        ),
        "past_note": (
            "Glass-plate negatives from several studios survived in family attics and were later "
            "copied by the Bitola museum."
        ),
        "past_note_mk": (
            "Стаклени негативи од неколку студија преживеале во семејни тавани и подоцна биле "
            "копирани од Битолскиот музеј."
        ),
        "contributor_name": "Ana Petrusheva",
        "contributor_name_mk": "Ана Петрушева",
        "status": "approved",
        "media": [
            {
                "media_type": "image",
                "url": "/static/sample-media/galichnik-family.svg",
                "caption": "Studio portrait style of a Bitola family (reconstruction)",
                "caption_mk": "Стил на студиски портрет на битолско семејство (реконструкција)",
            }
        ],
    },
    {
        "title": "Sirok Sokak Coffeehouse Songs",
        "title_mk": "Песните на битолските кафеани на Широк Сокак",
        "village": "Bitola",
        "village_mk": "Битола",
        "region": "pelagonia",
        "lat": 41.0314,
        "lng": 21.3347,
        "era": "1930s",
        "era_mk": "1930-ти",
        "category": "audio_oral",
        "description": (
            "Café musicians on Sirok Sokak played clarinet and tambura melodies that mixed "
            "Ottoman, Balkan and European influences. Regular guests remembered whole song "
            "cycles and passed them on to the next generation of players."
        ),
        "description_mk": (
            "Кафеанските музичари на Широк Сокак свиреле кларинет и тамбура, мешајќи османлиски, "
            "балкански и европски влијанија. Постојаните гости паметеле цели циклуси песни и ги "
            "предавале на следната генерација музичари."
        ),
        "past_note": (
            "The old coffeehouses closed one by one after the 1960s, but their song repertoire "
            "is still played at Bitola weddings."
        ),
        "past_note_mk": (
            "Старите кафеани се затворале една по една по 1960-тите, но нивниот репертоар сè "
            "уште се свири на битолските свадби."
        ),
        "contributor_name": "Marija Ristevska",
        "contributor_name_mk": "Марија Ристевска",
        "status": "approved",
        "media": [
            {
                "media_type": "audio",
                "url": "/static/sample-media/heritage-chime.wav",
                "caption": "Reconstructed coffeehouse melody (sample tone)",
                "caption_mk": "Реконструирана кафеанска мелодија (примерок од тон)",
            }
        ],
    },
    {
        "title": "Petrovi Family Portrait Before Migration (Pechalba)",
        "title_mk": "Семејниот портрет на Петрови пред печалбата",
        "village": "Galichnik",
        "village_mk": "Галичник",
        "region": "polog",
        "lat": 41.5928,
        "lng": 20.6542,
        "era": "1910s",
        "era_mk": "1910-ти",
        "category": "family",
        "description": (
            "A studio-style courtyard portrait of three generations of the Petrovi household "
            "taken in July 1912, days before the eldest sons departed on pechalba (seasonal labor) "
            "toward Belgrade and Bucharest. Notice the hand-embroidered Miyak bridal vest."
        ),
        "description_mk": (
            "Дворски портрет на три генерации од семејството Петрови фотографиран во јули 1912 г., "
            "неколку дена пред постарите синови да заминат на печалба кон Белград и Букурешт. "
            "Забележете го рачно везениот мијачки невестински елек."
        ),
        "past_note": (
            "The stone house behind them still stands near the Sveti Petar church; the upper wooden "
            "chardak balcony was restored by grandchildren in 1998."
        ),
        "past_note_mk": (
            "Камената куќа зад нив сè уште стои близу црквата Св. Петар; горниот дрвен чардак "
            "бил обновен од внуците во 1998 година."
        ),
        "contributor_name": "Elena Trajkovska",
        "contributor_name_mk": "Елена Трајковска",
        "status": "approved",
        "media": [
            {
                "media_type": "image",
                "url": "/static/sample-media/galichnik-family.svg",
                "caption": "Sepia reconstruction: Petrovi family courtyard portrait (1912)",
                "caption_mk": "Сепија реконструкција: Дворски портрет на семејството Петрови (1912)",
            }
        ],
    },
    {
        "title": "Kratovo Stone Bridges & Copper Workshop Bell",
        "title_mk": "Кратовските камени мостови и бакарџиското ѕвонче",
        "village": "Kratovo",
        "village_mk": "Кратово",
        "region": "northeast",
        "lat": 42.0786,
        "lng": 22.1778,
        "era": "1890s",
        "era_mk": "1890-ти",
        "category": "architecture",
        "description": (
            "Spanning the Kratovska River inside a dormant volcanic crater, Radin Most connected "
            "medieval silversmith and coppersmith quarters. Artisans hammered kazani cauldrons "
            "that traveled to markets across the Balkans."
        ),
        "description_mk": (
            "Премостувајќи ја Кратовска Река во згаснат вулкански кратер, Радин Мост ги поврзувал "
            "средновековните кујунџиски и казанџиски маала. Мајсторите ковале бакарни казани што "
            "се продавале низ целиот Балкан."
        ),
        "past_note": (
            "Older residents recall wooden watermills lining the riverbank below the bridge arches "
            "until the mid-1950s."
        ),
        "past_note_mk": (
            "Постарите жители паметат дрвени воденици наредени покрај брегот под сводовите на "
            "мостот сè до средината на 1950-тите."
        ),
        "contributor_name": "Stojan Mitrev",
        "contributor_name_mk": "Стојан Митрев",
        "status": "approved",
        "media": [
            {
                "media_type": "image",
                "url": "/static/sample-media/kratovo-bridge.svg",
                "caption": "Archival sketch: Radin Most stone arch & tower skyline (c. 1898)",
                "caption_mk": "Архивска скица: Камениот свод на Радин Мост и кулите (околу 1898)",
            }
        ],
    },
    {
        "title": "Sirok Sokak Guild Houses & Old Clock Chimes",
        "title_mk": "Еснафските куќи на Широк Сокак и звукот на Саат Кула",
        "village": "Bitola",
        "village_mk": "Битола",
        "region": "pelagonia",
        "lat": 41.0314,
        "lng": 21.3347,
        "era": "1930s",
        "era_mk": "1930-ти",
        "category": "architecture",
        "description": (
            "Along the promenade leading to Saat Kula, tailors, photographers, and spice merchants "
            "kept ledgers in three scripts. Families gathered every Sunday evening in traditional "
            "and European town attire."
        ),
        "description_mk": (
            "По должината на шеталиштето кон Саат Кула, терзии, фотографи и трговци со зачини "
            "воделе тефтери на три писма. Семејствата се собирале секоја недела навечер во "
            "традиционална и градска облека."
        ),
        "past_note": (
            "The ground floor held a famous boza and salep shop whose marble counter was moved "
            "from an Ottoman-era khan in 1928."
        ),
        "past_note_mk": (
            "На приземјето имало позната бозаџилница и салепчилница чиј мермерен пулт бил пренесен "
            "од стар ан во 1928 година."
        ),
        "contributor_name": "Marija Ristevska",
        "contributor_name_mk": "Марија Ристевска",
        "status": "approved",
        "media": [
            {
                "media_type": "image",
                "url": "/static/sample-media/bitola-clocktower.svg",
                "caption": "Bitola Saat Kula & guild storefronts (c. 1932)",
                "caption_mk": "Битолската Саат Кула и еснафските дуќани (околу 1932)",
            },
            {
                "media_type": "audio",
                "url": "/static/sample-media/heritage-chime.wav",
                "caption": "Evening town bell motif (reconstructed tone)",
                "caption_mk": "Мотив од вечерното градско ѕвоно (реконструкција)",
            },
        ],
    },
    {
        "title": "Krushevo Ilinden Bell & Walnut Loom Tradition",
        "title_mk": "Крушевското ѕвоно и традицијата на разбојот",
        "village": "Krushevo",
        "village_mk": "Крушево",
        "region": "pelagonia",
        "lat": 41.3703,
        "lng": 21.2489,
        "era": "1900s",
        "era_mk": "1900-ти",
        "category": "crafts",
        "description": (
            "At 1,350 meters elevation, Krushevo homes combined brightly painted facades with "
            "carved wooden ceilings. Grandmothers wove crimson wool blankets on upright looms "
            "using natural madder-root and walnut-husk dyes."
        ),
        "description_mk": (
            "На 1.350 метри надморска височина, крушевските куќи спојувале живописни фасади со "
            "резбани тавани. Бабите ткаеле црвени волнени јамболии на разбој користејќи природни "
            "бои од броќ и ореови лушпи."
        ),
        "past_note": (
            "Many looms were hidden in stone cellars in 1903 and brought back upstairs once "
            "the town rebuilt its neighborhoods."
        ),
        "past_note_mk": (
            "Многу разбои биле скриени во камени визби во 1903 година и повторно вратени горе "
            "откако градот ги обновил маалата."
        ),
        "contributor_name": "Nikola Karevski",
        "contributor_name_mk": "Никола Каревски",
        "status": "approved",
        "media": [
            {
                "media_type": "image",
                "url": "/static/sample-media/krushevo-house.svg",
                "caption": "Traditional Krushevo facade & embroidery motif",
                "caption_mk": "Традиционална крушевска фасада и везен мотив",
            }
        ],
    },
    {
        "title": "Berovo Maleševo Pine Fountain & Shepherd Song",
        "title_mk": "Беровската борова чешма и овчарската песна",
        "village": "Berovo",
        "village_mk": "Берово",
        "region": "east",
        "lat": 41.7031,
        "lng": 22.8578,
        "era": "1950s",
        "era_mk": "1950-ти",
        "category": "audio_oral",
        "description": (
            "High in the Maleshevo mountains, shepherds carved wooden flutes (kaval) beside "
            "cold spring troughs. Elders still remember the melodic calls used to guide flocks "
            "home through afternoon mountain fog."
        ),
        "description_mk": (
            "Високо во Малешевските Планини, овчарите делкале дрвени кавали покрај студените "
            "изворски корита. Старите сè уште ги паметат мелодиите со кои ги воделе стадата "
            "дома низ попладневната планинска магла."
        ),
        "past_note": (
            "The old timber trough was replaced with granite in 1962, though the spring itself "
            "has never run dry."
        ),
        "past_note_mk": (
            "Старото дрвено корито било заменето со гранит во 1962 година, иако самиот извор "
            "никогаш не пресушил."
        ),
        "contributor_name": "Vasko Georgiev",
        "contributor_name_mk": "Васко Георгиев",
        "status": "approved",
        "media": [
            {
                "media_type": "audio",
                "url": "/static/sample-media/heritage-chime.wav",
                "caption": "Pastoral melody & spring recording sample",
                "caption_mk": "Пасторална мелодија и примерок од звук на извор",
            }
        ],
    },
    {
        "title": "Veles Pottery Kilns of Kojnik Quarter",
        "title_mk": "Грнчарските печки на Којник во Велес",
        "village": "Veles",
        "village_mk": "Велес",
        "region": "vardar",
        "lat": 41.7156,
        "lng": 21.7756,
        "era": "1940s",
        "era_mk": "1940-ти",
        "category": "crafts",
        "description": (
            "Along the steep cobbled lanes of Kojnik above the Vardar River, master potters fired "
            "glazed water jugs (testija) and baking pans (tava) using clay dug from the riverbend."
        ),
        "description_mk": (
            "По стрмните калдрми на Којник над Вардар, мајсторите грнчари печеле глеѓосани "
            "тестии и земјени тави од глина ископана покрај речниот свијок."
        ),
        "past_note": (
            "Smoke from twelve neighborhood kilns used to rise every Friday morning before Saturday bazaar."
        ),
        "past_note_mk": (
            "Чад од дванаесет маалски печки се кревал секој петок наутро пред саботниот пазар."
        ),
        "contributor_name": "Dimitar Panov",
        "contributor_name_mk": "Димитар Панов",
        "status": "pending",
        "media": [
            {
                "media_type": "image",
                "url": "/static/sample-media/vevchani-fountain.svg",
                "caption": "Pending review: archival clay vessel sketch",
                "caption_mk": "За преглед: архивска скица на глинени садови",
            }
        ],
    },
    {
        "title": "Strumica Belasica Waterfall & Silk Weaving Notes",
        "title_mk": "Беласичките водопади и свиларството во Колешино",
        "village": "Koleshino",
        "village_mk": "Колешино",
        "region": "southeast",
        "lat": 41.3853,
        "lng": 22.8114,
        "era": "1920s",
        "era_mk": "1920-ти",
        "category": "family",
        "description": (
            "Families in Koleshino raised silkworms on mulberry leaves along the Belasica foothills "
            "and spun delicate headscarf threads passed down as dowry amanet."
        ),
        "description_mk": (
            "Семејствата во Колешино одгледувале свилени буби со лисја од црница под Беласица "
            "и пределе нежни свилени нишки за шамии што се предавале како чеиз и аманет."
        ),
        "past_note": (
            "Submitted by community member with family oral notes awaiting moderator verification."
        ),
        "past_note_mk": (
            "Испратено од член на заедницата со семејни усни белешки кои чекаат потврда од модератор."
        ),
        "contributor_name": "Biljana Stojanova",
        "contributor_name_mk": "Билјана Стојанова",
        "status": "pending",
        "media": [],
    },
]


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


# Macedonian Cyrillic ↔ Latin transliteration. The Latin side uses the ASCII
# digraphs already used by the sample data (Vevchani, Krushevo, Galichnik).
CYRILLIC_TO_LATIN_MAP = {
    "А": "A",
    "а": "a",
    "Б": "B",
    "б": "b",
    "В": "V",
    "в": "v",
    "Г": "G",
    "г": "g",
    "Д": "D",
    "д": "d",
    "Ѓ": "Gj",
    "ѓ": "gj",
    "Е": "E",
    "е": "e",
    "Ж": "Zh",
    "ж": "zh",
    "З": "Z",
    "з": "z",
    "Ѕ": "Dz",
    "ѕ": "dz",
    "И": "I",
    "и": "i",
    "Ј": "J",
    "ј": "j",
    "К": "K",
    "к": "k",
    "Л": "L",
    "л": "l",
    "Љ": "Lj",
    "љ": "lj",
    "М": "M",
    "м": "m",
    "Н": "N",
    "н": "n",
    "Њ": "Nj",
    "њ": "nj",
    "О": "O",
    "о": "o",
    "П": "P",
    "п": "p",
    "Р": "R",
    "р": "r",
    "С": "S",
    "с": "s",
    "Т": "T",
    "т": "t",
    "Ќ": "Kj",
    "ќ": "kj",
    "У": "U",
    "у": "u",
    "Ф": "F",
    "ф": "f",
    "Х": "H",
    "х": "h",
    "Ц": "C",
    "ц": "c",
    "Ч": "Ch",
    "ч": "ch",
    "Џ": "Dzh",
    "џ": "dzh",
    "Ш": "Sh",
    "ш": "sh",
    "Ѐ": "E",
    "ѐ": "e",
    "Ѝ": "I",
    "ѝ": "i",
}
CYRILLIC_TO_LATIN_TABLE = str.maketrans(CYRILLIC_TO_LATIN_MAP)

LATIN_TO_CYRILLIC_MAP = {
    "A": "А",
    "a": "а",
    "B": "Б",
    "b": "б",
    "V": "В",
    "v": "в",
    "G": "Г",
    "g": "г",
    "D": "Д",
    "d": "д",
    "E": "Е",
    "e": "е",
    "Z": "З",
    "z": "з",
    "I": "И",
    "i": "и",
    "J": "Ј",
    "j": "ј",
    "K": "К",
    "k": "к",
    "L": "Л",
    "l": "л",
    "M": "М",
    "m": "м",
    "N": "Н",
    "n": "н",
    "O": "О",
    "o": "о",
    "P": "П",
    "p": "п",
    "R": "Р",
    "r": "р",
    "S": "С",
    "s": "с",
    "T": "Т",
    "t": "т",
    "U": "У",
    "u": "у",
    "F": "Ф",
    "f": "ф",
    "H": "Х",
    "h": "х",
    "C": "Ц",
    "c": "ц",
    "Č": "Ч",
    "č": "ч",
    "Ć": "Ќ",
    "ć": "ќ",
    "Š": "Ш",
    "š": "ш",
    "Ž": "Ж",
    "ž": "ж",
    "Đ": "Ѓ",
    "đ": "ѓ",
    "Ǵ": "Ѓ",
    "ǵ": "ѓ",
    "DŽ": "Џ",
    "Dž": "Џ",
    "dž": "џ",
    "DZ": "Ѕ",
    "Dz": "Ѕ",
    "dz": "ѕ",
    "LJ": "Љ",
    "Lj": "Љ",
    "lj": "љ",
    "NJ": "Њ",
    "Nj": "Њ",
    "nj": "њ",
    "KJ": "Ќ",
    "Kj": "Ќ",
    "kj": "ќ",
    "GJ": "Ѓ",
    "Gj": "Ѓ",
    "gj": "ѓ",
    "ZH": "Ж",
    "Zh": "Ж",
    "zh": "ж",
    "CH": "Ч",
    "Ch": "Ч",
    "ch": "ч",
    "SH": "Ш",
    "Sh": "Ш",
    "sh": "ш",
    "DZH": "Џ",
    "Dzh": "Џ",
    "dzh": "џ",
}
LATIN_TO_CYRILLIC_PATTERN = re.compile(
    "|".join(
        re.escape(key)
        for key in sorted(LATIN_TO_CYRILLIC_MAP, key=len, reverse=True)
    )
)
CYRILLIC_PATTERN = re.compile(r"[\u0400-\u04FF]")

ENTRY_BILINGUAL_FIELDS = (
    "title",
    "village",
    "era",
    "description",
    "past_note",
    "contributor_name",
)
ADDITION_BILINGUAL_FIELDS = (
    "contributor_name",
    "era",
    "note",
    "past_note",
)


def to_latin_script(text: str) -> str:
    """Convert Macedonian Cyrillic characters to Latin, leaving other text intact."""
    return str(text or "").translate(CYRILLIC_TO_LATIN_TABLE)


def to_cyrillic_script(text: str) -> str:
    """Convert Latin characters (including Macedonian digraphs) to Cyrillic."""

    def replace(match: re.Match[str]) -> str:
        return LATIN_TO_CYRILLIC_MAP[match.group(0)]

    return LATIN_TO_CYRILLIC_PATTERN.sub(replace, str(text or ""))


def contains_cyrillic(text: str) -> bool:
    return bool(text and CYRILLIC_PATTERN.search(str(text)))


def bilingual_text(base: str, mk: str = "") -> tuple[str, str]:
    """Return the Latin and Cyrillic pair for one value, deriving the missing side.

    The submitted text is never discarded: whichever script was written is kept
    on its own side and the other is transliterated. If both are supplied, they
    are used as-is.
    """
    base = str(base or "")
    mk = str(mk or "")
    if base and mk:
        return base, mk
    if base:
        if contains_cyrillic(base):
            return to_latin_script(base), base
        return base, to_cyrillic_script(base)
    if mk:
        return (to_latin_script(mk) if contains_cyrillic(mk) else mk), mk
    return "", ""


def media_caption_values(caption: Any, caption_mk: Any = "") -> tuple[str, str]:
    """Bilingual captions for media, leaving file names readable in both modes."""
    base = str(caption or "")
    mk = str(caption_mk or "")
    if base and Path(base).suffix.lower() in ALLOWED_MEDIA_EXTENSIONS:
        if mk:
            return base, mk
        if contains_cyrillic(base):
            return to_latin_script(base), base
        return base, base
    return bilingual_text(base, mk)


def repair_bilingual_defaults(conn: sqlite3.Connection) -> None:
    """Fix *_mk values generated from the English fallback labels.

    Rows created before transliteration existed used "Community Contributor"
    and "Undated"; a literal transliteration would produce nonsense, so map
    them to their proper Macedonian labels.
    """
    for table in ("entries", "contributions"):
        conn.execute(
            f"""
            UPDATE {table}
            SET contributor_name_mk = 'Член на заедницата'
            WHERE contributor_name = 'Community Contributor'
              AND contributor_name_mk <> 'Член на заедницата'
            """
        )
        conn.execute(
            f"""
            UPDATE {table}
            SET era_mk = 'Недатирано'
            WHERE era = 'Undated' AND era_mk <> 'Недатирано'
            """
        )


def bilingual_values(
    payload: dict[str, Any], fields: tuple[str, ...]
) -> dict[str, str]:
    """Return base (English/Latin) and _mk (Cyrillic) values for each field.

    If the submitted value is Cyrillic, the original is kept as the Macedonian
    value and a Latin transliteration becomes the base value. If it is Latin,
    the original stays as the base value and a Cyrillic transliteration is
    generated for Macedonian mode. Explicitly supplied *_mk values win.
    """
    values: dict[str, str] = {}
    for field in fields:
        base, mk = bilingual_text(payload.get(field, ""), payload.get(f"{field}_mk", ""))
        values[field] = base
        values[f"{field}_mk"] = mk
    return values


def backfill_bilingual_rows(
    conn: sqlite3.Connection,
    table: str,
    id_column: str,
    fields: tuple[str, ...],
) -> None:
    """Fill missing *_mk columns for rows created before transliteration existed."""
    columns = [id_column]
    for field in fields:
        columns.extend([field, f"{field}_mk"])
    rows = conn.execute(
        f"SELECT {', '.join(columns)} FROM {table}"
    ).fetchall()
    for row in rows:
        updates: dict[str, str] = {}
        for field in fields:
            base = row[field] or ""
            mk = row[f"{field}_mk"] or ""
            if mk or not base:
                continue
            if contains_cyrillic(base):
                updates[field] = to_latin_script(base)
                updates[f"{field}_mk"] = base
            else:
                updates[f"{field}_mk"] = to_cyrillic_script(base)
        if updates:
            assignments = ", ".join(f"{name} = ?" for name in updates)
            conn.execute(
                f"UPDATE {table} SET {assignments} WHERE {id_column} = ?",
                (*updates.values(), row[id_column]),
            )


@contextmanager
def _db_conn(db_path: Path):
    conn = sqlite3.connect(db_path, timeout=15.0)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def _ensure_columns(conn: sqlite3.Connection, table: str, columns: dict[str, str]) -> None:
    existing = {row["name"] for row in conn.execute(f"PRAGMA table_info({table})").fetchall()}
    for col_name, col_def in columns.items():
        if col_name not in existing:
            conn.execute(f"ALTER TABLE {table} ADD COLUMN {col_name} {col_def}")


def _insert_seed_entry(conn: sqlite3.Connection, item: dict[str, Any], now: str) -> int:
    """Insert one curated sample entry together with its media."""
    cur = conn.execute(
        """
        INSERT INTO entries (
            title, title_mk, village, village_mk, region, lat, lng,
            era, era_mk, category, description, description_mk,
            past_note, past_note_mk, contributor_name, contributor_name_mk,
            status, moderator_note, created_at, moderated_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            item["title"],
            item.get("title_mk", ""),
            item["village"],
            item.get("village_mk", ""),
            item["region"],
            item["lat"],
            item["lng"],
            item["era"],
            item.get("era_mk", ""),
            item["category"],
            item["description"],
            item.get("description_mk", ""),
            item["past_note"],
            item.get("past_note_mk", ""),
            item["contributor_name"],
            item.get("contributor_name_mk", ""),
            item["status"],
            "",
            now,
            now if item["status"] == "approved" else None,
        ),
    )
    entry_id = int(cur.lastrowid)
    for m in item.get("media", []):
        conn.execute(
            """
            INSERT INTO media_items (
                entry_id, media_type, url, caption, caption_mk,
                original_name, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                entry_id,
                m["media_type"],
                m["url"],
                m.get("caption", ""),
                m.get("caption_mk", ""),
                Path(m["url"]).name,
                now,
            ),
        )
    return entry_id


def init_db(db_path: Path, seed: bool = True) -> None:
    """Initialize SQLite schema and optionally seed initial Macedonian heritage entries."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with _db_conn(db_path) as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                title_mk TEXT NOT NULL DEFAULT '',
                village TEXT NOT NULL,
                village_mk TEXT NOT NULL DEFAULT '',
                region TEXT NOT NULL,
                lat REAL NOT NULL,
                lng REAL NOT NULL,
                era TEXT NOT NULL DEFAULT '',
                era_mk TEXT NOT NULL DEFAULT '',
                category TEXT NOT NULL DEFAULT 'other',
                description TEXT NOT NULL,
                description_mk TEXT NOT NULL DEFAULT '',
                past_note TEXT NOT NULL DEFAULT '',
                past_note_mk TEXT NOT NULL DEFAULT '',
                contributor_name TEXT NOT NULL DEFAULT 'Anonymous',
                contributor_name_mk TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL DEFAULT 'pending',
                moderator_note TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL,
                moderated_at TEXT
            );

            CREATE TABLE IF NOT EXISTS contributions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                entry_id INTEGER NOT NULL,
                contributor_name TEXT NOT NULL DEFAULT 'Community Contributor',
                contributor_name_mk TEXT NOT NULL DEFAULT '',
                era TEXT NOT NULL DEFAULT '',
                era_mk TEXT NOT NULL DEFAULT '',
                note TEXT NOT NULL DEFAULT '',
                note_mk TEXT NOT NULL DEFAULT '',
                past_note TEXT NOT NULL DEFAULT '',
                past_note_mk TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL DEFAULT 'pending',
                moderator_note TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL,
                moderated_at TEXT,
                FOREIGN KEY (entry_id) REFERENCES entries(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS media_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                entry_id INTEGER NOT NULL,
                contribution_id INTEGER,
                media_type TEXT NOT NULL,
                url TEXT NOT NULL,
                caption TEXT NOT NULL DEFAULT '',
                caption_mk TEXT NOT NULL DEFAULT '',
                original_name TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL,
                FOREIGN KEY (entry_id) REFERENCES entries(id) ON DELETE CASCADE,
                FOREIGN KEY (contribution_id) REFERENCES contributions(id) ON DELETE CASCADE
            );
            """
        )

        _ensure_columns(
            conn,
            "entries",
            {
                "title_mk": "TEXT NOT NULL DEFAULT ''",
                "village_mk": "TEXT NOT NULL DEFAULT ''",
                "era_mk": "TEXT NOT NULL DEFAULT ''",
                "description_mk": "TEXT NOT NULL DEFAULT ''",
                "past_note_mk": "TEXT NOT NULL DEFAULT ''",
                "contributor_name_mk": "TEXT NOT NULL DEFAULT ''",
            },
        )
        _ensure_columns(
            conn,
            "media_items",
            {
                "caption_mk": "TEXT NOT NULL DEFAULT ''",
                "contribution_id": "INTEGER",
            },
        )
        _ensure_columns(
            conn,
            "contributions",
            {
                "contributor_name_mk": "TEXT NOT NULL DEFAULT ''",
                "era_mk": "TEXT NOT NULL DEFAULT ''",
                "note_mk": "TEXT NOT NULL DEFAULT ''",
                "past_note_mk": "TEXT NOT NULL DEFAULT ''",
            },
        )

        if seed:
            now = utc_now_iso()
            existing_titles = {
                row["title"] for row in conn.execute("SELECT title FROM entries").fetchall()
            }
            for item in SEED_ENTRIES:
                if item["title"] not in existing_titles:
                    _insert_seed_entry(conn, item, now)
                    existing_titles.add(item["title"])

            # Backfill Macedonian translations for existing seeded entries
            for item in SEED_ENTRIES:
                conn.execute(
                    """
                    UPDATE entries
                    SET title_mk = COALESCE(NULLIF(title_mk, ''), ?),
                        village_mk = COALESCE(NULLIF(village_mk, ''), ?),
                        era_mk = COALESCE(NULLIF(era_mk, ''), ?),
                        description_mk = COALESCE(NULLIF(description_mk, ''), ?),
                        past_note_mk = COALESCE(NULLIF(past_note_mk, ''), ?),
                        contributor_name_mk = COALESCE(NULLIF(contributor_name_mk, ''), ?)
                    WHERE title = ?
                    """,
                    (
                        item.get("title_mk", ""),
                        item.get("village_mk", ""),
                        item.get("era_mk", ""),
                        item.get("description_mk", ""),
                        item.get("past_note_mk", ""),
                        item.get("contributor_name_mk", ""),
                        item["title"],
                    ),
                )
                for m in item.get("media", []):
                    conn.execute(
                        """
                        UPDATE media_items
                        SET caption_mk = COALESCE(NULLIF(caption_mk, ''), ?)
                        WHERE url = ? AND caption = ?
                        """,
                        (m.get("caption_mk", ""), m["url"], m.get("caption", "")),
                    )

        # Fill missing script counterparts for entries/additions created before
        # automatic transliteration was available. This is idempotent.
        backfill_bilingual_rows(conn, "entries", "id", ENTRY_BILINGUAL_FIELDS)
        backfill_bilingual_rows(
            conn, "contributions", "id", ADDITION_BILINGUAL_FIELDS
        )
        repair_bilingual_defaults(conn)
        conn.commit()


def fetch_entries(
    db_path: Path,
    status: str = "approved",
    region: str = "",
    category: str = "",
    query_text: str = "",
) -> list[dict[str, Any]]:
    """Query heritage entries with optional filters and attach their media items."""
    with _db_conn(db_path) as conn:
        clauses = []
        params: list[Any] = []

        if status and status != "all":
            clauses.append("status = ?")
            params.append(status)
        if region and region != "all":
            clauses.append("region = ?")
            params.append(region)
        if category and category != "all":
            clauses.append("category = ?")
            params.append(category)
        if query_text:
            like = f"%{query_text.strip()}%"
            clauses.append(
                "(title LIKE ? OR title_mk LIKE ? OR village LIKE ? OR village_mk LIKE ? "
                "OR description LIKE ? OR description_mk LIKE ? OR past_note LIKE ? "
                "OR past_note_mk LIKE ? OR contributor_name LIKE ? OR contributor_name_mk LIKE ? "
                "OR EXISTS (SELECT 1 FROM contributions c WHERE c.entry_id = entries.id "
                "AND c.status = 'approved' AND (c.note LIKE ? OR c.past_note LIKE ? OR c.contributor_name LIKE ?)))"
            )
            params.extend([like] * 13)

        where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        rows = conn.execute(
            f"SELECT * FROM entries {where_sql} ORDER BY created_at DESC, id DESC",
            params,
        ).fetchall()

        entry_ids = [row["id"] for row in rows]
        media_by_entry: dict[int, list[dict[str, Any]]] = {eid: [] for eid in entry_ids}
        additions_by_entry: dict[int, list[dict[str, Any]]] = {eid: [] for eid in entry_ids}
        if entry_ids:
            placeholders = ",".join("?" for _ in entry_ids)
            media_rows = conn.execute(
                f"SELECT * FROM media_items WHERE entry_id IN ({placeholders}) ORDER BY id ASC",
                entry_ids,
            ).fetchall()
            media_by_contrib: dict[int, list[dict[str, Any]]] = {}
            for m in media_rows:
                md = dict(m)
                if md.get("contribution_id") is None:
                    media_by_entry[md["entry_id"]].append(md)
                else:
                    media_by_contrib.setdefault(md["contribution_id"], []).append(md)

            contrib_rows = conn.execute(
                f"""
                SELECT * FROM contributions
                WHERE entry_id IN ({placeholders}) AND status = 'approved'
                ORDER BY created_at ASC, id ASC
                """,
                entry_ids,
            ).fetchall()
            for c in contrib_rows:
                cd = dict(c)
                cd["media"] = media_by_contrib.get(cd["id"], [])
                additions_by_entry[cd["entry_id"]].append(cd)

        results = []
        for row in rows:
            d = dict(row)
            d["media"] = media_by_entry.get(d["id"], [])
            d["additions"] = additions_by_entry.get(d["id"], [])
            results.append(d)
        return results


def fetch_entry_by_id(db_path: Path, entry_id: int) -> dict[str, Any] | None:
    with _db_conn(db_path) as conn:
        row = conn.execute("SELECT * FROM entries WHERE id = ?", (entry_id,)).fetchone()
        if not row:
            return None
        media_rows = conn.execute(
            "SELECT * FROM media_items WHERE entry_id = ? ORDER BY id ASC", (entry_id,)
        ).fetchall()
        top_media: list[dict[str, Any]] = []
        media_by_contrib: dict[int, list[dict[str, Any]]] = {}
        for m in media_rows:
            md = dict(m)
            if md.get("contribution_id") is None:
                top_media.append(md)
            else:
                media_by_contrib.setdefault(md["contribution_id"], []).append(md)

        contrib_rows = conn.execute(
            """
            SELECT * FROM contributions
            WHERE entry_id = ? AND status = 'approved'
            ORDER BY created_at ASC, id ASC
            """,
            (entry_id,),
        ).fetchall()
        additions = []
        for c in contrib_rows:
            cd = dict(c)
            cd["media"] = media_by_contrib.get(cd["id"], [])
            additions.append(cd)

        d = dict(row)
        d["media"] = top_media
        d["additions"] = additions
        return d


def create_entry(
    db_path: Path,
    payload: dict[str, Any],
    uploaded_media: list[dict[str, str]],
) -> dict[str, Any]:
    """Validate and insert a new heritage submission in 'pending' moderation state."""
    texts = bilingual_values(payload, ENTRY_BILINGUAL_FIELDS)
    title = texts["title"].strip()
    village = texts["village"].strip()
    region = str(payload.get("region", "")).strip()
    description = texts["description"].strip()
    if not title or not village or not region or not description:
        raise ValueError("Title, village, region, and description are required.")

    try:
        lat = float(payload["lat"])
        lng = float(payload["lng"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("Valid latitude and longitude coordinates are required.") from exc

    if not (40.5 <= lat <= 42.6 and 20.2 <= lng <= 23.2):
        raise ValueError("Coordinates must fall within Macedonia (lat 40.5–42.6, lng 20.2–23.2).")

    raw_era = str(payload.get("era", "") or "").strip()
    if raw_era:
        era, era_mk = bilingual_text(raw_era)
    else:
        era, era_mk = "Undated", "Недатирано"
    category = str(payload.get("category", "other")).strip() or "other"
    past_note = texts["past_note"].strip()
    raw_contributor = str(payload.get("contributor_name", "") or "").strip()
    if raw_contributor:
        contributor_name, contributor_name_mk = bilingual_text(raw_contributor)
    else:
        contributor_name, contributor_name_mk = "Community Contributor", "Член на заедницата"
    now = utc_now_iso()

    with _db_conn(db_path) as conn:
        cur = conn.execute(
            """
            INSERT INTO entries (
                title, title_mk, village, village_mk, region, lat, lng,
                era, era_mk, category, description, description_mk,
                past_note, past_note_mk, contributor_name, contributor_name_mk,
                status, moderator_note, created_at, moderated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'pending', '', ?, NULL)
            """,
            (
                title,
                texts["title_mk"].strip(),
                village,
                texts["village_mk"].strip(),
                region,
                lat,
                lng,
                era,
                era_mk,
                category,
                description,
                texts["description_mk"].strip(),
                past_note,
                texts["past_note_mk"].strip(),
                contributor_name,
                contributor_name_mk,
                now,
            ),
        )
        entry_id = cur.lastrowid
        for m in uploaded_media:
            caption, caption_mk = media_caption_values(m.get("caption", ""), m.get("caption_mk", ""))
            conn.execute(
                """
                INSERT INTO media_items (
                    entry_id, media_type, url, caption, caption_mk,
                    original_name, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    entry_id,
                    m["media_type"],
                    m["url"],
                    caption,
                    caption_mk,
                    m.get("original_name", ""),
                    now,
                ),
            )
        conn.commit()

    created = fetch_entry_by_id(db_path, int(entry_id))
    assert created is not None
    return created


def moderate_entry(
    db_path: Path, entry_id: int, action: str, moderator_note: str = ""
) -> dict[str, Any] | None:
    if action not in {"approve", "reject"}:
        raise ValueError("Action must be 'approve' or 'reject'.")
    new_status = "approved" if action == "approve" else "rejected"
    now = utc_now_iso()

    with _db_conn(db_path) as conn:
        cur = conn.execute(
            """
            UPDATE entries
            SET status = ?, moderator_note = ?, moderated_at = ?
            WHERE id = ?
            """,
            (new_status, moderator_note.strip(), now, entry_id),
        )
        conn.commit()
        if cur.rowcount == 0:
            return None
    return fetch_entry_by_id(db_path, entry_id)


def fetch_addition_by_id(db_path: Path, addition_id: int) -> dict[str, Any] | None:
    with _db_conn(db_path) as conn:
        row = conn.execute(
            """
            SELECT c.*, e.title AS entry_title, e.title_mk AS entry_title_mk,
                   e.village AS entry_village, e.village_mk AS entry_village_mk,
                   e.region AS entry_region
            FROM contributions c
            JOIN entries e ON e.id = c.entry_id
            WHERE c.id = ?
            """,
            (addition_id,),
        ).fetchone()
        if not row:
            return None
        media_rows = conn.execute(
            "SELECT * FROM media_items WHERE contribution_id = ? ORDER BY id ASC",
            (addition_id,),
        ).fetchall()
        d = dict(row)
        d["media"] = [dict(m) for m in media_rows]
        return d


def fetch_additions(db_path: Path, status: str = "pending") -> list[dict[str, Any]]:
    with _db_conn(db_path) as conn:
        clauses = []
        params: list[Any] = []
        if status and status != "all":
            clauses.append("c.status = ?")
            params.append(status)
        where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        rows = conn.execute(
            f"""
            SELECT c.*, e.title AS entry_title, e.title_mk AS entry_title_mk,
                   e.village AS entry_village, e.village_mk AS entry_village_mk,
                   e.region AS entry_region
            FROM contributions c
            JOIN entries e ON e.id = c.entry_id
            {where_sql}
            ORDER BY c.created_at DESC, c.id DESC
            """,
            params,
        ).fetchall()
        c_ids = [r["id"] for r in rows]
        media_by_c: dict[int, list[dict[str, Any]]] = {cid: [] for cid in c_ids}
        if c_ids:
            placeholders = ",".join("?" for _ in c_ids)
            media_rows = conn.execute(
                f"SELECT * FROM media_items WHERE contribution_id IN ({placeholders}) ORDER BY id ASC",
                c_ids,
            ).fetchall()
            for m in media_rows:
                media_by_c[m["contribution_id"]].append(dict(m))
        results = []
        for r in rows:
            d = dict(r)
            d["media"] = media_by_c.get(d["id"], [])
            results.append(d)
        return results


def create_addition(
    db_path: Path,
    entry_id: int,
    payload: dict[str, Any],
    uploaded_media: list[dict[str, str]],
) -> dict[str, Any]:
    """Attach additional community memory/media to an existing pin in 'pending' state."""
    texts = bilingual_values(payload, ADDITION_BILINGUAL_FIELDS)
    note = texts["note"].strip()
    past_note = texts["past_note"].strip()
    if not note and not past_note and not uploaded_media:
        raise ValueError("Please add a note or attach at least one photo, audio, or video.")

    raw_era = str(payload.get("era", "") or "").strip()
    era, era_mk = bilingual_text(raw_era) if raw_era else ("", "")
    raw_contributor = str(payload.get("contributor_name", "") or "").strip()
    if raw_contributor:
        contributor_name, contributor_name_mk = bilingual_text(raw_contributor)
    else:
        contributor_name, contributor_name_mk = "Community Contributor", "Член на заедницата"
    now = utc_now_iso()

    with _db_conn(db_path) as conn:
        parent = conn.execute("SELECT id FROM entries WHERE id = ?", (entry_id,)).fetchone()
        if not parent:
            raise LookupError("Pin entry not found.")

        cur = conn.execute(
            """
            INSERT INTO contributions (
                entry_id, contributor_name, contributor_name_mk, era, era_mk,
                note, note_mk, past_note, past_note_mk,
                status, moderator_note, created_at, moderated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'pending', '', ?, NULL)
            """,
            (
                entry_id,
                contributor_name,
                contributor_name_mk,
                era,
                era_mk,
                note,
                texts["note_mk"].strip(),
                past_note,
                texts["past_note_mk"].strip(),
                now,
            ),
        )
        contrib_id = cur.lastrowid
        for m in uploaded_media:
            caption, caption_mk = media_caption_values(m.get("caption", ""), m.get("caption_mk", ""))
            conn.execute(
                """
                INSERT INTO media_items (
                    entry_id, contribution_id, media_type, url, caption, caption_mk,
                    original_name, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    entry_id,
                    contrib_id,
                    m["media_type"],
                    m["url"],
                    caption,
                    caption_mk,
                    m.get("original_name", ""),
                    now,
                ),
            )
    created = fetch_addition_by_id(db_path, int(contrib_id))
    assert created is not None
    return created


def moderate_addition(
    db_path: Path, addition_id: int, action: str, moderator_note: str = ""
) -> dict[str, Any] | None:
    if action not in {"approve", "reject"}:
        raise ValueError("Action must be 'approve' or 'reject'.")
    new_status = "approved" if action == "approve" else "rejected"
    now = utc_now_iso()
    with _db_conn(db_path) as conn:
        cur = conn.execute(
            """
            UPDATE contributions
            SET status = ?, moderator_note = ?, moderated_at = ?
            WHERE id = ?
            """,
            (new_status, moderator_note.strip(), now, addition_id),
        )
        if cur.rowcount == 0:
            return None
    return fetch_addition_by_id(db_path, addition_id)


def fetch_stats(db_path: Path) -> dict[str, Any]:
    with _db_conn(db_path) as conn:
        status_rows = conn.execute(
            "SELECT status, COUNT(*) AS cnt FROM entries GROUP BY status"
        ).fetchall()
        counts = {"approved": 0, "pending": 0, "rejected": 0}
        for row in status_rows:
            counts[row["status"]] = row["cnt"]

        add_rows = conn.execute(
            "SELECT status, COUNT(*) AS cnt FROM contributions GROUP BY status"
        ).fetchall()
        add_counts = {"approved": 0, "pending": 0, "rejected": 0}
        for row in add_rows:
            add_counts[row["status"]] = row["cnt"]

        counts["pending_entries"] = counts["pending"]
        counts["pending_additions"] = add_counts["pending"]
        counts["pending"] = counts["pending_entries"] + counts["pending_additions"]

        region_rows = conn.execute(
            "SELECT region, COUNT(*) AS cnt FROM entries WHERE status = 'approved' GROUP BY region"
        ).fetchall()
        by_region = {row["region"]: row["cnt"] for row in region_rows}
        return {"counts": counts, "addition_counts": add_counts, "by_region": by_region}


def _extract_boundary(content_type: str) -> bytes:
    match = re.search(r'boundary=(?:"([^"]+)"|([^;\s]+))', content_type, re.IGNORECASE)
    if not match:
        raise ValueError("Missing multipart boundary in Content-Type.")
    boundary = match.group(1) or match.group(2)
    return boundary.encode("latin-1")


def _parse_content_disposition(header_value: str) -> tuple[str | None, str | None]:
    name_match = re.search(r'name="([^"]*)"', header_value)
    field_name = name_match.group(1) if name_match else None

    filename: str | None = None
    ext_fn_match = re.search(r"filename\*=(?:utf-8|UTF-8)''([^;\r\n]+)", header_value)
    if ext_fn_match:
        filename = unquote(ext_fn_match.group(1))
    else:
        fn_match = re.search(r'filename="([^"]*)"', header_value)
        if fn_match:
            filename = fn_match.group(1)
    return field_name, filename


def parse_multipart_body(
    content_type: str, body: bytes, uploads_dir: Path
) -> tuple[dict[str, str], list[dict[str, str]]]:
    """Parse multipart/form-data fields and save uploaded media files binary-safely."""
    boundary = _extract_boundary(content_type)
    delimiter = b"--" + boundary
    if delimiter not in body:
        raise ValueError("Invalid multipart/form-data payload.")

    fields: dict[str, str] = {}
    saved_media: list[dict[str, str]] = []
    uploads_dir.mkdir(parents=True, exist_ok=True)

    segments = body.split(delimiter)
    for segment in segments[1:]:
        if segment.startswith(b"--"):
            break
        if segment.startswith(b"\r\n"):
            segment = segment[2:]
        elif segment.startswith(b"\n"):
            segment = segment[1:]

        if segment.endswith(b"\r\n"):
            segment = segment[:-2]
        elif segment.endswith(b"\n"):
            segment = segment[:-1]

        sep_idx = segment.find(b"\r\n\r\n")
        sep_len = 4
        if sep_idx == -1:
            sep_idx = segment.find(b"\n\n")
            sep_len = 2
        if sep_idx == -1:
            continue

        raw_headers = segment[:sep_idx].decode("utf-8", errors="replace")
        payload_bytes = segment[sep_idx + sep_len :]

        disposition = ""
        for line in raw_headers.splitlines():
            if line.lower().startswith("content-disposition:"):
                disposition = line.split(":", 1)[1].strip()
                break

        field_name, filename = _parse_content_disposition(disposition)
        if not field_name:
            continue

        if filename:
            clean_name = Path(filename).name
            ext = Path(clean_name).suffix.lower()
            media_type = ALLOWED_MEDIA_EXTENSIONS.get(ext)
            if not media_type:
                raise ValueError(
                    f"Unsupported file format '{ext}'. Allowed: images, audio, and video."
                )
            if len(payload_bytes) == 0:
                continue

            unique_name = f"{uuid.uuid4().hex[:12]}{ext}"
            target_path = uploads_dir / unique_name
            target_path.write_bytes(payload_bytes)
            saved_media.append(
                {
                    "media_type": media_type,
                    "url": f"/uploads/{unique_name}",
                    "caption": clean_name,
                    "original_name": clean_name,
                }
            )
        else:
            fields[field_name] = payload_bytes.decode("utf-8", errors="replace")

    return fields, saved_media


def safe_resolve_under(base: Path, rel_path: str) -> Path | None:
    """Resolve a URL relative path strictly inside `base`, returning None on traversal."""
    clean = unquote(rel_path).lstrip("/")
    candidate = (base / clean).resolve()
    try:
        candidate.relative_to(base.resolve())
    except ValueError:
        return None
    if not candidate.is_file():
        return None
    return candidate


class AmanetHandler(BaseHTTPRequestHandler):
    """HTTP request handler for Amanet API and static/media assets."""

    server_version = "AmanetPrototype/0.1"

    @property
    def db_path(self) -> Path:
        return self.server.db_path  # type: ignore[attr-defined]

    @property
    def uploads_dir(self) -> Path:
        return self.server.uploads_dir  # type: ignore[attr-defined]

    @property
    def static_dir(self) -> Path:
        return self.server.static_dir  # type: ignore[attr-defined]

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        # Keep console logs readable without overly noisy tracebacks
        super().log_message(format, *args)

    def _send_json(self, status: int, data: Any) -> None:
        encoded = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(encoded)

    def _serve_file(self, file_path: Path) -> None:
        mime_type, _ = mimetypes.guess_type(str(file_path))
        if not mime_type:
            mime_type = "application/octet-stream"
        if mime_type.startswith("text/") or mime_type in {
            "application/javascript",
            "application/json",
            "image/svg+xml",
        }:
            content_type = f"{mime_type}; charset=utf-8" if "svg" not in mime_type else mime_type
        else:
            content_type = mime_type

        total_size = file_path.stat().st_size
        range_header = self.headers.get("Range")

        if range_header and range_header.startswith("bytes="):
            match = re.match(r"bytes=(\d+)-(\d*)", range_header)
            if match:
                start = int(match.group(1))
                end = int(match.group(2)) if match.group(2) else total_size - 1
                end = min(end, total_size - 1)
                if start <= end < total_size:
                    length = end - start + 1
                    self.send_response(HTTPStatus.PARTIAL_CONTENT)
                    self.send_header("Content-Type", content_type)
                    self.send_header("Content-Range", f"bytes {start}-{end}/{total_size}")
                    self.send_header("Content-Length", str(length))
                    self.send_header("Accept-Ranges", "bytes")
                    self.end_headers()
                    with file_path.open("rb") as fh:
                        fh.seek(start)
                        self.wfile.write(fh.read(length))
                    return

        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(total_size))
        self.send_header("Accept-Ranges", "bytes")
        self.end_headers()
        with file_path.open("rb") as fh:
            while chunk := fh.read(64 * 1024):
                self.wfile.write(chunk)

    def _read_body(self) -> bytes:
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            raise ValueError("Invalid Content-Length header.")
        if length < 0 or length > MAX_UPLOAD_BYTES:
            raise ValueError("Payload exceeds maximum allowed size (60 MB).")
        remaining = length
        chunks: list[bytes] = []
        while remaining > 0:
            chunk = self.rfile.read(min(remaining, 1024 * 1024))
            if not chunk:
                raise ValueError("Incomplete request body received.")
            chunks.append(chunk)
            remaining -= len(chunk)
        return b"".join(chunks)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/" or path == "/index.html":
            index_file = self.static_dir / "index.html"
            if index_file.is_file():
                self._serve_file(index_file)
            else:
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "index.html not found"})
            return

        if path.startswith("/static/"):
            rel = path[len("/static/") :]
            target = safe_resolve_under(self.static_dir, rel)
            if target:
                self._serve_file(target)
            else:
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "Static asset not found"})
            return

        if path.startswith("/uploads/"):
            rel = path[len("/uploads/") :]
            target = safe_resolve_under(self.uploads_dir, rel)
            if target:
                self._serve_file(target)
            else:
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "Uploaded file not found"})
            return

        if path == "/api/health":
            self._send_json(HTTPStatus.OK, {"status": "ok"})
            return

        if path == "/api/stats":
            self._send_json(HTTPStatus.OK, fetch_stats(self.db_path))
            return

        if path == "/api/entries":
            qs = parse_qs(parsed.query)
            status = qs.get("status", ["approved"])[0]
            region = qs.get("region", ["all"])[0]
            category = qs.get("category", ["all"])[0]
            query_text = qs.get("q", [""])[0]
            entries = fetch_entries(
                self.db_path,
                status=status,
                region=region,
                category=category,
                query_text=query_text,
            )
            self._send_json(HTTPStatus.OK, {"entries": entries})
            return

        match = re.fullmatch(r"/api/entries/(\d+)", path)
        if match:
            entry = fetch_entry_by_id(self.db_path, int(match.group(1)))
            if not entry:
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "Entry not found"})
            else:
                self._send_json(HTTPStatus.OK, {"entry": entry})
            return

        if path == "/api/additions":
            qs = parse_qs(parsed.query)
            status = qs.get("status", ["pending"])[0]
            self._send_json(HTTPStatus.OK, {"additions": fetch_additions(self.db_path, status)})
            return

        self._send_json(HTTPStatus.NOT_FOUND, {"error": "Endpoint not found"})

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/api/entries":
            try:
                body = self._read_body()
                content_type = self.headers.get("Content-Type", "")
                if "multipart/form-data" in content_type:
                    fields, saved_media = parse_multipart_body(
                        content_type, body, self.uploads_dir
                    )
                    payload: dict[str, Any] = fields
                elif "application/json" in content_type:
                    payload = json.loads(body.decode("utf-8"))
                    saved_media = payload.get("media", [])
                else:
                    raise ValueError("Use multipart/form-data or application/json.")

                created = create_entry(self.db_path, payload, saved_media)
                self._send_json(HTTPStatus.CREATED, {"entry": created})
            except (ValueError, json.JSONDecodeError) as exc:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
            except Exception as exc:
                traceback.print_exc()
                self._send_json(
                    HTTPStatus.INTERNAL_SERVER_ERROR,
                    {"error": f"Server error while saving submission: {exc}"},
                )
            return

        mod_match = re.fullmatch(r"/api/entries/(\d+)/moderate", path)
        if mod_match:
            try:
                body = self._read_body()
                data = json.loads(body.decode("utf-8"))
                action = str(data.get("action", "")).strip()
                note = str(data.get("moderator_note", ""))
                updated = moderate_entry(self.db_path, int(mod_match.group(1)), action, note)
                if not updated:
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "Entry not found"})
                    return
                self._send_json(HTTPStatus.OK, {"entry": updated})
            except (ValueError, json.JSONDecodeError) as exc:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
            except Exception as exc:
                traceback.print_exc()
                self._send_json(
                    HTTPStatus.INTERNAL_SERVER_ERROR,
                    {"error": f"Server error while moderating entry: {exc}"},
                )
            return

        add_match = re.fullmatch(r"/api/entries/(\d+)/additions", path)
        if add_match:
            try:
                body = self._read_body()
                content_type = self.headers.get("Content-Type", "")
                if "multipart/form-data" in content_type:
                    fields, saved_media = parse_multipart_body(
                        content_type, body, self.uploads_dir
                    )
                    payload = fields
                elif "application/json" in content_type:
                    payload = json.loads(body.decode("utf-8"))
                    saved_media = payload.get("media", [])
                else:
                    raise ValueError("Use multipart/form-data or application/json.")

                created_add = create_addition(
                    self.db_path, int(add_match.group(1)), payload, saved_media
                )
                self._send_json(HTTPStatus.CREATED, {"addition": created_add})
            except LookupError as exc:
                self._send_json(HTTPStatus.NOT_FOUND, {"error": str(exc)})
            except (ValueError, json.JSONDecodeError) as exc:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
            except Exception as exc:
                traceback.print_exc()
                self._send_json(
                    HTTPStatus.INTERNAL_SERVER_ERROR,
                    {"error": f"Server error while saving addition: {exc}"},
                )
            return

        mod_add_match = re.fullmatch(r"/api/additions/(\d+)/moderate", path)
        if mod_add_match:
            try:
                body = self._read_body()
                data = json.loads(body.decode("utf-8"))
                action = str(data.get("action", "")).strip()
                note = str(data.get("moderator_note", ""))
                updated_add = moderate_addition(
                    self.db_path, int(mod_add_match.group(1)), action, note
                )
                if not updated_add:
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "Addition not found"})
                    return
                self._send_json(HTTPStatus.OK, {"addition": updated_add})
            except (ValueError, json.JSONDecodeError) as exc:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
            except Exception as exc:
                traceback.print_exc()
                self._send_json(
                    HTTPStatus.INTERNAL_SERVER_ERROR,
                    {"error": f"Server error while moderating addition: {exc}"},
                )
            return

        self._send_json(HTTPStatus.NOT_FOUND, {"error": "Endpoint not found"})


def create_server(
    host: str = "127.0.0.1",
    port: int = 8000,
    db_path: Path = DEFAULT_DB_PATH,
    uploads_dir: Path = UPLOADS_DIR,
    static_dir: Path = STATIC_DIR,
    seed: bool = True,
) -> ThreadingHTTPServer:
    init_db(db_path, seed=seed)
    uploads_dir.mkdir(parents=True, exist_ok=True)
    server = ThreadingHTTPServer((host, port), AmanetHandler)
    server.db_path = db_path  # type: ignore[attr-defined]
    server.uploads_dir = uploads_dir  # type: ignore[attr-defined]
    server.static_dir = static_dir  # type: ignore[attr-defined]
    return server


def main() -> None:
    port = int(os.environ.get("PORT", "8000"))
    host = os.environ.get("HOST", "127.0.0.1")
    srv = create_server(host=host, port=port)
    print(f"Amanet Cultural Heritage Map running at http://{host}:{port}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down Amanet server...")
    finally:
        srv.server_close()


if __name__ == "__main__":
    main()
