"""Integration tests for Amanet prototype HTTP API and SQLite storage."""

from __future__ import annotations

import json
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from server import create_server


def build_multipart_payload(
    fields: dict[str, str], files: list[tuple[str, str, str, bytes]]
) -> tuple[str, bytes]:
    boundary = "----AmanetTestBoundary7f8a9b"
    chunks: list[bytes] = []
    for name, value in fields.items():
        chunks.append(
            (
                f"--{boundary}\r\n"
                f'Content-Disposition: form-data; name="{name}"\r\n\r\n'
                f"{value}\r\n"
            ).encode("utf-8")
        )
    for field_name, filename, content_type, data in files:
        chunks.append(
            (
                f"--{boundary}\r\n"
                f'Content-Disposition: form-data; name="{field_name}"; filename="{filename}"\r\n'
                f"Content-Type: {content_type}\r\n\r\n"
            ).encode("utf-8")
            + data
            + b"\r\n"
        )
    chunks.append(f"--{boundary}--\r\n".encode("utf-8"))
    return f"multipart/form-data; boundary={boundary}", b"".join(chunks)


class AmanetApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = tempfile.TemporaryDirectory()
        tmp_path = Path(self.tmp_dir.name)
        self.db_path = tmp_path / "test_amanet.db"
        self.uploads_dir = tmp_path / "uploads"
        self.server = create_server(
            host="127.0.0.1",
            port=0,
            db_path=self.db_path,
            uploads_dir=self.uploads_dir,
            seed=True,
        )
        self.port = self.server.server_address[1]
        self.base_url = f"http://127.0.0.1:{self.port}"
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)
        self.tmp_dir.cleanup()

    def _get_json(self, path: str) -> tuple[int, dict]:
        with urlopen(f"{self.base_url}{path}") as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))

    def test_seeded_entries_and_filters(self) -> None:
        status, stats = self._get_json("/api/stats")
        self.assertEqual(status, 200)
        self.assertEqual(stats["counts"]["approved"], 10)
        self.assertEqual(stats["counts"]["pending"], 2)

        _, approved = self._get_json("/api/entries?status=approved")
        self.assertEqual(len(approved["entries"]), 10)

        _, fountains = self._get_json("/api/entries?status=approved&category=fountains")
        self.assertEqual(len(fountains["entries"]), 1)
        self.assertEqual(fountains["entries"][0]["village"], "Vevchani")

        _, search = self._get_json("/api/entries?status=approved&q=Kratovo")
        self.assertEqual(len(search["entries"]), 1)
        self.assertEqual(search["entries"][0]["region"], "northeast")

        from urllib.parse import quote

        _, mk_search = self._get_json(f"/api/entries?status=approved&q={quote('Вевчани')}")
        self.assertEqual(len(mk_search["entries"]), 3)
        self.assertEqual(
            {e["category"] for e in mk_search["entries"]},
            {"fountains", "crafts", "audio_oral"},
        )
        fountain = next(
            e for e in mk_search["entries"] if e["category"] == "fountains"
        )
        self.assertEqual(fountain["village_mk"], "Вевчани")
        self.assertTrue(fountain["title_mk"])
        self.assertTrue(fountain["description_mk"])
        self.assertTrue(fountain["media"][0]["caption_mk"])

    def test_seed_backfill_does_not_duplicate_entries(self) -> None:
        from server import init_db

        init_db(self.db_path, seed=True)
        _, stats = self._get_json("/api/stats")
        self.assertEqual(stats["counts"]["approved"], 10)
        self.assertEqual(stats["counts"]["pending"], 2)

    def test_multipart_upload_and_moderation_flow(self) -> None:
        fake_svg = b'<svg xmlns="http://www.w3.org/2000/svg"><circle cx="5" cy="5" r="4"/></svg>'
        ctype, body = build_multipart_payload(
            fields={
                "title": "Lazaropole Old Well",
                "village": "Lazaropole",
                "region": "polog",
                "lat": "41.5356",
                "lng": "20.6956",
                "era": "1930s",
                "category": "fountains",
                "description": "Stone spring where shepherds gathered before summer grazing.",
                "past_note": "Original wooden roof burned in 1944 and was rebuilt in stone.",
                "contributor_name": "Ana",
            },
            files=[("files", "lazaropole-well.svg", "image/svg+xml", fake_svg)],
        )
        req = Request(
            f"{self.base_url}/api/entries",
            data=body,
            headers={"Content-Type": ctype},
            method="POST",
        )
        with urlopen(req) as resp:
            self.assertEqual(resp.status, 201)
            created = json.loads(resp.read().decode("utf-8"))["entry"]

        self.assertEqual(created["status"], "pending")
        self.assertEqual(len(created["media"]), 1)
        media_url = created["media"][0]["url"]

        # Uploaded file is served directly
        with urlopen(f"{self.base_url}{media_url}") as media_resp:
            self.assertEqual(media_resp.status, 200)
            self.assertEqual(media_resp.read(), fake_svg)

        # Not yet on public approved feed
        _, public_before = self._get_json("/api/entries?status=approved&q=Lazaropole")
        self.assertEqual(len(public_before["entries"]), 0)

        # Moderate -> approve
        mod_req = Request(
            f"{self.base_url}/api/entries/{created['id']}/moderate",
            data=json.dumps({"action": "approve", "moderator_note": "Verified"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(mod_req) as mod_resp:
            self.assertEqual(mod_resp.status, 200)
            approved = json.loads(mod_resp.read().decode("utf-8"))["entry"]
        self.assertEqual(approved["status"], "approved")

        # Now visible on public approved feed
        _, public_after = self._get_json("/api/entries?status=approved&q=Lazaropole")
        self.assertEqual(len(public_after["entries"]), 1)

    def test_binary_jpeg_upload_preserves_exact_bytes(self) -> None:
        import os

        jpeg_bytes = (
            b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\r\n\n\r\x00"
            + os.urandom(800_000)
            + b"\xff\xd9"
        )
        ctype, body = build_multipart_payload(
            fields={
                "title": "Блатец стара чешма",
                "village": "Блатец",
                "region": "east",
                "lat": "41.8367",
                "lng": "22.5789",
                "era": "1930-ти",
                "category": "fountains",
                "description": "Слика од селото во далечната година",
                "contributor_name": "Андреј",
            },
            files=[("files", "blatec1.jpg", "image/jpeg", jpeg_bytes)],
        )
        req = Request(
            f"{self.base_url}/api/entries",
            data=body,
            headers={"Content-Type": ctype},
            method="POST",
        )
        with urlopen(req) as resp:
            self.assertEqual(resp.status, 201)
            created = json.loads(resp.read().decode("utf-8"))["entry"]

        media_url = created["media"][0]["url"]
        with urlopen(f"{self.base_url}{media_url}") as media_resp:
            self.assertEqual(media_resp.status, 200)
            self.assertEqual(media_resp.read(), jpeg_bytes)

        # Cyrillic submissions are stored with a Latin counterpart so the
        # English interface can show the same memory without losing the original.
        from server import contains_cyrillic

        self.assertEqual(created["title"], "Blatec stara cheshma")
        self.assertEqual(created["title_mk"], "Блатец стара чешма")
        self.assertEqual(created["village"], "Blatec")
        self.assertEqual(created["village_mk"], "Блатец")
        self.assertFalse(contains_cyrillic(created["description"]))
        self.assertEqual(created["description_mk"], "Слика од селото во далечната година")
        self.assertEqual(created["contributor_name"], "Andrej")
        self.assertEqual(created["contributor_name_mk"], "Андреј")
        # File names stay readable instead of being transliterated.
        self.assertEqual(created["media"][0]["caption"], "blatec1.jpg")
        self.assertEqual(created["media"][0]["caption_mk"], "blatec1.jpg")

    def test_latin_submission_gets_cyrillic_transliteration(self) -> None:
        req = Request(
            f"{self.base_url}/api/entries",
            data=json.dumps(
                {
                    "title": "Kratovo Old Bridge",
                    "village": "Kratovo",
                    "region": "northeast",
                    "lat": 42.0783,
                    "lng": 22.1808,
                    "era": "1890s",
                    "category": "architecture",
                    "description": "Stone bridge built by local masons.",
                    "contributor_name": "Nikola",
                }
            ).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(req) as resp:
            self.assertEqual(resp.status, 201)
            created = json.loads(resp.read().decode("utf-8"))["entry"]

        self.assertEqual(created["title"], "Kratovo Old Bridge")
        self.assertTrue(created["title_mk"])
        self.assertTrue(created["description_mk"])
        self.assertTrue(created["contributor_name_mk"])
        from server import contains_cyrillic

        self.assertTrue(contains_cyrillic(created["title_mk"]))
        self.assertFalse(contains_cyrillic(created["title"]))

    def test_add_info_to_existing_pin_and_moderate(self) -> None:
        _, entries_resp = self._get_json("/api/entries?status=approved")
        target_pin = entries_resp["entries"][0]
        entry_id = target_pin["id"]

        _, stats_before = self._get_json("/api/stats")
        pending_before = stats_before["counts"]["pending"]

        photo = b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\xff\xd9"
        ctype, body = build_multipart_payload(
            fields={
                "contributor_name": "Марија Стојановска",
                "era": "1955",
                "note": "Мојот дедо раскажуваше дека овде се собирале за Водици.",
                "past_note": "Имало и стара дрвена клупа покрај чешмата.",
            },
            files=[("files", "vodici1955.jpg", "image/jpeg", photo)],
        )
        req = Request(
            f"{self.base_url}/api/entries/{entry_id}/additions",
            data=body,
            headers={"Content-Type": ctype},
            method="POST",
        )
        with urlopen(req) as resp:
            self.assertEqual(resp.status, 201)
            created_add = json.loads(resp.read().decode("utf-8"))["addition"]

        self.assertEqual(created_add["status"], "pending")
        self.assertEqual(len(created_add["media"]), 1)
        self.assertEqual(created_add["contributor_name"], "Marija Stojanovska")
        self.assertEqual(created_add["contributor_name_mk"], "Марија Стојановска")
        self.assertTrue(created_add["note"].startswith("Mojot dedo"))
        self.assertEqual(
            created_add["note_mk"],
            "Мојот дедо раскажуваше дека овде се собирале за Водици.",
        )

        _, stats_mid = self._get_json("/api/stats")
        self.assertEqual(stats_mid["counts"]["pending"], pending_before + 1)

        _, pin_before = self._get_json(f"/api/entries/{entry_id}")
        self.assertEqual(len(pin_before["entry"]["additions"]), 0)

        mod_req = Request(
            f"{self.base_url}/api/additions/{created_add['id']}/moderate",
            data=json.dumps({"action": "approve", "moderator_note": "Verified"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(mod_req) as mod_resp:
            self.assertEqual(mod_resp.status, 200)
            approved_add = json.loads(mod_resp.read().decode("utf-8"))["addition"]
        self.assertEqual(approved_add["status"], "approved")

        _, pin_after = self._get_json(f"/api/entries/{entry_id}")
        self.assertEqual(len(pin_after["entry"]["additions"]), 1)
        self.assertEqual(pin_after["entry"]["additions"][0]["contributor_name"], "Marija Stojanovska")
        self.assertEqual(
            pin_after["entry"]["additions"][0]["contributor_name_mk"],
            "Марија Стојановска",
        )
        self.assertEqual(len(pin_after["entry"]["additions"][0]["media"]), 1)

    def test_rejects_coordinates_outside_macedonia(self) -> None:
        bad_req = Request(
            f"{self.base_url}/api/entries",
            data=json.dumps(
                {
                    "title": "Invalid Pin",
                    "village": "Nowhere",
                    "region": "skopje",
                    "lat": 48.8566,
                    "lng": 2.3522,
                    "description": "Outside Macedonia bounds.",
                }
            ).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with self.assertRaises(HTTPError) as ctx:
            urlopen(bad_req)
        self.assertEqual(ctx.exception.code, 400)
        ctx.exception.close()


if __name__ == "__main__":
    unittest.main()
