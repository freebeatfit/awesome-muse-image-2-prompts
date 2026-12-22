import contextlib
import io
import json
import re
import unittest
from html import unescape
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from scripts import build_readme, sync

PROMPT = (
    "Editorial studio portrait of a ceramicist holding a speckled stoneware bowl in soft north window light, "
    "shot on medium-format color negative film with gentle shadow rolloff."
)
EDIT_PROMPT = (
    "Edit @Image1. Change only the stoneware bowl glaze from deep teal to warm terracotta while keeping the "
    "person's face, hands, window light, and background completely unchanged."
)
PHOTO_URL = "https://pbs.twimg.com/media/MuseExample42.jpg"


def x_candidate(post_id="42", title="Ceramicist Studio Portrait", category="Editorial & Portraits", mode="text-to-image", ref_count=0):
    return sync.Candidate(
        entry_id=f"x-{post_id}",
        post_url=f"https://x.com/Artist/status/{post_id}",
        creator="Artist",
        title=title,
        category=category,
        prompt=PROMPT,
        mode=mode,
        ref_count=ref_count,
        source_type="published",
        aspect_ratio="4:5",
    )


def source_rows(rows):
    return rows


def verified(creator="Artist"):
    return {
        "status": "found",
        "creator": creator,
        "language": "en",
        "prompt": "",
        "likes": 19,
        "photos": [{"url": PHOTO_URL, "width": 1200, "height": 1500}],
    }


class SyncTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory(dir=Path(__file__).parent)
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.output = io.StringIO()
        self.enterContext(contextlib.redirect_stdout(self.output))

    def run_sync(self, *sources):
        return sync.sync(self.root, [(url, source_rows) for url in sources])

    def entries(self):
        return json.loads((self.root / "data/prompts.json").read_bytes())

    @patch.object(sync, "download_preview", return_value=b"\xff\xd8preview\xff\xd9")
    @patch.object(sync, "verify_post", return_value=verified())
    @patch.object(sync, "read_json")
    def test_dedupes_post_ids_and_skips_failed_source(self, read, verify, download):
        read.side_effect = [OSError("unavailable"), [x_candidate(), x_candidate(title="Alternate title")]]
        self.assertEqual(self.run_sync("unavailable-url", "working-url"), 0)
        verify.assert_called_once_with("42")
        download.assert_called_once_with(PHOTO_URL)
        self.assertEqual([entry["id"] for entry in self.entries()], ["x-42"])
        self.assertEqual(self.entries()[0]["mode"], "text-to-image")
        self.assertEqual(self.entries()[0]["ref_count"], 0)
        self.assertEqual((self.root / "data/prompts/x-42.txt").read_text(), PROMPT)
        self.assertIn("Source skipped unavailable-url", self.output.getvalue())

    @patch.object(sync, "download_preview")
    @patch.object(sync, "verify_post")
    def test_local_jsonl_with_published_and_original_ingests_offline_and_noop_succeeds(self, verify, download):
        (self.root / "data").mkdir(parents=True)
        (self.root / "previews").mkdir(parents=True)
        (self.root / "previews/fal-example-1.jpg").write_bytes(b"\xff\xd8local\xff\xd9")
        rows = [
            {
                "id": "fal-example-1",
                "title": "Burnt-Orange Armchair Restyle",
                "creator": "fal",
                "post_url": "https://fal.ai/models/meta/muse-image-2/edit/examples",
                "prompt": EDIT_PROMPT,
                "category": "precise-edits",
                "mode": "edit",
                "ref_count": 1,
                "source_type": "published",
                "aspect_ratio": "1:1",
            },
            {
                "id": "fb-orig-sample",
                "title": "Freebeat Starter Portrait",
                "creator": "Freebeat",
                "post_url": "",
                "prompt": PROMPT,
                "category": "editorial-portraits",
                "mode": "text-to-image",
                "ref_count": 0,
                "source_type": "original",
                "aspect_ratio": "4:5",
            },
        ]
        (self.root / "data/prompts.jsonl").write_text(
            "\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8"
        )
        self.assertEqual(sync.sync(self.root), 0)
        verify.assert_not_called()
        download.assert_not_called()
        entries = self.entries()
        self.assertEqual(len(entries), 2)
        by_id = {e["id"]: e for e in entries}
        self.assertEqual(by_id["fal-example-1"]["mode"], "edit")
        self.assertEqual(by_id["fal-example-1"]["ref_count"], 1)
        self.assertEqual(by_id["fal-example-1"]["preview"], "previews/fal-example-1.jpg")
        self.assertEqual(by_id["fb-orig-sample"]["source_type"], "original")
        self.assertEqual(by_id["fb-orig-sample"]["preview"], "")

        # Running sync again with nothing new must succeed cleanly and keep mtime unchanged
        path = self.root / "data/prompts.json"
        before = path.read_bytes(), path.stat().st_mtime_ns
        self.assertEqual(sync.sync(self.root), 0)
        self.assertEqual((path.read_bytes(), path.stat().st_mtime_ns), before)

    @patch.object(sync, "read_json", side_effect=OSError("unavailable"))
    def test_all_sources_failing_keeps_files_untouched(self, read):
        path = self.root / "data/prompts.json"
        path.parent.mkdir()
        path.write_text("[]\n")
        original = path.read_bytes(), path.stat().st_mtime_ns
        self.assertEqual(self.run_sync("unavailable-url"), 1)
        self.assertEqual((path.read_bytes(), path.stat().st_mtime_ns), original)
        self.assertFalse((path.parent / "verification.json").exists())

    @patch.object(sync, "download_preview")
    @patch.object(sync, "verify_post", return_value=verified("SomebodyElse"))
    @patch.object(sync, "read_json", return_value=[x_candidate()])
    def test_wrong_author_is_not_published_and_is_cached(self, read, verify, download):
        self.assertEqual(self.run_sync("working-url"), 0)
        self.assertEqual(self.run_sync("working-url"), 0)
        self.assertEqual(self.entries(), [])
        verify.assert_called_once_with("42")
        download.assert_not_called()
        self.assertIn("author mismatch: 1", self.output.getvalue())

    def test_prompt_with_web_link_is_rejected(self):
        ad_cand = sync.Candidate(
            entry_id="x-42",
            post_url="https://x.com/Artist/status/42",
            creator="Artist",
            title="Ceramicist Studio Portrait",
            category="Editorial & Portraits",
            prompt=PROMPT + " Visit https://spam.example.ai/promo now",
        )
        self.assertEqual(
            sync.choose_entry("x-42", [ad_cand], verified(), {}, "2026-12-17"),
            ("prompt contains web link", None),
        )

    def test_mode_and_ref_count_normalization(self):
        self.assertEqual(sync.normalize_mode_and_refs("text-to-image", 0, PROMPT), ("text-to-image", 0))
        self.assertEqual(sync.normalize_mode_and_refs("edit", 1, EDIT_PROMPT), ("edit", 1))
        self.assertEqual(sync.normalize_mode_and_refs("", 0, "Place @Image1 inside @Image2 and match @Image3 light"), ("edit", 3))
        self.assertEqual(sync.normalize_mode_and_refs("edit", 15, EDIT_PROMPT), ("edit", 10))

    def test_every_readme_uses_page_url_sister_repo_and_badges(self):
        _, published_edit = sync.choose_entry(
            "fal-example-1",
            [
                sync.Candidate(
                    entry_id="fal-example-1",
                    post_url="https://fal.ai/models/meta/muse-image-2/edit/examples",
                    creator="fal",
                    title="Burnt-Orange Suede Armchair",
                    category="precise-edits",
                    prompt=EDIT_PROMPT,
                    mode="edit",
                    ref_count=1,
                    source_type="published",
                    aspect_ratio="1:1",
                )
            ],
            None,
            {},
            "2026-12-17",
            local_preview=True,
        )
        _, original_t2i = sync.choose_entry(
            "fb-orig-1",
            [
                sync.Candidate(
                    entry_id="fb-orig-1",
                    post_url="",
                    creator="Freebeat",
                    title="Editorial Studio Portrait",
                    category="editorial-portraits",
                    prompt=PROMPT,
                    mode="text-to-image",
                    ref_count=0,
                    source_type="original",
                    aspect_ratio="4:5",
                )
            ],
            None,
            {},
            "2026-12-17",
            local_preview=True,
        )
        pages = build_readme.render_all([published_edit, original_t2i])
        self.assertEqual(len(pages), 8)
        for path, readme in pages.items():
            with self.subTest(path=path):
                urls = [unescape(u) for u in re.findall(r"https://freebeat\.ai/[^\s\"\)]+", readme)]
                self.assertGreaterEqual(len(urls), 3)
                self.assertTrue(all(u.startswith(build_readme.PAGE_URL) for u in urls))
                # Preview image and try link of the published entry, try link of the original one.
                self.assertEqual(sum(u.endswith("&prompt_id=fal-example-1") for u in urls), 3)
                self.assertEqual(sum(u.endswith("&prompt_id=fb-orig-1") for u in urls), 1)
                self.assertIn(build_readme.SISTER_REPO, readme)
                self.assertIn("**Freebeat original**", readme)
                # Original entry has no preview image
                self.assertNotIn("previews/fb-orig-1.jpg", readme)
                # Published entry has its preview image
                self.assertIn("previews/fal-example-1.jpg", readme)
                # Comparison table renders 5 rows in all languages
                table_rows = [line for line in readme.splitlines() if line.startswith("| **")]
                self.assertEqual(len(table_rows), 5)

    def test_categories_fall_back_to_more(self):
        unmapped = sync.Candidate(
            entry_id="fb-orig-unmapped",
            post_url="",
            creator="Freebeat",
            title="Unmapped Category Example",
            category="brand-new-category",
            prompt=PROMPT,
            source_type="original",
        )
        self.assertEqual(sync.prompt_category([unmapped]), "more")
        _, entry = sync.choose_entry("fb-orig-unmapped", [unmapped], None, {}, "2026-12-17", local_preview=True)
        pages = build_readme.render_all([entry])
        self.assertIn("- [More](#more) (1)", pages[Path("README.md")])
        self.assertIn("- [更多](#more) (1)", pages[Path("README.zh-CN.md")])

    def test_repo_data_files_and_readme_images_exist(self):
        prompts_json = sync.ROOT / "data/prompts.json"
        if not prompts_json.exists():
            self.skipTest("data/prompts.json not generated yet")
        entries = json.loads(prompts_json.read_text(encoding="utf-8"))
        published = [e for e in entries if e.get("source_type") == "published"]
        originals = [e for e in entries if e.get("source_type") == "original"]
        self.assertGreaterEqual(len(published), 20)
        self.assertGreaterEqual(len(originals), 10)
        for entry in entries:
            prompt_file = sync.ROOT / "data/prompts" / f"{entry['id']}.txt"
            self.assertTrue(prompt_file.exists(), f"missing {prompt_file}")
            self.assertEqual(prompt_file.read_text(encoding="utf-8"), entry["prompt"])
            if entry["source_type"] == "published":
                preview_file = sync.ROOT / entry["preview"]
                self.assertTrue(preview_file.exists(), f"missing {preview_file}")
            else:
                self.assertEqual(entry["preview"], "")
        readme = (sync.ROOT / "README.md").read_text(encoding="utf-8")
        for img_path in re.findall(r'<img src="([^"]+)"', readme):
            self.assertTrue((sync.ROOT / img_path).exists(), f"README image missing: {img_path}")


if __name__ == "__main__":
    unittest.main()
