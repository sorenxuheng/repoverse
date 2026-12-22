"""Export a committed Git tree as a self-contained RepoVerse map."""
import argparse
import json
from pathlib import Path
import re
import subprocess


def snapshot(root, name=None, rev="HEAD"):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args])

    sha = git("rev-parse", rev).decode().strip()
    files = []
    for row in git("ls-tree", "-rlz", sha).split(b"\0"):
        if not row:
            continue
        info, path = row.split(b"\t", 1)
        mode, kind, oid, size = info.split()
        if kind != b"blob":
            continue
        path = path.decode("utf8", "replace")
        item = dict(path=path, size=int(size))
        if mode != b"120000" and int(size) <= 150000 and re.search(r"\.(py|[jt]sx?|mjs)$", path):
            src = git("cat-file", "blob", oid.decode()).decode("utf8", "replace")
            item["symbols"] = list(dict.fromkeys(re.findall(
                r"(?m)^\s*(?:export\s+)?(?:async\s+)?(?:function|class|def)\s+([\w$]+)", src)))[:60]
            item["imports"] = re.findall(
                r"""(?m)^\s*(?:from\s+|import\s+)([\w.]+)""", src) if path.endswith(".py") else re.findall(
                r"""(?:from\s*|import\s*|require\s*\(\s*)["'](\.[^"']+)""", src)
        files.append(item)
    if not files:
        raise ValueError("No tracked files in HEAD")
    return dict(name=name or Path(root).resolve().name, sha=sha, files=files)


def export(root, output, name=None, history=1, tour=None):
    if not 1 <= history <= 20:
        raise ValueError("Choose 1–20 revisions")
    revisions = subprocess.check_output(
        ["git", "-C", str(root), "rev-list", f"--max-count={history}", "HEAD"]
    ).decode().splitlines()
    data = snapshot(root, name, revisions[0])
    data["older"] = [snapshot(root, name, rev) for rev in revisions[1:]]
    if tour:
        notes = json.loads(Path(tour).read_text(encoding="utf8"))
        paths = {item["path"] for item in data["files"]}
        if not isinstance(notes, dict) or not all(
            key in paths and isinstance(value, str) for key, value in notes.items()
        ):
            raise ValueError("Map tracked file paths to plain text notes")
        data["tour"] = notes
    template = Path(__file__).resolve().parents[1] / "assets" / "map.html"
    payload = json.dumps(data, ensure_ascii=True).replace("<", r"\u003c")
    with Path(output).open("x", encoding="utf8") as f:
        f.write(template.read_text(encoding="utf8").replace("/*SNAPSHOT*/null", payload))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("repo", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("--name")
    cli.add_argument("--history", type=int, default=1)
    cli.add_argument("--tour", type=Path)
    args = cli.parse_args()
    export(args.repo, args.output, args.name, args.history, args.tour)
