#!/usr/bin/env python3
"""Checks for the public profile. Standard library only.

  python3 tools/check_profile.py            offline checks
  python3 tools/check_profile.py --online   also checks links, repositories, commits and licences

It checks that the pages are consistent with the registry. It cannot tell whether a claim is true.
"""
import json, os, re, subprocess, sys, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ["README.md", "CLAIMS.md", "RESEARCH_INDEX.md", "VERIFICATION_STATUS.md", "docs/EXTERNAL_TARGET_PROTOCOL.md", "RESEARCHERS.md", "docs/IDENTITY.md", "reports/RECONNAISSANCE_2026-12-16.md"]
VERDICTS = {"SUPPORTED", "PARTIALLY SUPPORTED", "NOT SUPPORTED", "INCONCLUSIVE", "BLOCKED", "NOT TESTED"}
FIELDS = ["claim_id", "area", "kind", "exact_claim", "verdict", "supporting_evidence", "counter_evidence", "experiment",
          "generation", "baseline", "effect", "compute", "preregistration", "statistical_analysis", "repository", "commit",
          "verification_package", "verification_status", "external_reviewer_status", "known_limitations", "falsifier",
          "supersedes_or_superseded_by", "date"]
MAY_BE_EMPTY = {"supporting_evidence", "counter_evidence", "repository", "commit", "statistical_analysis", "supersedes_or_superseded_by"}
STATUS = ["AGI: NOT ESTABLISHED", "RSI: EXPERIMENTAL", "LEVEL E: NOT ESTABLISHED"]
SECTIONS = 20
# Wording that the evidence does not allow. The first group is matched anywhere, in any case.
BANNED = [r"\b(?:AGI|superorganism|level e)\b[^.\n|]{0,20}\b(?:is|was|has been) (?:now )?(?:established|achieved|proven)",
          r"\b(?:world'?s first|unprecedented|revolutionary|breakthrough|state[- ]of[- ]the[- ]art|superhuman)\b",
          r"\b(?:scientifically|mathematically) (?:proven|proved)\b", r"\bguaranteed? (?:safe|secure|correct)\b",
          # A bare zero count hides the two signed outside checks.
          r"\b(?:0|zero|no) (?:independent |external )+(?:replications?|reproductions?|attestations?|reviews?)\b",
          r"\b(?:replications?|reproductions?|attestations?)\W{1,6}(?:0|zero)\b"]


def read(name):
    with open(os.path.join(ROOT, name), encoding="utf-8") as f:
        return f.read()


def slug(heading):
    h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading.strip().lower())
    return re.sub(r"[^\w\- ]", "", h).replace(" ", "-")


def anchors(text):
    body = re.sub(r"```.*?```", "", text, flags=re.S)
    return {slug(h) for h in re.findall(r"^#{1,6} (.+)$", body, flags=re.M)}


def links(text):
    return re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'(?:src|href)="([^"]+)"', text)


def check_registry(d):
    bad, ids = [], set()
    for c in d["claims"]:
        i = c.get("claim_id", "?")
        if i in ids:
            bad.append(f"{i}: duplicate ID")
        ids.add(i)
        for f in FIELDS:
            if f not in c:
                bad.append(f"{i}: missing field {f}")
            elif not c[f] and f not in MAY_BE_EMPTY:
                bad.append(f"{i}: empty field {f}")
        v = c.get("verdict")
        if v not in VERDICTS:
            bad.append(f"{i}: unknown verdict {v}")
        if v in ("SUPPORTED", "PARTIALLY SUPPORTED") and not c.get("supporting_evidence"):
            bad.append(f"{i}: {v} without supporting evidence")
        if v in ("NOT SUPPORTED", "PARTIALLY SUPPORTED") and not c.get("counter_evidence"):
            bad.append(f"{i}: {v} without counter-evidence")
        if v in ("SUPPORTED", "PARTIALLY SUPPORTED") and not c.get("repository"):
            bad.append(f"{i}: {v} without a public repository")
        if c.get("repository") and not re.fullmatch(r"[0-9a-f]{40}", c.get("commit") or ""):
            bad.append(f"{i}: repository without an exact commit")
        if "reproduced" in c.get("verification_status", "").lower() and "None for this" in c.get("external_reviewer_status", ""):
            bad.append(f"{i}: says reproduced but names no outside person")
    return bad


def check_pages(pages, d):
    bad = []
    heads = {n: anchors(t) for n, t in pages.items()}
    for n, t in pages.items():
        for s in STATUS:
            if s not in t and not (n == "README.md" and s.replace(": ", "-").replace(" ", "_") in t):
                bad.append(f"{n}: status line lacks '{s}'")
        for pat in BANNED:
            for m in re.finditer(pat, t, flags=re.I):
                bad.append(f"{n}: wording not allowed: '{m[0]}'")
        for link in links(t):
            if re.match(r"[a-z]+:", link):
                continue
            path, _, frag = link.partition("#")
            target = os.path.normpath(os.path.join(os.path.dirname(n), path)) if path else n
            if not os.path.exists(os.path.join(ROOT, target)):
                bad.append(f"{n}: broken link {link}")
            elif frag and target.endswith(".md") and frag not in (heads.get(target) or anchors(read(target))):
                bad.append(f"{n}: no such heading {link}")
    nums = [int(x) for x in re.findall(r"^## (\d+)\. ", pages["README.md"], flags=re.M)]
    if nums != list(range(1, SECTIONS + 1)):
        bad.append(f"README.md: sections should run 1 to {SECTIONS}, found {nums}")
    for e in d["status"]["external_checks"]:
        for n in ("README.md", "RESEARCH_INDEX.md"):
            if e["person"] not in pages[n] or e["link"] not in pages[n]:
                bad.append(f"{n}: outside check by {e['person']} is missing")
    # A claim's commit must be the one its tables show, and the registry must not point two ways for one repository.
    seen = {}
    for c in d["claims"]:
        if c["repository"]:
            if seen.setdefault(c["repository"], c["commit"]) != c["commit"]:
                bad.append(f"{c['claim_id']}: a second commit for {c['repository']}")
    return bad


def fetch(url, token=None, method="GET"):
    req = urllib.request.Request(url, method=method, headers={"User-Agent": "profile-link-check"})
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read() if method == "GET" else b""


def check_online(pages, d):
    bad, warn, token = [], [], os.environ.get("GITHUB_TOKEN")
    api = lambda p: json.loads(fetch("https://api.github.com/" + p, token)[1])
    for repo, commit in sorted({(c["repository"], c["commit"]) for c in d["claims"] if c["repository"]}):
        name = repo.replace("https://github.com/", "")
        try:
            info = api(f"repos/{name}")
            if not info.get("license"):
                warn.append(f"{name}: GitHub detects no licence")
            ahead = api(f"repos/{name}/compare/{commit}...{info['default_branch']}")["ahead_by"]
            if ahead:
                warn.append(f"{name}: {ahead} newer commits than the pinned one; check whether the claim still holds")
        except urllib.error.HTTPError as e:
            bad.append(f"{name}@{commit[:7]}: HTTP {e.code}")
    for url in sorted({l.split("#")[0] for t in pages.values() for l in links(t) if l.startswith("http")}):
        if url.endswith("/issues/new"):
            continue
        for method in ("HEAD", "GET"):
            try:
                fetch(url, method=method)
                break
            except urllib.error.HTTPError as e:
                if method == "GET":
                    (bad if e.code in (404, 410) else warn).append(f"{url}: HTTP {e.code}")
            except Exception as e:
                if method == "GET":
                    warn.append(f"{url}: {type(e).__name__}")
    return bad, warn


def main():
    d = json.loads(read("registry/claims.json"))
    pages = {n: read(n) for n in PAGES}
    bad = check_registry(d) + check_pages(pages, d)
    r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build_pages.py"), "--check"], capture_output=True, text=True)
    if r.returncode:
        bad.append((r.stdout + r.stderr).strip())
    warn = []
    if "--online" in sys.argv:
        more, warn = check_online(pages, d)
        bad += more
    for w in warn:
        print("NOTE ", w)
    for b in bad:
        print("FAIL ", b)
    print(f"{len(d['claims'])} claims, {len(pages)} pages, {len(bad)} problems, {len(warn)} notes")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
