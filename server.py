"""Amanet — Cultural Heritage Map of Macedonia local prototype server."""

from __future__ import annotations

import hashlib
import json
import math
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

from ai import (
    AIService,
    AIServiceError,
    EMBEDDING_MODEL,
    cosine,
    narration_script,
    reconstruction_prompt,
)

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
DATA_DIR = BASE_DIR / "data"
UPLOADS_DIR = BASE_DIR / "uploads"
DEFAULT_DB_PATH = DATA_DIR / "amanet.db"
AI_CACHE_DIR = DATA_DIR / "ai-cache"


def _load_dotenv(path: Path) -> None:
    """Load a simple KEY=VALUE .env file without overriding real env vars."""
    if not path.is_file():
        return
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export ") :]
        key, sep, value = line.partition("=")
        if not sep:
            continue
        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] in {'"', "'"} and value[-1] == value[0]:
            value = value[1:-1]
        else:
            value = re.split(r"\s+#", value, 1)[0].strip()
        if key and key not in os.environ:
            os.environ[key] = value


_load_dotenv(BASE_DIR / ".env")

MAX_UPLOAD_BYTES = 60 * 1024 * 1024  # 60 MB per submission
MAX_AI_MEDIA_BYTES = 24 * 1024 * 1024  # gateway-friendly limit for ASR/OCR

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
    ".flac": "audio",
    ".opus": "audio",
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
                era TEXT NOT NULL DEFAULT '',
                note TEXT NOT NULL DEFAULT '',
                past_note TEXT NOT NULL DEFAULT '',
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

            CREATE TABLE IF NOT EXISTS entry_embeddings (
                entry_id INTEGER PRIMARY KEY,
                model TEXT NOT NULL,
                source_hash TEXT NOT NULL,
                vector TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                FOREIGN KEY (entry_id) REFERENCES entries(id) ON DELETE CASCADE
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
                "text_content": "TEXT NOT NULL DEFAULT ''",
            },
        )

        if seed:
            count = conn.execute("SELECT COUNT(*) FROM entries").fetchone()[0]
            if count == 0:
                now = utc_now_iso()
                for item in SEED_ENTRIES:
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
                    entry_id = cur.lastrowid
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
            else:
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
                "OR EXISTS (SELECT 1 FROM media_items m2 WHERE m2.entry_id = entries.id "
                "AND (m2.text_content LIKE ? OR m2.caption LIKE ?)) "
                "OR EXISTS (SELECT 1 FROM contributions c WHERE c.entry_id = entries.id "
                "AND c.status = 'approved' AND (c.note LIKE ? OR c.past_note LIKE ? OR c.contributor_name LIKE ?)))"
            )
            params.extend([like] * 15)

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


def _is_truthy(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    return str(value or "").strip().lower() in {"1", "true", "yes", "on"}


def save_submission_files(db_path: Path, entry_id: int) -> Path | None:
    """Persist an entry (and its media transcripts) as readable files under <db_dir>/submissions."""
    entry = fetch_entry_by_id(db_path, entry_id)
    if not entry:
        return None
    submissions_dir = db_path.parent / "submissions"
    submissions_dir.mkdir(parents=True, exist_ok=True)
    entry_file = submissions_dir / f"entry-{entry_id}.json"
    entry_file.write_text(json.dumps(entry, ensure_ascii=False, indent=2), encoding="utf-8")

    transcript_sections: list[str] = []
    for media in entry.get("media") or []:
        text = str(media.get("text_content") or "").strip()
        if text:
            name = media.get("original_name") or Path(str(media.get("url") or "")).name or "media"
            transcript_sections.append(f"[{media.get('media_type', 'media')}: {name}]\n{text}")
    for addition in entry.get("additions") or []:
        for media in addition.get("media") or []:
            text = str(media.get("text_content") or "").strip()
            if text:
                name = media.get("original_name") or Path(str(media.get("url") or "")).name or "media"
                transcript_sections.append(
                    f"[addition #{addition.get('id')} {media.get('media_type', 'media')}: {name}]\n{text}"
                )

    transcript_file = submissions_dir / f"entry-{entry_id}-transcript.txt"
    if transcript_sections:
        transcript_file.write_text("\n\n".join(transcript_sections) + "\n", encoding="utf-8")

    all_entries = fetch_entries(db_path, status="all")
    (submissions_dir / "all_entries.json").write_text(
        json.dumps(all_entries, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return entry_file


def create_entry(
    db_path: Path,
    payload: dict[str, Any],
    uploaded_media: list[dict[str, str]],
) -> dict[str, Any]:
    """Validate and insert a new heritage submission (pending by default, or approved if publish_now)."""
    title = str(payload.get("title", "")).strip()
    village = str(payload.get("village", "")).strip()
    region = str(payload.get("region", "")).strip()
    description = str(payload.get("description", "")).strip()
    if not title or not village or not region or not description:
        raise ValueError("Title, village, region, and description are required.")

    try:
        lat = float(payload["lat"])
        lng = float(payload["lng"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("Valid latitude and longitude coordinates are required.") from exc

    if not (40.5 <= lat <= 42.6 and 20.2 <= lng <= 23.2):
        raise ValueError("Coordinates must fall within Macedonia (lat 40.5–42.6, lng 20.2–23.2).")

    era = str(payload.get("era", "")).strip() or "Undated"
    category = str(payload.get("category", "other")).strip() or "other"
    past_note = str(payload.get("past_note", "")).strip()
    contributor_name = str(payload.get("contributor_name", "")).strip() or "Community Contributor"
    title_mk = str(payload.get("title_mk", "")).strip()
    village_mk = str(payload.get("village_mk", "")).strip()
    era_mk = str(payload.get("era_mk", "")).strip()
    description_mk = str(payload.get("description_mk", "")).strip()
    past_note_mk = str(payload.get("past_note_mk", "")).strip()
    publish_now = _is_truthy(payload.get("publish_now"))
    entry_status = "approved" if publish_now else "pending"
    moderated_at = utc_now_iso() if publish_now else None
    now = moderated_at or utc_now_iso()

    with _db_conn(db_path) as conn:
        cur = conn.execute(
            """
            INSERT INTO entries (
                title, title_mk, village, village_mk, region, lat, lng,
                era, era_mk, category, description, description_mk,
                past_note, past_note_mk, contributor_name, status,
                moderator_note, created_at, moderated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, '', ?, ?)
            """,
            (
                title,
                title_mk,
                village,
                village_mk,
                region,
                lat,
                lng,
                era,
                era_mk,
                category,
                description,
                description_mk,
                past_note,
                past_note_mk,
                contributor_name,
                entry_status,
                now,
                moderated_at,
            ),
        )
        entry_id = cur.lastrowid
        for m in uploaded_media:
            conn.execute(
                """
                INSERT INTO media_items (
                    entry_id, media_type, url, caption, original_name, created_at
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    entry_id,
                    m["media_type"],
                    m["url"],
                    m.get("caption", ""),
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
    save_submission_files(db_path, entry_id)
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
    note = str(payload.get("note", "")).strip()
    past_note = str(payload.get("past_note", "")).strip()
    if not note and not past_note and not uploaded_media:
        raise ValueError("Please add a note or attach at least one photo, audio, or video.")

    era = str(payload.get("era", "")).strip()
    contributor_name = str(payload.get("contributor_name", "")).strip() or "Community Contributor"
    publish_now = _is_truthy(payload.get("publish_now"))
    contrib_status = "approved" if publish_now else "pending"
    moderated_at = utc_now_iso() if publish_now else None
    now = moderated_at or utc_now_iso()

    with _db_conn(db_path) as conn:
        parent = conn.execute("SELECT id FROM entries WHERE id = ?", (entry_id,)).fetchone()
        if not parent:
            raise LookupError("Pin entry not found.")

        cur = conn.execute(
            """
            INSERT INTO contributions (
                entry_id, contributor_name, era, note, past_note,
                status, moderator_note, created_at, moderated_at
            ) VALUES (?, ?, ?, ?, ?, ?, '', ?, ?)
            """,
            (entry_id, contributor_name, era, note, past_note, contrib_status, now, moderated_at),
        )
        contrib_id = cur.lastrowid
        for m in uploaded_media:
            conn.execute(
                """
                INSERT INTO media_items (
                    entry_id, contribution_id, media_type, url, caption, original_name, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    entry_id,
                    contrib_id,
                    m["media_type"],
                    m["url"],
                    m.get("caption", ""),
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
    updated = fetch_addition_by_id(db_path, addition_id)
    if updated:
        save_submission_files(db_path, int(updated["entry_id"]))
    return updated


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


def update_entry_translations(
    db_path: Path, entry_id: int, values: dict[str, Any]
) -> dict[str, Any] | None:
    """Store AI-filled bilingual fields without overwriting community text."""
    allowed = (
        "title",
        "village",
        "era",
        "description",
        "past_note",
        "title_mk",
        "village_mk",
        "era_mk",
        "description_mk",
        "past_note_mk",
    )
    assignments = []
    params: list[Any] = []
    for column in allowed:
        if column not in values:
            continue
        assignments.append(
            f"{column} = CASE WHEN TRIM({column}) = '' THEN ? ELSE {column} END"
        )
        params.append(str(values.get(column, "") or "").strip())
    if not assignments:
        return fetch_entry_by_id(db_path, entry_id)
    params.append(entry_id)
    with _db_conn(db_path) as conn:
        cur = conn.execute(
            f"UPDATE entries SET {', '.join(assignments)} WHERE id = ?", params
        )
        if cur.rowcount == 0:
            return None
    save_submission_files(db_path, entry_id)
    return fetch_entry_by_id(db_path, entry_id)


_ENTRY_TEXT_FIELDS = ("title", "village", "era", "description", "past_note")
_CYRILLIC_RE = re.compile(r"[\u0400-\u04FF]")


def _entry_mostly_cyrillic(entry: dict[str, Any]) -> bool:
    sample = " ".join(str(entry.get(f, "") or "") for f in _ENTRY_TEXT_FIELDS)
    letters = [ch for ch in sample if ch.isalpha()]
    if not letters:
        return False
    cyrillic = sum(1 for ch in letters if _CYRILLIC_RE.match(ch))
    return cyrillic / len(letters) > 0.5


def ai_enrich_entry(
    db_path: Path, ai: AIService, entry_id: int
) -> dict[str, Any] | None:
    """Use the LLM to complete an entry's missing language side."""
    entry = fetch_entry_by_id(db_path, entry_id)
    if not entry:
        return None
    has_mk = any(str(entry.get(f"{f}_mk", "") or "").strip() for f in _ENTRY_TEXT_FIELDS)
    if _entry_mostly_cyrillic(entry) and not has_mk:
        # The entry was typed in Macedonian into the English columns: treat the
        # existing text as `*_mk` and ask the model for the English side.
        swapped: dict[str, Any] = {field: "" for field in _ENTRY_TEXT_FIELDS}
        swapped.update(
            {f"{field}_mk": entry.get(field, "") for field in _ENTRY_TEXT_FIELDS}
        )
        values = ai.enrich_entry(swapped)
        for field in _ENTRY_TEXT_FIELDS:
            values.setdefault(f"{field}_mk", entry.get(field, ""))
    else:
        values = ai.enrich_entry(entry)
    updated = update_entry_translations(db_path, entry_id, values)
    if updated:
        save_submission_files(db_path, entry_id)
    return updated



def _embedding_source(entry: dict[str, Any]) -> str:
    parts = [
        entry.get("title", ""),
        entry.get("title_mk", ""),
        entry.get("village", ""),
        entry.get("village_mk", ""),
        entry.get("era", ""),
        entry.get("category", ""),
        entry.get("description", ""),
        entry.get("description_mk", ""),
        entry.get("past_note", ""),
        entry.get("past_note_mk", ""),
    ]
    for addition in entry.get("additions") or []:
        parts.append(addition.get("note", ""))
        parts.append(addition.get("past_note", ""))
        for media in addition.get("media") or []:
            parts.append(media.get("text_content", ""))
    for media in entry.get("media") or []:
        parts.append(media.get("text_content", ""))
    return "\n".join(str(p) for p in parts if p).strip()


def _normalize_flagged_names(raw: Any) -> set[str]:
    """Accept ['a.jpg'] / 'a.jpg,b.jpg' / JSON for the ocr_media form field."""
    if isinstance(raw, list):
        items = raw
    else:
        text = str(raw or "").strip()
        if not text:
            return set()
        if text.startswith("["):
            try:
                items = json.loads(text)
            except json.JSONDecodeError:
                items = text.split(",")
        else:
            items = text.split(",")
    return {
        Path(str(item).strip()).name.casefold()
        for item in items
        if str(item).strip()
    }


def _parse_pre_transcripts(raw: Any) -> dict[str, str]:
    """Parse optional {filename: transcript} JSON submitted by the UI after live transcription."""
    if isinstance(raw, dict):
        data = raw
    else:
        text = str(raw or "").strip()
        if not text:
            return {}
        try:
            parsed = json.loads(text)
        except json.JSONDecodeError:
            return {}
        if not isinstance(parsed, dict):
            return {}
        data = parsed
    cleaned: dict[str, str] = {}
    for k, v in data.items():
        name = Path(str(k).strip()).name.casefold()
        val = str(v or "").strip()
        if name and val:
            cleaned[name] = val
    return cleaned


def apply_media_ai(
    db_path: Path,
    uploads_dir: Path,
    ai: AIService,
    media_items: list[dict[str, Any]],
    *,
    ocr_names: set[str] | None = None,
    language: str = "mk",
    pre_transcripts: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Transcribe uploaded audio and OCR flagged images, storing the text on the media.

    Audio is always transcribed (oral-history workflow). Images are only sent to
    OCR when the contributor ticked "contains text", so ordinary photos never get
    hallucinated captions. Pre-transcribed texts provided by the UI are stored
    directly without re-calling the gateway.
    """
    summary: dict[str, Any] = {"transcribed": 0, "ocr": 0, "warnings": []}
    if not media_items:
        return summary
    ocr_names = ocr_names or set()
    pre_transcripts = pre_transcripts or {}

    pending_ai = False
    for media in media_items:
        url_name = Path(str(media.get("url") or "")).name
        original_name = Path(str(media.get("original_name") or url_name)).name
        kind = media.get("media_type")
        flagged = original_name.casefold() in ocr_names or url_name.casefold() in ocr_names
        if original_name.casefold() in pre_transcripts or url_name.casefold() in pre_transcripts:
            continue
        if kind == "audio" or (kind == "image" and flagged):
            pending_ai = True
            break

    if pending_ai and not ai.available:
        summary["warnings"].append(
            "AI is not configured, so no transcripts were generated for the uploads."
        )

    for media in media_items:
        url_name = Path(str(media.get("url") or "")).name
        original_name = Path(str(media.get("original_name") or url_name)).name
        source = uploads_dir / url_name
        if not url_name or not source.is_file():
            continue
        kind = media.get("media_type")
        flagged = original_name.casefold() in ocr_names or url_name.casefold() in ocr_names
        if kind == "audio":
            action = "transcribe"
        elif kind == "image" and flagged:
            action = "ocr"
        else:
            continue

        pre_text = (
            pre_transcripts.get(original_name.casefold())
            or pre_transcripts.get(url_name.casefold())
            or ""
        ).strip()
        if pre_text:
            with _db_conn(db_path) as conn:
                conn.execute(
                    "UPDATE media_items SET text_content = ? WHERE id = ?",
                    (pre_text, int(media["id"])),
                )
            media["text_content"] = pre_text
            if action == "transcribe":
                summary["transcribed"] += 1
            else:
                summary["ocr"] += 1
            continue

        if not ai.available:
            continue

        try:
            size = source.stat().st_size
            if size == 0:
                continue
            if size > MAX_AI_MEDIA_BYTES:
                summary["warnings"].append(
                    f"Skipped AI for {original_name}: "
                    f"{size / (1024 * 1024):.0f} MB is above the 24 MB AI limit."
                )
                continue
            payload = source.read_bytes()
            if action == "transcribe":
                result = ai.transcribe(payload, original_name, language=language)
                text = str(result.get("text", "")).strip()
                if text:
                    summary["transcribed"] += 1
            else:
                text = ai.ocr(payload, original_name).strip()
                if text:
                    summary["ocr"] += 1
            if not text:
                continue
            with _db_conn(db_path) as conn:
                conn.execute(
                    "UPDATE media_items SET text_content = ? WHERE id = ?",
                    (text, int(media["id"])),
                )
            media["text_content"] = text
        except AIServiceError as exc:
            summary["warnings"].append(f"{original_name}: {exc}")
        except OSError as exc:
            summary["warnings"].append(f"{original_name}: could not read the file ({exc}).")
    return summary



def semantic_search(
    db_path: Path,
    ai: AIService,
    query_text: str,
    *,
    region: str = "all",
    category: str = "all",
    limit: int = 12,
) -> list[dict[str, Any]]:
    """Rank approved entries against a free-text query using gateway embeddings."""
    entries = fetch_entries(
        db_path, status="approved", region=region, category=category
    )
    if not entries:
        return []
    query_text = query_text.strip()
    if not query_text:
        return entries[: max(1, limit)]

    sources = [_embedding_source(entry) or entry.get("title", "") for entry in entries]
    hashes = [hashlib.sha256(source.encode("utf-8")).hexdigest() for source in sources]

    with _db_conn(db_path) as conn:
        cached_rows = conn.execute(
            "SELECT entry_id, model, source_hash, vector FROM entry_embeddings"
        ).fetchall()
    cached = {row["entry_id"]: dict(row) for row in cached_rows}

    vectors: list[list[float] | None] = []
    missing_positions: list[int] = []
    missing_texts: list[str] = []
    for index, entry in enumerate(entries):
        row = cached.get(entry["id"])
        vector: list[float] | None = None
        if row and row["source_hash"] == hashes[index] and row["model"] == EMBEDDING_MODEL:
            try:
                vector = [float(x) for x in json.loads(row["vector"])]
            except (json.JSONDecodeError, TypeError, ValueError):
                vector = None
        vectors.append(vector)
        if vector is None:
            missing_positions.append(index)
            missing_texts.append(sources[index] or " ")

    if missing_texts:
        fresh = ai.embed(missing_texts)
        now = utc_now_iso()
        with _db_conn(db_path) as conn:
            for position, vector in zip(missing_positions, fresh):
                vectors[position] = vector
                conn.execute(
                    """
                    INSERT OR REPLACE INTO entry_embeddings
                        (entry_id, model, source_hash, vector, updated_at)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        entries[position]["id"],
                        EMBEDDING_MODEL,
                        hashes[position],
                        json.dumps(vector),
                        now,
                    ),
                )

    query_vector = ai.embed([query_text])[0]
    ranked: list[tuple[float, dict[str, Any]]] = []
    for entry, vector in zip(entries, vectors):
        if not vector:
            continue
        ranked.append((cosine(query_vector, vector), entry))
    ranked.sort(key=lambda pair: pair[0], reverse=True)

    results: list[dict[str, Any]] = []
    for score, entry in ranked[: max(1, limit)]:
        item = dict(entry)
        item["score"] = round(float(score), 4)
        results.append(item)
    return results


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


def iter_multipart_parts(
    content_type: str, body: bytes
) -> list[tuple[str, str | None, str, bytes]]:
    """Split a multipart body into (field, filename, part content-type, payload)."""
    boundary = _extract_boundary(content_type)
    delimiter = b"--" + boundary
    if delimiter not in body:
        raise ValueError("Invalid multipart/form-data payload.")

    parts: list[tuple[str, str | None, str, bytes]] = []
    for segment in body.split(delimiter)[1:]:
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
        part_type = ""
        for line in raw_headers.splitlines():
            lower = line.lower()
            if lower.startswith("content-disposition:"):
                disposition = line.split(":", 1)[1].strip()
            elif lower.startswith("content-type:"):
                part_type = line.split(":", 1)[1].strip()

        field_name, filename = _parse_content_disposition(disposition)
        if not field_name:
            continue
        parts.append((field_name, filename, part_type, payload_bytes))
    return parts


def _media_type_for(filename: str, declared_type: str) -> str | None:
    ext = Path(filename).suffix.lower()
    by_ext = ALLOWED_MEDIA_EXTENSIONS.get(ext)
    if not by_ext:
        return None
    declared = declared_type.lower()
    if declared.startswith("audio/"):
        return "audio"
    if declared.startswith("video/"):
        return "video"
    if declared.startswith("image/"):
        return "image"
    return by_ext


def parse_multipart_body(
    content_type: str, body: bytes, uploads_dir: Path
) -> tuple[dict[str, str], list[dict[str, str]]]:
    """Parse multipart/form-data fields and save uploaded media files binary-safely."""
    fields: dict[str, str] = {}
    saved_media: list[dict[str, str]] = []
    uploads_dir.mkdir(parents=True, exist_ok=True)

    for field_name, filename, part_type, payload_bytes in iter_multipart_parts(
        content_type, body
    ):
        if filename:
            clean_name = Path(filename).name
            ext = Path(clean_name).suffix.lower()
            media_type = _media_type_for(clean_name, part_type)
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


def parse_multipart_uploads(
    content_type: str, body: bytes
) -> tuple[dict[str, str], list[dict[str, Any]]]:
    """Parse multipart fields plus raw file parts (not saved to uploads/)."""
    fields: dict[str, str] = {}
    files: list[dict[str, Any]] = []
    for field_name, filename, part_type, payload_bytes in iter_multipart_parts(
        content_type, body
    ):
        if filename:
            files.append(
                {
                    "field": field_name,
                    "filename": Path(filename).name,
                    "content_type": part_type,
                    "payload": payload_bytes,
                    "size": len(payload_bytes),
                }
            )
        else:
            fields[field_name] = payload_bytes.decode("utf-8", errors="replace")
    return fields, files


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

    @property
    def ai(self) -> AIService:
        return self.server.ai  # type: ignore[attr-defined]

    @property
    def ai_cache_dir(self) -> Path:
        return self.server.ai_cache_dir  # type: ignore[attr-defined]

    def _send_ai_error(self, exc: Exception) -> None:
        status = (
            HTTPStatus.SERVICE_UNAVAILABLE
            if not self.ai.available
            else HTTPStatus.BAD_GATEWAY
        )
        self._send_json(status, {"error": str(exc)})

    def _require_ai_ready(self) -> None:
        if not self.ai.available:
            raise AIServiceError(
                self.ai.status().get("error") or "AI features are not configured."
            )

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

        if path.startswith("/ai-cache/"):
            rel = path[len("/ai-cache/") :]
            target = safe_resolve_under(self.ai_cache_dir, rel)
            if target:
                self._serve_file(target)
            else:
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "AI asset not found"})
            return

        if path == "/api/health":
            self._send_json(HTTPStatus.OK, {"status": "ok"})
            return

        if path == "/api/ai/status":
            status = self.ai.status()
            status["features"] = {
                "transcribe": status["available"],
                "ocr": status["available"],
                "draft": status["available"],
                "narration": status["available"],
                "reconstruction": status["available"],
                "semantic_search": status["available"],
                "translate": status["available"],
            }
            self._send_json(HTTPStatus.OK, status)
            return

        if path == "/api/search":
            qs = parse_qs(parsed.query)
            query_text = qs.get("q", [""])[0]
            region = qs.get("region", ["all"])[0]
            category = qs.get("category", ["all"])[0]
            try:
                limit = max(1, min(50, int(qs.get("limit", ["12"])[0])))
            except ValueError:
                limit = 12
            try:
                self._require_ai_ready()
                results = semantic_search(
                    self.db_path,
                    self.ai,
                    query_text,
                    region=region,
                    category=category,
                    limit=limit,
                )
                self._send_json(
                    HTTPStatus.OK,
                    {"mode": "semantic", "query": query_text, "entries": results},
                )
            except AIServiceError as exc:
                self._send_ai_error(exc)
            except Exception as exc:  # pragma: no cover - defensive
                traceback.print_exc()
                self._send_json(
                    HTTPStatus.INTERNAL_SERVER_ERROR,
                    {"error": f"Semantic search failed: {exc}"},
                )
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

        if path == "/api/ai/transcribe":
            try:
                self._require_ai_ready()
                body = self._read_body()
                content_type = self.headers.get("Content-Type", "")
                if "multipart/form-data" not in content_type:
                    raise ValueError("Upload an audio file as multipart/form-data.")
                fields, files = parse_multipart_uploads(content_type, body)
                if not files:
                    raise ValueError("No audio file was uploaded.")
                part = files[0]
                media_type = _media_type_for(part["filename"], part["content_type"])
                if not media_type:
                    ct = (part["content_type"] or "").lower()
                    if ct.startswith("audio/"):
                        media_type = "audio"
                    elif ct.startswith("video/"):
                        media_type = "video"
                if media_type not in {"audio", "video"}:
                    raise ValueError("Please upload an audio recording (MP3, WAV, OGG, M4A, WEBM, FLAC).")
                language = (fields.get("language") or "mk").strip() or "mk"
                result = self.ai.transcribe(
                    part["payload"], part["filename"], language=language
                )
                self._send_json(HTTPStatus.OK, result)
            except (ValueError, AIServiceError) as exc:
                status = (
                    HTTPStatus.SERVICE_UNAVAILABLE
                    if isinstance(exc, AIServiceError) and not self.ai.available
                    else HTTPStatus.BAD_REQUEST
                )
                if isinstance(exc, AIServiceError) and self.ai.available:
                    status = HTTPStatus.BAD_GATEWAY
                self._send_json(status, {"error": str(exc)})
            except Exception as exc:  # pragma: no cover - defensive
                traceback.print_exc()
                self._send_json(
                    HTTPStatus.INTERNAL_SERVER_ERROR,
                    {"error": f"Transcription failed: {exc}"},
                )
            return

        if path == "/api/ai/ocr":
            try:
                self._require_ai_ready()
                body = self._read_body()
                content_type = self.headers.get("Content-Type", "")
                if "multipart/form-data" not in content_type:
                    raise ValueError("Upload an image as multipart/form-data.")
                fields, files = parse_multipart_uploads(content_type, body)
                if not files:
                    raise ValueError("No image was uploaded.")
                part = files[0]
                media_type = _media_type_for(part["filename"], part["content_type"])
                if not media_type and (part["content_type"] or "").lower().startswith("image/"):
                    media_type = "image"
                if media_type != "image":
                    raise ValueError("Please upload an image (JPG, PNG, WEBP).")
                text = self.ai.ocr(
                    part["payload"],
                    part["filename"],
                    instruction=(fields.get("instruction") or "").strip() or None,
                )
                self._send_json(HTTPStatus.OK, {"text": text})
            except (ValueError, AIServiceError) as exc:
                status = (
                    HTTPStatus.SERVICE_UNAVAILABLE
                    if isinstance(exc, AIServiceError) and not self.ai.available
                    else HTTPStatus.BAD_REQUEST
                )
                if isinstance(exc, AIServiceError) and self.ai.available:
                    status = HTTPStatus.BAD_GATEWAY
                self._send_json(status, {"error": str(exc)})
            except Exception as exc:  # pragma: no cover - defensive
                traceback.print_exc()
                self._send_json(
                    HTTPStatus.INTERNAL_SERVER_ERROR,
                    {"error": f"OCR failed: {exc}"},
                )
            return

        if path == "/api/ai/draft":
            try:
                self._require_ai_ready()
                body = self._read_body()
                data = json.loads(body.decode("utf-8") or "{}")
                source_text = str(data.get("text", "")).strip()
                if not source_text:
                    raise ValueError("Add a story, a recording, or a photo first.")
                draft = self.ai.draft_entry(
                    source_text, hint=str(data.get("hint", "") or "")
                )
                self._send_json(HTTPStatus.OK, {"draft": draft})
            except (ValueError, json.JSONDecodeError) as exc:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
            except AIServiceError as exc:
                self._send_ai_error(exc)
            except Exception as exc:  # pragma: no cover - defensive
                traceback.print_exc()
                self._send_json(
                    HTTPStatus.INTERNAL_SERVER_ERROR,
                    {"error": f"AI drafting failed: {exc}"},
                )
            return

        if path == "/api/ai/narrate":
            try:
                self._require_ai_ready()
                body = self._read_body()
                data = json.loads(body.decode("utf-8") or "{}")
                entry_id = int(data.get("entry_id"))
                entry = fetch_entry_by_id(self.db_path, entry_id)
                if not entry:
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "Entry not found"})
                    return
                lang = "mk" if str(data.get("lang", "")).lower() == "mk" else "en"
                script = narration_script(entry, lang)
                digest = hashlib.sha256(script.encode("utf-8")).hexdigest()[:10]
                filename = f"narration-{entry_id}-{lang}-{digest}.wav"
                target = self.ai_cache_dir / filename
                if not target.is_file():
                    target.write_bytes(self.ai.speak(script))
                self._send_json(
                    HTTPStatus.OK,
                    {
                        "url": f"/ai-cache/{filename}",
                        "lang": lang,
                        "script": script,
                        "caption": (
                            "AI narration (Macedonian)"
                            if lang == "mk"
                            else "AI narration (English)"
                        ),
                    },
                )
            except (ValueError, TypeError, json.JSONDecodeError) as exc:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
            except AIServiceError as exc:
                self._send_ai_error(exc)
            except Exception as exc:  # pragma: no cover - defensive
                traceback.print_exc()
                self._send_json(
                    HTTPStatus.INTERNAL_SERVER_ERROR,
                    {"error": f"Narration failed: {exc}"},
                )
            return

        if path == "/api/ai/reconstruct":
            try:
                self._require_ai_ready()
                body = self._read_body()
                data = json.loads(body.decode("utf-8") or "{}")
                entry_id = int(data.get("entry_id"))
                entry = fetch_entry_by_id(self.db_path, entry_id)
                if not entry:
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "Entry not found"})
                    return
                existing = sorted(self.ai_cache_dir.glob(f"reconstruction-{entry_id}.*"))
                if existing:
                    target = existing[0]
                else:
                    image_bytes, ext = self.ai.generate_image(
                        reconstruction_prompt(entry), size="1024x1024"
                    )
                    target = self.ai_cache_dir / f"reconstruction-{entry_id}{ext or '.png'}"
                    target.write_bytes(image_bytes)
                self._send_json(
                    HTTPStatus.OK,
                    {
                        "url": f"/ai-cache/{target.name}",
                        "caption": "AI-generated reconstruction — an artistic interpretation, not a historical photograph.",
                    },
                )
            except (ValueError, TypeError, json.JSONDecodeError) as exc:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
            except AIServiceError as exc:
                self._send_ai_error(exc)
            except Exception as exc:  # pragma: no cover - defensive
                traceback.print_exc()
                self._send_json(
                    HTTPStatus.INTERNAL_SERVER_ERROR,
                    {"error": f"Image generation failed: {exc}"},
                )
            return

        enrich_match = re.fullmatch(r"/api/entries/(\d+)/ai-enrich", path)
        if enrich_match:
            try:
                self._require_ai_ready()
                self._read_body()
                updated = ai_enrich_entry(self.db_path, self.ai, int(enrich_match.group(1)))
                if not updated:
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "Entry not found"})
                    return
                self._send_json(HTTPStatus.OK, {"entry": updated})
            except AIServiceError as exc:
                self._send_ai_error(exc)
            except Exception as exc:  # pragma: no cover - defensive
                traceback.print_exc()
                self._send_json(
                    HTTPStatus.INTERNAL_SERVER_ERROR,
                    {"error": f"AI translation failed: {exc}"},
                )
            return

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
                ai_summary = apply_media_ai(
                    self.db_path,
                    self.uploads_dir,
                    self.ai,
                    created.get("media", []),
                    ocr_names=_normalize_flagged_names(payload.get("ocr_media", "")),
                    language=(str(payload.get("speech_language") or "mk").strip() or "mk"),
                    pre_transcripts=_parse_pre_transcripts(payload.get("pre_transcripts", "")),
                )
                saved_file = save_submission_files(self.db_path, int(created["id"]))
                self._send_json(
                    HTTPStatus.CREATED,
                    {
                        "entry": created,
                        "ai": ai_summary,
                        "saved_file": str(saved_file) if saved_file else "",
                    },
                )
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
                ai_summary = apply_media_ai(
                    self.db_path,
                    self.uploads_dir,
                    self.ai,
                    created_add.get("media", []),
                    ocr_names=_normalize_flagged_names(payload.get("ocr_media", "")),
                    language=(str(payload.get("speech_language") or "mk").strip() or "mk"),
                    pre_transcripts=_parse_pre_transcripts(payload.get("pre_transcripts", "")),
                )
                saved_file = save_submission_files(self.db_path, int(add_match.group(1)))
                self._send_json(
                    HTTPStatus.CREATED,
                    {
                        "addition": created_add,
                        "ai": ai_summary,
                        "saved_file": str(saved_file) if saved_file else "",
                    },
                )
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
    ai_service: AIService | None = None,
    ai_cache_dir: Path = AI_CACHE_DIR,
) -> ThreadingHTTPServer:
    init_db(db_path, seed=seed)
    uploads_dir.mkdir(parents=True, exist_ok=True)
    ai_cache_dir.mkdir(parents=True, exist_ok=True)
    server = ThreadingHTTPServer((host, port), AmanetHandler)
    server.db_path = db_path  # type: ignore[attr-defined]
    server.uploads_dir = uploads_dir  # type: ignore[attr-defined]
    server.static_dir = static_dir  # type: ignore[attr-defined]
    server.ai = ai_service or AIService.from_env()  # type: ignore[attr-defined]
    server.ai_cache_dir = ai_cache_dir  # type: ignore[attr-defined]
    return server


def main() -> None:
    port = int(os.environ.get("PORT", "8000"))
    host = os.environ.get("HOST", "127.0.0.1")
    srv = create_server(host=host, port=port)
    ai_status = srv.ai.status()  # type: ignore[attr-defined]
    print(f"Amanet Cultural Heritage Map running at http://{host}:{port}")
    if ai_status["available"]:
        print(f"AI features enabled — chat model: {ai_status['model']}")
    else:
        print(f"AI features disabled: {ai_status['error']}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down Amanet server...")
    finally:
        srv.server_close()


if __name__ == "__main__":
    main()
