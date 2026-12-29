"""Make the comparison with the last cut explicit before starting an episode."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import os
import tempfile
import sys

ROOT = Path(__file__).resolve().parents[2]
LATEST = ROOT / "production" / "latest.json"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
EMPTY = re.compile(r"\b(todo|tbd|placeholder|fixme|lorem ipsum|pending|example only|to be filled|fill me in|insert here|coming soon)\b", re.I)
CATEGORIES = ("story", "picture", "sound")
MINIMUM = {"major": 3, "small": 5}


def norm(s):
    return " ".join(re.findall(r"\w+", s.casefold()))


def field(obj, key, least=1):
    value = obj.get(key)
    if not isinstance(value, str) or len(norm(value).split()) < least or EMPTY.search(value):
        raise ValueError(f"Write a concrete {key!r} entry")
    return value.strip()


def draft(slug, latest):
    if not SLUG.fullmatch(slug) or slug == latest["id"]:
        raise ValueError("Choose a fresh lowercase episode name with words separated by hyphens")
    rows = []
    for size, count in MINIMUM.items():
        for i in range(count):
            rows.append(dict(size=size, area=CATEGORIES[i] if size == "major" else "",
                             baseline_detail="", change="", test="", evidence="", observed="",
                             final_check=""))
    return dict(episode=slug, reference=latest["id"], question="", source_leads=["", ""],
                changes=rows, brand_review="", brand_spans=None)


def proof(path, folder):
    if Path(path).is_absolute():
        raise ValueError("Evidence must be relative to this episode folder")
    file = (folder / path).resolve()
    if not file.is_relative_to(folder.resolve() / "proof") or not file.is_file():
        raise ValueError(f"Missing or external proof: {path}")
    if file.name == "plan.json" or file.stat().st_size == 0:
        raise ValueError("Attach a prototype, comparison or test result for this change")
    if file.suffix.lower() in {".md", ".txt", ".csv", ".json", ".srt", ".log"}:
        content = file.read_text(encoding="utf-8-sig").strip()
        if not content or EMPTY.fullmatch(content) or not norm(content):
            raise ValueError("The text proof is blank or unfinished")
    digest = hashlib.sha256()
    with file.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def check(data, folder, latest, final=False):
    if not isinstance(data, dict) or data.get("episode") != folder.name:
        raise ValueError("The plan must belong to this episode")
    if data.get("reference") != latest["id"] or data["episode"] == latest["id"]:
        raise ValueError(f"Compare this new episode with {latest['id']}")
    field(data, "question", 4)
    leads = data.get("source_leads")
    if not isinstance(leads, list) or len({norm(field({"source": s}, "source")) for s in leads}) < 2:
        raise ValueError("Identify a primary source and an independent source")
    rows = data.get("changes")
    if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
        raise ValueError("Supply an array of changes")
    for size, minimum in MINIMUM.items():
        if sum(r.get("size") == size for r in rows) < minimum:
            raise ValueError(f"Need at least {minimum} {size} improvements")
    areas = set()
    changes = set()
    proofs = set()
    observations = set()
    final_checks = set()
    proof_ids = []
    for i, r in enumerate(rows, 1):
        try:
            size = field(r, "size")
            if size not in MINIMUM:
                raise ValueError("Choose major or small")
            area = field(r, "area").casefold()
            if size == "major":
                areas.add(area)
            field(r, "baseline_detail", 3)
            change = norm(field(r, "change", 4))
            field(r, "test", 4)
            result = norm(field(r, "observed", 4))
            if result in observations:
                raise ValueError("Record the individual result of this trial")
            observations.add(result)
            digest = proof(field(r, "evidence"), folder)
            if change in changes or digest in proofs:
                raise ValueError("Each improvement needs a distinct change and its own test result")
            changes.add(change)
            proofs.add(digest)
            proof_ids.append(digest)
            if final:
                finding = norm(field(r, "final_check", 4))
                if finding in final_checks:
                    raise ValueError("Review this change separately in the final cut")
                final_checks.add(finding)
        except ValueError as e:
            raise ValueError(f"Change {i}: {e}") from e
    missing = set(CATEGORIES) - areas
    if missing:
        raise ValueError("Missing major change in " + ", ".join(sorted(missing)))
    if final:
        field(data, "brand_review", 4)
        if not isinstance(data.get("brand_spans"), list):
            raise ValueError("List each on-screen channel credit, or [] after a no-credit review")
    # Keep the original comparison stable through review. Adding final observations
    # and recording the channel credits must not invalidate the pre-production pass.
    intent = {k: data[k] for k in ("episode", "reference", "question", "source_leads")}
    intent["changes"] = [{k: v for k, v in r.items() if k != "final_check"} for r in rows]
    intent["proof_sha256"] = proof_ids
    encoded = json.dumps(intent, sort_keys=True, ensure_ascii=False).encode()
    return {"episode": data["episode"], "reference": latest["id"], "count": len(changes),
            "comparison_sha256": hashlib.sha256(encoded).hexdigest()}


def save_report(path, report):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                     delete=False) as stream:
        json.dump(report, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    os.replace(stream.name, path)


def main(argv=None):
    cmd = argparse.ArgumentParser(description=__doc__)
    cmd.add_argument("action", choices=["plan", "preflight", "review"])
    cmd.add_argument("episode")
    cmd.add_argument("movie", nargs="?")
    options = cmd.parse_args(argv)
    if not SLUG.fullmatch(options.episode):
        cmd.error("Use a lowercase episode slug")
    if (options.action == "review") != (options.movie is not None):
        cmd.error("Only review needs the path to a movie")
    latest = json.loads(LATEST.read_text(encoding="utf-8"))
    folder = ROOT / "media" / "episodes" / options.episode
    plan = folder / "plan.json"
    if options.action == "plan":
        template = draft(options.episode, latest)
        (folder / "proof").mkdir(parents=True, exist_ok=True)
        with plan.open("x", encoding="utf-8") as f:
            json.dump(template, f, indent=2, ensure_ascii=False)
            f.write("\n")
        print("Read", latest["brief"], "and production/workflow/README.md")
        print("Complete", plan.relative_to(ROOT))
        return
    if not plan.is_file():
        raise ValueError(f"Run ./video plan {options.episode} first")
    data = json.loads(plan.read_text(encoding="utf-8"))
    report = check(data, folder, latest, final=options.action == "review")
    total = report["count"]
    from seam_brand import verify_assets
    verify_assets()
    receipt = folder / "preflight.json"
    if options.movie:
        if not receipt.is_file() or json.loads(receipt.read_text(encoding="utf-8")) != report:
            raise ValueError("Missing or changed preflight. Test the current plan before production.")
        from check_brand import scan
        scan(options.movie, data["brand_spans"])
        movie = Path(options.movie)
        with movie.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        save_report(folder / "review.json", {**report, "movie": movie.name,
                    "movie_sha256": digest, "brand_spans": data["brand_spans"],
                    "brand_review": data["brand_review"],
                    "checks": [r["final_check"] for r in data["changes"]]})
    else:
        save_report(receipt, report)
    print(f"{options.action} passed for {options.episode} against {latest['id']}. {total} documented tests.")
    print("The editor remains responsible for verifying the evidence and judging the improvements.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        print(f"Production check failed. {exc}", file=sys.stderr)
        sys.exit(1)
