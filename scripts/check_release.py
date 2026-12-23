"""Offline release checks; not a complete secrets or licensing audit."""
import json
import re
import subprocess
from pathlib import Path
from xml.etree import ElementTree
from urllib.parse import unquote, urlsplit
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SELF = "scripts/check_release.py"
REPO = "jagdeepisb/eqwitty-create-pitch-deck"
OWNER = REPO.split("/")[0]
LINK = re.compile(r"\[[^\]\n]+\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML = re.compile(r'\b(?:src|srcset|href)="([^"]+)"')
OWNER_LINK = re.compile(r"github\.com/" + re.escape(OWNER) + r"/([A-Za-z0-9_.-]+)", re.I)
SECRET = re.compile(rb"(?:-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|AKIA[A-Z0-9]{16})")
errors = []

def git(*args):
    return subprocess.check_output(["git","-C",str(ROOT),*args])

def check_path(path, target):
    parts = urlsplit(target.strip("<>"))
    if parts.scheme or parts.netloc or not parts.path:
        return
    dest = (path.parent/unquote(parts.path)).resolve()
    if not dest.is_relative_to(ROOT) or not dest.exists():
        errors.append(f"Broken local link: {path.relative_to(ROOT)} -> {target}")

def check_worktree():
    for name in git("ls-files","-z").decode().split("\0"):
        if not name:
            continue
        path=ROOT/name
        if path.suffix==".md":
            prose = re.sub(r"(?ms)^\x60{3}.*?^\x60{3}[^\n]*", "", path.read_text(encoding="utf-8"))
            for match in LINK.finditer(prose):
                check_path(path,match.group(1))
            for match in HTML.finditer(prose):
                check_path(path,match.group(1))
        if path.parent==ROOT/"schema" and path.name.endswith(".schema.json"):
            Draft202012Validator.check_schema(json.loads(path.read_text(encoding="utf-8")))
        if path.suffix==".svg":
            root = ElementTree.parse(path).getroot()
            if root.tag!="{http://www.w3.org/2000/svg}svg" or "viewBox" not in root.attrib:
                errors.append(f"Malformed SVG: {path.relative_to(ROOT)}")

def other_repo_references(content):
    """Return other repositories under this owner, ignoring sentence punctuation.

    A terminal period after a bare URL is punctuation; periods inside a
    repository name are significant. Keep the whole remaining name.
    """
    own_name = REPO.split("/")[1].lower()
    for match in OWNER_LINK.finditer(content):
        name = match.group(1).rstrip(".").lower().removesuffix(".git")
        if name != own_name:
            yield name

def check_history():
    commits = git("rev-list","--all").decode().splitlines()
    seen = set()
    for commit in commits:
        for entry in git("ls-tree","-r","-z",commit).split(b"\0"):
            if not entry:
                continue
            meta, rawpath = entry.split(b"\t",1)
            _, kind, sha = meta.decode().split()
            path = rawpath.decode()
            if kind!="blob" or (sha,path) in seen:
                continue
            seen.add((sha,path))
            if path==SELF:
                continue
            if Path(path).name in {".env",".env.local","id_rsa","id_ed25519"}:
                errors.append(f"Sensitive filename in history: {path} ({commit[:8]})")
            content = git("cat-file","blob",sha)
            if SECRET.search(content):
                errors.append(f"Potential credential in history: {path} ({commit[:8]})")
            if b"\0" in content:
                continue
            for _ in other_repo_references(content.decode("utf-8",errors="replace")):
                errors.append(f"Other owner repository reference in history: {path} ({commit[:8]})")
    print(f"Scanned {len(commits)} reachable commits and {len(seen)} path/blob pairs.")

if __name__=="__main__":
    check_worktree()
    check_history()
    if errors:
        raise SystemExit("\n".join(sorted(set(errors))))
    print("Local links, schema syntax, SVGs and bounded history checks passed.")
