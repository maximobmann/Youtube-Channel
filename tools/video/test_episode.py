"""Run from the repository root with ./video python tools/video/test_episode.py."""
from contextlib import redirect_stdout
from copy import deepcopy
import io
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import cv2
import numpy as np

import episode
import check_brand
from seam_brand import lockup, place, verify_assets

ROOT = episode.ROOT


class EpisodeChecks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.slug = "a-new-project"
        self.latest = json.loads(episode.LATEST.read_text(encoding="utf-8"))
        self.folder = self.root / "media" / "episodes" / self.slug
        self.proof = self.folder / "proof"
        self.proof.mkdir(parents=True)
        self.plan = self.folder / "plan.json"
        self.data = episode.draft(self.slug, self.latest)
        self.data.update(question="Why did the second camera stop?",
                         source_leads=["Camera log", "Independent station report"],
                         brand_review="Checked both fades and listened for any spoken credits.",
                         brand_spans=json.loads((ROOT / "production/room-308/process-brand.json")
                                                .read_text(encoding="utf-8"))["brand_spans"])
        for i, row in enumerate(self.data["changes"], 1):
            sample = self.proof / f"trial-{i}.txt"
            sample.write_text(f"Distinct test fixture {i}", encoding="utf-8")
            row.update(area=row["area"] or "timing",
                       baseline_detail=f"The old edit had issue {i}",
                       change=f"Trial number {i} changes this shot",
                       test=f"Compare both versions of scene {i}",
                       evidence="proof/" + sample.name,
                       observed=f"The comparison shows improvement {i}",
                       final_check=f"Confirmed change at frame {i * 24}")

    def check(self, data=None, final=False):
        return episode.check(data if data is not None else self.data, self.folder,
                             self.latest, final=final)

    def test_draft_and_valid(self):
        empty = episode.draft(self.slug, self.latest)
        self.assertEqual([r["size"] for r in empty["changes"]], ["major"] * 3 + ["small"] * 5)
        with self.assertRaisesRegex(ValueError, "question"):
            self.check(empty)
        self.assertEqual(self.check()["count"], 8)
        self.assertEqual(self.check(), self.check(final=True))

    def test_last_episode_and_slug(self):
        for slug in ["../bad", "Upper-case", "a/b", "", self.latest["id"]]:
            with self.assertRaises(ValueError):
                episode.draft(slug, self.latest)
        self.data["reference"] = "some-older-cut"
        with self.assertRaisesRegex(ValueError, "Compare"):
            self.check()

    def test_sizes_areas_and_distinct_sources(self):
        for index in (0, 7):
            t = deepcopy(self.data)
            t["changes"].pop(index)
            with self.assertRaisesRegex(ValueError, "improvements"):
                self.check(t)
        for index in range(3):
            t = deepcopy(self.data)
            t["changes"][index]["area"] = "unrelated"
            with self.assertRaisesRegex(ValueError, "Missing major"):
                self.check(t)
        self.data["source_leads"] = ["Same Source", " same  source!"]
        with self.assertRaisesRegex(ValueError, "independent"):
            self.check()

    def test_placeholders_repeats_and_empty_reviews(self):
        for key in ("change", "observed", "test", "baseline_detail"):
            t = deepcopy(self.data)
            t["changes"][3][key] = "TODO this needs a production test"
            with self.assertRaisesRegex(ValueError, "Change 4"):
                self.check(t)
        for key in ("observed", "change", "final_check"):
            t = deepcopy(self.data)
            t["changes"][5][key] = t["changes"][2][key].upper()
            with self.assertRaisesRegex(ValueError, "Change 6"):
                self.check(t, final=True)
        self.data["changes"][0]["final_check"] = ""
        self.check()
        with self.assertRaisesRegex(ValueError, "final_check"):
            self.check(final=True)

    def test_missing_or_reused_evidence(self):
        one, two = self.proof / "trial-1.txt", self.proof / "trial-2.txt"
        for content in ("", "  ", "TBD"):
            one.write_text(content)
            with self.assertRaisesRegex(ValueError, "Change 1"):
                self.check()
        one.write_text(two.read_text())
        with self.assertRaisesRegex(ValueError, "Change 2: Each improvement"):
            self.check()
        outside = self.root / "other.txt"
        outside.write_text("Not part of this episode")
        (self.proof / "outside.txt").symlink_to(outside)
        for path in ("proof/outside.txt", str(outside), "plan.json", "proof/missing.mp4"):
            self.data["changes"][0]["evidence"] = path
            with self.assertRaisesRegex(ValueError, "Change 1"):
                self.check()

    def test_requires_explicit_brand_review(self):
        for key, value in (("brand_spans", None), ("brand_review", "")):
            t = deepcopy(self.data)
            t[key] = value
            with self.assertRaises(ValueError):
                self.check(t, final=True)

    def test_receipt_movie_review_and_changed_proof(self):
        # Reuse the real public video, exercising both encoded channel credits.
        film = ROOT / "production/room-308/process.mp4"
        self.plan.write_text(json.dumps(self.data))
        with patch.object(episode, "ROOT", self.root), redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(ValueError, "preflight"):
                episode.main(["review", self.slug, str(film)])
            episode.main(["preflight", self.slug])
            episode.main(["review", self.slug, str(film)])
            report = json.loads((self.folder / "review.json").read_text())
            self.assertEqual(len(report["checks"]), 8)
            self.assertEqual(len(report["movie_sha256"]), 64)
            (self.proof / "trial-3.txt").write_text("A different test result after production")
            with self.assertRaisesRegex(ValueError, "changed preflight"):
                episode.main(["review", self.slug, str(film)])

    def test_launcher_blocks_draft_and_runs_completed_plan(self):
        for item in ["video", "brand", ".video", "production"]:
            (self.root / item).symlink_to(ROOT / item)
        # The launcher locates its root from $0. Give episode.py a real path here.
        shutil.copytree(ROOT / "tools/video", self.root / "tools/video",
                        ignore=shutil.ignore_patterns("__pycache__"))

        def launch(*args):
            return subprocess.run([self.root / "video", *args], cwd=self.root,
                                  text=True, capture_output=True, check=False)
        self.assertEqual(launch("plan", self.slug).returncode, 0)
        self.assertNotEqual(launch("plan", self.slug).returncode, 0)
        cmd = ("episode", self.slug, "python", "-c",
               "import os; print('ran', os.environ['SEAM_EPISODE'])")
        blocked = launch(*cmd)
        self.assertNotEqual(blocked.returncode, 0)
        self.assertNotIn("ran " + self.slug, blocked.stdout)
        self.plan.write_text(json.dumps(self.data))
        allowed = launch(*cmd)
        self.assertEqual(allowed.returncode, 0, allowed.stderr)
        self.assertIn("ran " + self.slug, allowed.stdout)


class BrandChecks(unittest.TestCase):
    def test_profile_and_rendered_file(self):
        verify_assets()
        file = cv2.imread(str(ROOT / "brand/seam-lockup.png"), cv2.IMREAD_UNCHANGED)
        self.assertTrue(np.array_equal(file, lockup(320)))
        with self.assertRaises(ValueError):
            place(np.zeros((160, 320, 3), "u1"), 0, 10, 108)

    def test_missing_icon_or_letters(self):
        ref = lockup(100)
        both = np.zeros((100, ref.shape[1], 3), "u1")
        place(both, 0, 50, 100)
        self.assertLess(max(check_brand.errors(both, ref, 100)), 1)
        for part in (slice(0, 100), slice(100, None)):
            missing = both.copy()
            missing[:, part] = 0
            self.assertGreater(max(check_brand.errors(missing, ref, 100)), 26)

    def test_short_bad_and_clipped_spans(self):
        film = ROOT / "production/room-308/process.mp4"
        for fields in [dict(first=0, stop=1, x=1, y=0, diameter=86),
                       dict(first=1, stop=1, x=142, y=123, diameter=86),
                       dict(first=180, stop=185, x=1822, y=123, diameter=86),
                       dict(first=-2, stop=2, x=1, y=0, diameter=86), {}]:
            with self.assertRaises(ValueError):
                check_brand.scan(film, [fields])


if __name__ == "__main__":
    unittest.main(verbosity=2)
