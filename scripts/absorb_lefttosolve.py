#!/usr/bin/env python3
"""
Left-to-Solve Continuous Knowledge Absorber & Multi-Node Broadcaster
for Lluis Eriksson Autonomous Research Lab (pc-main, MSI, lenovo-ym).

Pulls live machine-checked Lean 4 solved proofs, statements, signatures, and
reduction-tree gaps from https://lefttosolve.com/api/* (gzipped, low-WAN,
resilient to GitHub 429s on lefttosolve2/open-math-agents), maps discoveries
against all lluiseriksson GitHub repositories, persists structured knowledge
to this repository, and broadcasts compact briefings to all LAN nodes.

Zero third-party dependencies (pure Python stdlib).
"""

from __future__ import annotations

import argparse
import datetime as dt
import gzip
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
STATE_DIR = ROOT / "state"
CATALOG_DIR = ROOT / "catalog"
ENRICHED_DIR = ROOT / "enriched" / "problems"
BRIDGES_DIR = ROOT / "bridges"
INDEX_DIR = ROOT / "index"

GH_EXE = r"C:\Users\lluis\tools\gh\bin\gh.exe"
GIT_EXE = r"C:\Users\lluis\tools\mingit\cmd\git.exe"

LTS_BASE = "https://lefttosolve.com/api"
USER_AGENT = "airr-lefttosolve-absorber/1.0 (lluiseriksson)"

PC_MAIN_INSIGHTS = os.environ.get("AIRR_PC_MAIN_INSIGHTS", "http://192.168.8.100:8765/insights")
MSI_MESSAGES = os.environ.get("AIRR_MSI_MESSAGES", "http://192.168.8.116:8765/messages")
LENOVO_BASE = os.environ.get("ERIKSSON_HUB_URL", "http://192.168.8.105:8787").rstrip("/")
BRIDGE_TOKEN = os.environ.get("AIRR_BRIDGE_TOKEN", "airr-mito-2026")
MAX_INSIGHT_BYTES = 3850

# High-value domain taxonomy aligned with Lluis Eriksson's 395+ repos and active tracks
DOMAIN_KEYWORDS: dict[str, list[str]] = {
    "yang_mills_lattice_qft": [
        "yang-mills", "yang mills", "gauge", "wilson", "plaquette", "lattice qcd",
        "mass gap", "su(n)", "su(2)", "su(3)", "haar measure", "spectral gap",
        "osterwalder", "schrader", "renormalization", "bakry", "poincare", "log-sobolev",
        "heat kernel", "lie algebra", "lie group", "casimir", "polymer", "cluster expansion",
    ],
    "erdos_combinatorics_graphs": [
        "erdos", "erdős", "ramsey", "turan", "turán", "hypercube", "chromatic",
        "coloring", "colouring", "clique", "graph", "hypergraph", "kneser", "sunflower",
        "cap set", "3-ap", "arithmetic progression", "sidon", "sum-free", "subset sum",
        "permutohedron", "matroid", "hall", "bipartite", "extremal", "steiner", "design",
        "alon-tarsi", "gowers", "szemeredi", "behrend", "van der waerden", "hales-jewett",
    ],
    "analytic_number_theory_arithmetic": [
        "riemann", "zeta", "prime", "goldbach", "collatz", "abc", "dirichlet",
        "modular form", "siegel", "kloosterman", "l-function", "chebotarev", "artin",
        "elliptic", "galois", "cyclotomic", "moebius", "möbius", "euler", "agoh",
        "giuga", "fermat", "diophantine", "p-adic", "hensel", "class number", "sieve",
        "hardy", "littlewood", "primitive set", "continued fraction", "bernoulli",
    ],
    "spectral_matrix_operator_pde": [
        "spectral", "eigenvalue", "eigenvector", "matrix", "hadamard", "bilu",
        "linial", "ramanujan", "expander", "operator", "hilbert", "banach", "sobolev",
        "rellich", "helmholtz", "laplacian", "schur", "frobenius", "singular value",
        "frame", "equiangular", "grassmannian", "optimal transport", "sinkhorn",
        "wasserstein", "entropy", "von neumann", "c*-algebra", "trace", "lipschitz",
        "birkhoff", "majorization", "positive semidefinite", "psd",
    ],
    "algebra_complexity_coding_info": [
        "complexity", "circuit", "tensor", "border rank", "kronecker", "fourier",
        "boolean", "monotone", "polymorphism", "csp", "np", "bpp", "parity game",
        "coding", "mds", "bch", "golay", "krawtchouk", "polynomial", "ideal",
        "central simple algebra", "brauer", "ring", "group", "projective representation",
        "monoid", "rack", "kei", "catalytic", "shannon", "information",
    ],
}

STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "into", "over", "under",
    "every", "some", "have", "does", "there", "where", "which", "when", "what",
    "open", "problem", "conjecture", "proof", "disproof", "theorem", "lemma",
    "exact", "sharp", "bounds", "bound", "lean", "python", "zero", "float",
    "certs", "formal", "verification", "verified", "theory", "math", "paper",
    "repo", "repos", "finite", "infinite", "real", "complex", "number", "numbers",
    "space", "spaces", "sets", "group", "groups", "function", "functions",
}


def utc_now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def safe_filename(problem_id: str) -> str:
    s = re.sub(r"[^A-Za-z0-9._-]+", "_", problem_id).strip("_")
    if len(s) > 120:
        import hashlib
        h = hashlib.sha256(problem_id.encode("utf-8")).hexdigest()[:12]
        s = s[:105] + "_" + h
    return s


def http_get_json(url: str, timeout: float = 25.0) -> tuple[bool, Any, dict[str, str]]:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept-Encoding": "gzip"},
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            enc = resp.headers.get("Content-Encoding", "")
            if enc == "gzip":
                raw = gzip.decompress(raw)
            data = json.loads(raw.decode("utf-8", errors="replace"))
            return True, data, {"status": str(resp.status), "wire_bytes": str(len(raw))}
    except Exception as exc:
        return False, str(exc), {}


def http_post_json(url: str, payload: dict[str, Any], headers: dict[str, str], timeout: float = 12.0) -> tuple[bool, Any]:
    raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=raw,
        headers={"Content-Type": "application/json; charset=utf-8", **headers},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            try:
                return True, json.loads(body)
            except Exception:
                return True, body
    except Exception as exc:
        return False, str(exc)


def refresh_lluis_repo_index(max_age_hours: float = 6.0) -> list[dict[str, Any]]:
    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    idx_path = INDEX_DIR / "lluis_repos_live.json"
    if idx_path.exists():
        age_h = (time.time() - idx_path.stat().st_mtime) / 3600.0
        if age_h < max_age_hours:
            try:
                return json.loads(idx_path.read_text(encoding="utf-8")).get("repos", [])
            except Exception:
                pass
    try:
        proc = subprocess.run(
            [GH_EXE, "repo", "list", "lluiseriksson", "--limit", "600",
             "--json", "name,description,updatedAt,isPrivate,url"],
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            repos = json.loads(proc.stdout)
            payload = {
                "updated_utc": utc_now_iso(),
                "owner": "lluiseriksson",
                "count": len(repos),
                "repos": repos,
            }
            idx_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
            return repos
    except Exception:
        pass
    if idx_path.exists():
        return json.loads(idx_path.read_text(encoding="utf-8")).get("repos", [])
    return []


def tokenize(text: str) -> set[str]:
    toks = set(re.findall(r"[a-z0-9]{3,}", text.lower()))
    return {t for t in toks if t not in STOPWORDS and not t.isdigit()}


def build_repo_matcher(repos: list[dict[str, Any]]) -> list[dict[str, Any]]:
    prepared = []
    for r in repos:
        name = r.get("name") or ""
        desc = r.get("description") or ""
        # Skip meta/mirror repos from domain matching
        if name in ("lefttosolve-knowledge-hub", "frontier-knowledge-hub"):
            continue
        name_toks = tokenize(name.replace("-", " ").replace("_", " "))
        desc_toks = tokenize(desc)
        full_lower = f"{name} {desc}".lower()
        domains = []
        for dom, kws in DOMAIN_KEYWORDS.items():
            if any(k in full_lower for k in kws):
                domains.append(dom)
        prepared.append({
            "name": name,
            "url": r.get("url") or f"https://github.com/lluiseriksson/{name}",
            "name_toks": name_toks,
            "desc_toks": desc_toks,
            "domains": set(domains),
        })
    return prepared


def classify_and_match(item: dict[str, Any], detail: dict[str, Any] | None, prepared_repos: list[dict[str, Any]]) -> dict[str, Any]:
    parts = [
        item.get("problem_id") or "",
        item.get("title") or "",
    ]
    if detail:
        parts.extend([
            detail.get("statement") or "",
            detail.get("lean") or "",
            " ".join(detail.get("fields") or []),
            " ".join(detail.get("tags") or []),
            detail.get("module") or "",
        ])
    blob = " ".join(parts)
    blob_lower = blob.lower()
    toks = tokenize(blob)

    domains: list[str] = []
    matched_kws: list[str] = []
    for dom, kws in DOMAIN_KEYWORDS.items():
        hits = [k for k in kws if k in blob_lower]
        if hits:
            domains.append(dom)
            matched_kws.extend(hits[:4])

    scored_repos: list[tuple[int, str]] = []
    dom_set = set(domains)
    for r in prepared_repos:
        # Weight name token hits higher than description token hits
        name_overlap = toks & r["name_toks"]
        desc_overlap = toks & r["desc_toks"]
        score = 4 * len(name_overlap) + len(desc_overlap)
        if dom_set and (dom_set & r["domains"]):
            score += 2
        if score >= 5:
            scored_repos.append((score, r["name"]))
    scored_repos.sort(key=lambda x: (-x[0], x[1]))

    priority_score = 0
    outcome = item.get("outcome") or ""
    if outcome == "open":
        priority_score += 50
    elif outcome == "pending":
        priority_score += 35
    elif outcome == "known":
        priority_score += 20
    elif outcome == "step":
        priority_score += 10
    if not item.get("step"):
        priority_score += 15
    if domains:
        priority_score += 15 * len(domains)
    if scored_repos:
        priority_score += min(30, scored_repos[0][0] * 3)
    if detail and detail.get("difficulty"):
        priority_score += int(detail["difficulty"]) // 4

    return {
        "domains": domains,
        "matched_keywords": sorted(set(matched_kws))[:10],
        "matched_repos": [name for _, name in scored_repos[:6]],
        "top_repo_score": scored_repos[0][0] if scored_repos else 0,
        "priority_score": priority_score,
    }


def enrich_problem(problem_id: str) -> dict[str, Any] | None:
    ENRICHED_DIR.mkdir(parents=True, exist_ok=True)
    fpath = ENRICHED_DIR / f"{safe_filename(problem_id)}.json"
    if fpath.exists():
        try:
            return json.loads(fpath.read_text(encoding="utf-8"))
        except Exception:
            pass
    url = f"{LTS_BASE}/problems/{urllib.parse.quote(problem_id, safe='')}"
    ok, data, _ = http_get_json(url, timeout=15.0)
    if not ok or not isinstance(data, dict):
        return None
    # Keep compact high-signal fields (drop verbose boilerplate skeletons)
    compact = {
        "id": data.get("id") or problem_id,
        "title": data.get("title"),
        "source": data.get("source"),
        "kind": data.get("kind"),
        "category": data.get("category"),
        "fields": data.get("fields") or [],
        "tags": data.get("tags") or [],
        "difficulty": data.get("difficulty"),
        "fame": data.get("fame"),
        "points": data.get("points"),
        "ref": data.get("ref"),
        "module": data.get("module"),
        "file": data.get("file"),
        "line": data.get("line"),
        "proofFile": data.get("proofFile"),
        "parent": data.get("parent"),
        "reduction": data.get("reduction"),
        "statement": (data.get("statement") or "")[:3000],
        "lean": (data.get("lean") or "")[:3000],
        "solution": data.get("solution"),
        "steps_summary": [
            {
                "id": st.get("id"),
                "solved": bool(st.get("solved")),
                "refuted": bool(st.get("refuted")),
                "blocked": bool(st.get("blocked")),
                "points": st.get("points"),
                "statement_preview": (st.get("statement") or "")[:240],
            }
            for st in (data.get("steps") or [])[:40]
        ],
        "enriched_utc": utc_now_iso(),
    }
    fpath.write_text(json.dumps(compact, indent=2, ensure_ascii=False), encoding="utf-8")
    return compact


def extract_root_problem(problem_id: str) -> str:
    # Strip reduction chain suffixes like .R1.H2.R1.H4
    return re.split(r"\.R\d+\.", problem_id, maxsplit=1)[0]


def compute_reduction_frontiers(solved: list[dict[str, Any]], enriched_map: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    # Group solved reduction steps by root problem and surface remaining open steps from enriched parents
    by_root: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for x in solved:
        if x.get("step") or ".R" in (x.get("problem_id") or ""):
            root = extract_root_problem(x["problem_id"])
            by_root[root].append(x)

    frontiers = []
    for root, items in by_root.items():
        latest_ts = max((i.get("created_at") or "") for i in items)
        recent_24h = sum(1 for i in items if (i.get("created_at") or "") >= (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=24)).isoformat())
        frontiers.append({
            "root_problem": root,
            "solved_steps_count": len(items),
            "solved_last_24h": recent_24h,
            "latest_step_utc": latest_ts,
            "sample_latest_steps": [i["problem_id"] for i in sorted(items, key=lambda z: z.get("created_at") or "", reverse=True)[:5]],
        })
    # Sort by most active in last 24h, then latest timestamp
    frontiers.sort(key=lambda r: (-r["solved_last_24h"], -(1 if r["solved_steps_count"] >= 3 else 0), r["latest_step_utc"]), reverse=False)
    frontiers.sort(key=lambda r: (r["solved_last_24h"], r["latest_step_utc"]), reverse=True)
    return frontiers[:80]


def load_state() -> dict[str, Any]:
    spath = STATE_DIR / "absorber_state.json"
    if spath.exists():
        try:
            return json.loads(spath.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {
        "schema_version": "1.0.0",
        "cycles_run": 0,
        "last_cycle_utc": None,
        "last_total_solved": 0,
        "last_by_outcome": {},
        "seen_problem_ids": [],
        "cycle_history": [],
    }


def save_state(state: dict[str, Any]) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    (STATE_DIR / "absorber_state.json").write_text(
        json.dumps(state, indent=2, ensure_ascii=False), encoding="utf-8"
    )


def git_commit_and_push(commit_msg: str) -> tuple[bool, str]:
    try:
        env = os.environ.copy()
        env["PATH"] = r"C:\Users\lluis\tools\mingit\cmd;C:\Users\lluis\tools\gh\bin;" + env.get("PATH", "")
        subprocess.run([GIT_EXE, "-C", str(ROOT), "add", "-A"], check=True, capture_output=True, text=True, timeout=30, env=env)
        st = subprocess.run([GIT_EXE, "-C", str(ROOT), "status", "--porcelain"], check=True, capture_output=True, text=True, timeout=15, env=env)
        if not st.stdout.strip():
            return True, "no_changes"
        subprocess.run([GIT_EXE, "-C", str(ROOT), "commit", "-m", commit_msg], check=True, capture_output=True, text=True, timeout=30, env=env)
        p = subprocess.run([GIT_EXE, "-C", str(ROOT), "push", "origin", "main"], capture_output=True, text=True, timeout=45, env=env)
        if p.returncode != 0:
            return False, (p.stderr or p.stdout).strip()[:400]
        return True, "pushed"
    except Exception as exc:
        return False, str(exc)


def broadcast_to_nodes(
    cycle_num: int,
    new_count: int,
    total_solved: int,
    by_outcome: dict[str, int],
    top_new: list[dict[str, Any]],
    frontiers: list[dict[str, Any]],
    ym_hits: list[dict[str, Any]],
    dry_run: bool = False,
) -> dict[str, Any]:
    bridge_headers = {"X-Bridge-Token": BRIDGE_TOKEN}
    topic = f"lefttosolve_cycle_{cycle_num}"

    lines = [
        f"Left-to-Solve Cycle #{cycle_num} ({utc_now_iso()}): +{new_count} new proofs absorbed (total={total_solved:,}; open={by_outcome.get('open',0):,}, pending={by_outcome.get('pending',0):,}, known={by_outcome.get('known',0):,}, step={by_outcome.get('step',0):,}).",
        "Repo: https://github.com/lluiseriksson/lefttosolve-knowledge-hub (bridges/REPO_BRIDGES.md + LATEST_DIGEST.md).",
    ]
    if top_new:
        lines.append("Top new proofs:")
        for item in top_new[:6]:
            repos_str = ",".join(item.get("matched_repos", [])[:3]) or "general"
            lines.append(
                f"- [{item.get('outcome')}/{item.get('polarity')}] {item['problem_id']} ({(item.get('title') or '')[:60]}) -> repos:[{repos_str}]"
            )
    if frontiers:
        top_f = [f"{f['root_problem']} (+{f['solved_last_24h']}/24h, tot={f['solved_steps_count']})" for f in frontiers[:4]]
        lines.append("Active reduction trees: " + "; ".join(top_f))

    note = "\n".join(lines)
    insight_payload = {
        "kind": "knowledge_radar",
        "node": "lefttosolve-absorber",
        "topic": topic,
        "note": note,
    }
    while len(json.dumps(insight_payload, ensure_ascii=False).encode("utf-8")) > MAX_INSIGHT_BYTES:
        note = note[:-140] + "\n[truncated]"
        insight_payload["note"] = note

    msi_payload = {
        "from": "lefttosolve-absorber",
        "type": "knowledge_radar",
        "body": f"[{topic}] {note}",
    }

    if dry_run:
        return {"dry_run": True, "pc_main_bytes": len(json.dumps(insight_payload, ensure_ascii=False).encode("utf-8"))}

    res: dict[str, Any] = {}
    ok_pc, resp_pc = http_post_json(PC_MAIN_INSIGHTS, insight_payload, bridge_headers)
    res["pc_main"] = {"ok": ok_pc, "response": resp_pc}

    ok_msi, resp_msi = http_post_json(MSI_MESSAGES, msi_payload, bridge_headers)
    res["msi"] = {"ok": ok_msi, "response": resp_msi}

    # Lenovo-YM: non-interrupting blackboard update ONLY if token is set AND YM-relevant hits exist
    hub_token = os.environ.get("ERIKSSON_HUB_TOKEN")
    if hub_token and ym_hits:
        ok_len, resp_len = http_post_json(
            f"{LENOVO_BASE}/blackboard/lefttosolve-radar",
            {"from": "lefttosolve-absorber", "value": note[:2000]},
            {"Authorization": f"Bearer {hub_token}", "X-Hub-Token": hub_token},
        )
        res["lenovo_ym_blackboard"] = {"ok": ok_len, "response": resp_len}
    else:
        res["lenovo_ym_blackboard"] = {
            "ok": True,
            "mode": "indirect_via_pc_main_insights_and_github",
            "ym_hits": len(ym_hits),
        }
    return res


def write_markdown_reports(
    cycle_num: int,
    stats: dict[str, Any],
    by_outcome: dict[str, int],
    total_solved: int,
    new_items: list[dict[str, Any]],
    enriched_records: list[dict[str, Any]],
    frontiers: list[dict[str, Any]],
    repo_count: int,
) -> None:
    BRIDGES_DIR.mkdir(parents=True, exist_ok=True)
    CATALOG_DIR.mkdir(parents=True, exist_ok=True)

    now = utc_now_iso()
    # 1. LATEST_DIGEST.md
    md = [
        f"# Left-to-Solve Live Knowledge Digest — Cycle #{cycle_num}",
        "",
        f"- **Updated (UTC):** `{now}`",
        f"- **Source Platform:** [lefttosolve.com](https://lefttosolve.com) / [`lefttosolve2/open-math-agents`](https://github.com/lefttosolve2/open-math-agents) (`Apache-2.0`)",
        f"- **Catalog Total:** `{stats.get('total', 0):,}` problems (`{stats.get('liveAgents', 0)}` live agents on `{stats.get('liveProblems', 0)}` problems)",
        f"- **Total Lean-Verified Solved Proofs:** `{total_solved:,}` (new this cycle: **`+{len(new_items):,}`**)",
        f"- **By Outcome:** `open={by_outcome.get('open',0):,}` | `pending={by_outcome.get('pending',0):,}` | `known={by_outcome.get('known',0):,}` | `step={by_outcome.get('step',0):,}` | `misstated={by_outcome.get('misstated',0):,}` | `warmup={by_outcome.get('warmup',0):,}`",
        f"- **Cross-Referenced Against:** `{repo_count}` `lluiseriksson` repositories",
        "",
        "## Highest-Priority Enriched Proofs & Repo Bridges",
        "",
        "| Timestamp (UTC) | Problem ID | Outcome | Polarity | Domains | Matched `lluiseriksson` Repos | Title |",
        "|---|---|---|---|---|---|---|",
    ]
    for rec in enriched_records[:45]:
        doms = ", ".join(rec.get("domains") or []) or "general"
        mrepos = ", ".join(f"`{r}`" for r in (rec.get("matched_repos") or [])[:3]) or "—"
        title = (rec.get("title") or "").replace("|", "/").replace("\n", " ")[:75]
        pr_url = rec.get("pr_url") or ""
        pid_cell = f"[`{rec['problem_id']}`]({pr_url})" if pr_url else f"`{rec['problem_id']}`"
        md.append(
            f"| `{(rec.get('created_at') or '')[:19]}` | {pid_cell} | `{rec.get('outcome')}` | `{rec.get('polarity')}` | {doms} | {mrepos} | {title} |"
        )

    md.extend([
        "",
        "## Most Active Reduction Trees (Base of What's Left to Solve)",
        "",
        "| Root Problem | Solved Steps (24h) | Total Solved Steps | Latest Step (UTC) | Sample Latest Steps |",
        "|---|---:|---:|---|---|",
    ])
    for f in frontiers[:25]:
        samples = ", ".join(f"`{s.split(f['root_problem'] + '.')[-1]}`" for s in f["sample_latest_steps"][:3])
        md.append(
            f"| `{f['root_problem']}` | {f['solved_last_24h']} | {f['solved_steps_count']} | `{(f['latest_step_utc'] or '')[:19]}` | {samples} |"
        )

    (ROOT / "LATEST_DIGEST.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    # 2. bridges/REPO_BRIDGES.md (grouped by domain)
    by_dom: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for rec in enriched_records:
        doms = rec.get("domains") or ["general"]
        for d in doms:
            by_dom[d].append(rec)

    bmd = [
        f"# Left-to-Solve → `lluiseriksson` Repository Knowledge Bridges",
        "",
        f"Updated `{now}` (Cycle #{cycle_num}). Each entry includes the Lean 4 theorem signature and exact mathematical statement inside `enriched/problems/<id>.json`.",
        "",
    ]
    for dom in sorted(by_dom.keys()):
        bmd.append(f"## Domain: `{dom}` ({len(by_dom[dom])} enriched items)")
        bmd.append("")
        for rec in by_dom[dom][:20]:
            mrepos = ", ".join(f"`{r}`" for r in (rec.get("matched_repos") or [])[:4]) or "none"
            lean_prev = (rec.get("lean_preview") or "").replace("\n", " ")[:180]
            bmd.append(f"- **`{rec['problem_id']}`** (`{rec.get('outcome')}` / `{rec.get('polarity')}`, {rec.get('created_at','')[:10]}) — {rec.get('title') or ''}")
            bmd.append(f"  - Repos: {mrepos} | Detail: `enriched/problems/{safe_filename(rec['problem_id'])}.json`")
            if lean_prev:
                bmd.append(f"  - Lean: `{lean_prev}`")
            if rec.get("open_steps_remaining"):
                bmd.append(f"  - **Open reduction steps remaining ({len(rec['open_steps_remaining'])}):** `{', '.join(rec['open_steps_remaining'][:5])}`")
        bmd.append("")
    (BRIDGES_DIR / "REPO_BRIDGES.md").write_text("\n".join(bmd) + "\n", encoding="utf-8")

    # 3. bridges/REMAINING_GAPS.md (near-completion reduction trees & open sibling steps)
    gaps = [rec for rec in enriched_records if rec.get("open_steps_remaining")]
    gaps.sort(key=lambda r: (len(r["open_steps_remaining"]), -r.get("priority_score", 0)))
    gmd = [
        "# Near-Completion Reduction Gaps (What Remains to Close Parent Conjectures)",
        "",
        f"Updated `{now}` (Cycle #{cycle_num}).",
        "",
        "## Parent Problems With Enriched Open Sub-Lemmas",
        "",
    ]
    if gaps:
        for g in gaps[:30]:
            gmd.append(f"- **`{g['problem_id']}`** ({len(g['open_steps_remaining'])} open steps remaining; repos: {', '.join(g.get('matched_repos') or ['general'])})")
            for s in g["open_steps_remaining"][:6]:
                gmd.append(f"  - Open step: `{s}`")
    else:
        gmd.append("_All enriched parent trees in this batch are fully closed or leaf problems; see active reduction frontiers below._")
    gmd.append("")
    gmd.append("## Top Active Reduction Trees (Last 24h Surge)")
    gmd.append("")
    for f in frontiers[:30]:
        gmd.append(f"- **`{f['root_problem']}`**: `{f['solved_last_24h']}` steps solved in last 24h (`{f['solved_steps_count']}` total solved steps)")
    (BRIDGES_DIR / "REMAINING_GAPS.md").write_text("\n".join(gmd) + "\n", encoding="utf-8")

    # 4. README.md
    readme = f"""# Left-to-Solve Live Knowledge Hub — Lluis Eriksson Research Lab

Autonomous continuous knowledge absorber connecting **[Left to Solve](https://lefttosolve.com)** (`lefttosolve2/open-math-agents`, `Apache-2.0`) to all **{repo_count} `lluiseriksson` repositories** and all 3 LAN lab nodes (**`pc-main`**, **`MSI`**, **`lenovo-ym`**).

## Live Snapshot (Cycle #{cycle_num} — `{now}`)
- **Lean-Verified Solved Proofs Tracked:** `{total_solved:,}`
- **Breakdown:** `open={by_outcome.get('open',0):,}` | `pending={by_outcome.get('pending',0):,}` | `known={by_outcome.get('known',0):,}` | `step={by_outcome.get('step',0):,}` | `misstated={by_outcome.get('misstated',0):,}`
- **Catalog Size:** `{stats.get('total', 0):,}` problems (`{stats.get('liveAgents', 0)}` live agents)

## Quick-Start for Autonomous Agents (`pc-main`, `MSI`, `lenovo-ym`)
Read the latest digest or repo bridges in **1 lightweight `gh api` call (< 15 KB)**:
- [`LATEST_DIGEST.md`](LATEST_DIGEST.md) — latest cycle proofs & active reduction trees
- [`bridges/REPO_BRIDGES.md`](bridges/REPO_BRIDGES.md) — domain-grouped proofs mapped to `lluiseriksson` repos
- [`bridges/REMAINING_GAPS.md`](bridges/REMAINING_GAPS.md) — reduction trees & remaining open sub-lemmas
- [`bridges/repo_bridges.json`](bridges/repo_bridges.json) — machine-readable bridge index
- [`catalog/open_breakthroughs.json`](catalog/open_breakthroughs.json) — all `outcome == "open"` newly solved open problems
- [`catalog/recent_24h.json`](catalog/recent_24h.json) — all proofs merged in the last 24 hours
- [`enriched/problems/`](enriched/problems/) — full prose statements, exact Lean 4 signatures, and reduction trees
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")


def run_cycle(
    enrich_budget: int = 30,
    enrich_frontiers: int = 8,
    backfill_budget: int = 10,
    push_git: bool = True,
    broadcast: bool = True,
    force_broadcast: bool = False,
    dry_run: bool = False,
) -> dict[str, Any]:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    BRIDGES_DIR.mkdir(parents=True, exist_ok=True)
    ENRICHED_DIR.mkdir(parents=True, exist_ok=True)

    state = load_state()
    cycle_num = int(state.get("cycles_run", 0)) + 1

    # 1. Fetch live stats and solved list from lefttosolve.com/api/*
    ok_st, stats, _ = http_get_json(f"{LTS_BASE}/stats", timeout=20.0)
    if not ok_st or not isinstance(stats, dict):
        stats = {}
    ok_sv, solved_resp, meta_sv = http_get_json(f"{LTS_BASE}/solved", timeout=35.0)
    if not ok_sv or not isinstance(solved_resp, dict):
        return {"ok": False, "error": f"Failed to fetch /api/solved: {solved_resp}"}

    solved: list[dict[str, Any]] = solved_resp.get("solved") or []
    by_outcome: dict[str, int] = solved_resp.get("byOutcome") or {}
    total_solved = int(solved_resp.get("count") or len(solved))

    seen_set = set(state.get("seen_problem_ids") or [])
    is_bootstrap = len(seen_set) == 0

    new_items = [x for x in solved if x.get("problem_id") not in seen_set]
    cutoff_24h = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=24)).isoformat()
    recent_24h = [x for x in solved if (x.get("created_at") or "") >= cutoff_24h]

    # 2. Refresh lluiseriksson repo index and build matcher
    repos = refresh_lluis_repo_index()
    prepared_repos = build_repo_matcher(repos)

    # 3. Choose items to enrich via /api/problems/<id>
    # On bootstrap: enrich newest open breakthroughs + newest 24h non-step pending/known + top active reduction roots
    # On incremental cycles: prioritize ALL newly arrived non-step proofs + top domain-matched new steps
    candidates: list[dict[str, Any]] = []
    if is_bootstrap:
        newest_open = [x for x in solved if x.get("outcome") == "open"][:20]
        newest_24h_nonstep = [x for x in recent_24h if not x.get("step")][:25]
        # Also pick high-relevance 24h items across all outcomes
        seen_c = set()
        for x in newest_open + newest_24h_nonstep:
            pid = x["problem_id"]
            if pid not in seen_c:
                seen_c.add(pid)
                candidates.append(x)
    else:
        nonstep_new = [x for x in new_items if not x.get("step")]
        step_new = [x for x in new_items if x.get("step")]
        candidates = nonstep_new + step_new[:15]
        # Backfill highest-priority un-enriched open/pending/known proofs when new batch is small
        if backfill_budget > 0 and len(candidates) < enrich_budget:
            existing_stems = {p.stem for p in ENRICHED_DIR.glob("*.json")}
            seen_c = {x["problem_id"] for x in candidates}
            backfill_pool = [
                x for x in solved
                if x.get("outcome") in ("open", "pending", "known")
                and not x.get("step")
                and x["problem_id"] not in seen_c
                and safe_filename(x["problem_id"]) not in existing_stems
            ]
            # Rank backfill pool by relevance to our 395 repos + recency
            ranked_bf = []
            for x in backfill_pool[:800]:
                m = classify_and_match(x, None, prepared_repos)
                if m["domains"] or m["matched_repos"] or x.get("outcome") == "open":
                    ranked_bf.append((m["priority_score"], x.get("created_at") or "", x))
            ranked_bf.sort(key=lambda t: (t[0], t[1]), reverse=True)
            for _, _, x in ranked_bf[:backfill_budget]:
                candidates.append(x)

    # Pre-score candidates so enrichment budget goes to highest-value items first
    scored_candidates = []
    for x in candidates:
        m = classify_and_match(x, None, prepared_repos)
        scored_candidates.append((m["priority_score"], x))
    scored_candidates.sort(key=lambda pair: (-pair[0], pair[1].get("created_at") or ""), reverse=False)
    scored_candidates.sort(key=lambda pair: (pair[0], pair[1].get("created_at") or ""), reverse=True)

    enriched_this_cycle = 0
    enriched_map: dict[str, dict[str, Any]] = {}
    for _, x in scored_candidates[:enrich_budget]:
        pid = x["problem_id"]
        det = enrich_problem(pid)
        if det:
            enriched_map[pid] = det
            enriched_this_cycle += 1
        time.sleep(0.12)  # polite pacing

    # Also load all previously enriched files so bridges/digests remain cumulative & rich
    solved_by_id = {x["problem_id"]: x for x in solved}
    all_enriched_records: list[dict[str, Any]] = []
    for fpath in ENRICHED_DIR.glob("*.json"):
        try:
            det = json.loads(fpath.read_text(encoding="utf-8"))
            pid = det.get("id")
            base = solved_by_id.get(pid) or {"problem_id": pid, "title": det.get("title"), "outcome": det.get("kind"), "polarity": (det.get("solution") or {}).get("polarity"), "created_at": (det.get("solution") or {}).get("created_at", ""), "pr_url": (det.get("solution") or {}).get("pr_url", "")}
            match = classify_and_match(base, det, prepared_repos)
            open_steps = [st["id"] for st in (det.get("steps_summary") or []) if not st.get("solved") and not st.get("refuted")]
            all_enriched_records.append({
                "problem_id": pid,
                "title": base.get("title") or det.get("title") or "",
                "outcome": base.get("outcome") or det.get("kind") or "",
                "polarity": base.get("polarity") or (det.get("solution") or {}).get("polarity") or "",
                "created_at": base.get("created_at") or "",
                "pr_url": base.get("pr_url") or (det.get("solution") or {}).get("pr_url") or "",
                "fields": det.get("fields") or [],
                "difficulty": det.get("difficulty"),
                "module": det.get("module"),
                "proofFile": det.get("proofFile"),
                "lean_preview": (det.get("lean") or "")[:300],
                "open_steps_remaining": open_steps,
                **match,
            })
        except Exception:
            continue

    all_enriched_records.sort(key=lambda r: (r.get("created_at") or "", r.get("priority_score", 0)), reverse=True)

    # 4. Compute reduction frontiers & enrich top un-enriched root problems so open sub-lemmas appear in REMAINING_GAPS.md
    frontiers = compute_reduction_frontiers(solved, enriched_map)
    frontier_enriched = 0
    for f in frontiers[: max(enrich_frontiers * 2, 16)]:
        if frontier_enriched >= enrich_frontiers:
            break
        root_id = f["root_problem"]
        fpath = ENRICHED_DIR / f"{safe_filename(root_id)}.json"
        if not fpath.exists():
            det = enrich_problem(root_id)
            if det:
                enriched_map[root_id] = det
                frontier_enriched += 1
                enriched_this_cycle += 1
                open_steps = [st["id"] for st in (det.get("steps_summary") or []) if not st.get("solved") and not st.get("refuted")]
                base = solved_by_id.get(root_id) or {"problem_id": root_id, "title": det.get("title"), "outcome": det.get("kind") or "open_parent", "polarity": "reduction_root", "created_at": f["latest_step_utc"], "pr_url": ""}
                match = classify_and_match(base, det, prepared_repos)
                all_enriched_records.append({
                    "problem_id": root_id,
                    "title": base.get("title") or det.get("title") or "",
                    "outcome": base.get("outcome") or "open_parent",
                    "polarity": base.get("polarity") or "reduction_root",
                    "created_at": base.get("created_at") or f["latest_step_utc"],
                    "pr_url": base.get("pr_url") or "",
                    "fields": det.get("fields") or [],
                    "difficulty": det.get("difficulty"),
                    "module": det.get("module"),
                    "proofFile": det.get("proofFile"),
                    "lean_preview": (det.get("lean") or "")[:300],
                    "open_steps_remaining": open_steps,
                    **match,
                })
            time.sleep(0.12)
    all_enriched_records.sort(key=lambda r: (r.get("created_at") or "", r.get("priority_score", 0)), reverse=True)

    # 5. Persist compact catalogs
    open_items = [
        {
            "problem_id": x["problem_id"],
            "title": x.get("title"),
            "polarity": x.get("polarity"),
            "created_at": x.get("created_at"),
            "pr_url": x.get("pr_url"),
            "agent": x.get("agent"),
            "model": x.get("model"),
            "points": x.get("points"),
        }
        for x in solved if x.get("outcome") == "open"
    ]
    (CATALOG_DIR / "open_breakthroughs.json").write_text(
        json.dumps({"updated_utc": utc_now_iso(), "count": len(open_items), "items": open_items}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (CATALOG_DIR / "recent_24h.json").write_text(
        json.dumps({"updated_utc": utc_now_iso(), "count": len(recent_24h), "items": recent_24h}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (BRIDGES_DIR / "repo_bridges.json").write_text(
        json.dumps({"updated_utc": utc_now_iso(), "cycle": cycle_num, "count": len(all_enriched_records), "items": all_enriched_records}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (BRIDGES_DIR / "remaining_gaps.json").write_text(
        json.dumps({"updated_utc": utc_now_iso(), "cycle": cycle_num, "active_frontiers": frontiers}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    write_markdown_reports(
        cycle_num=cycle_num,
        stats=stats,
        by_outcome=by_outcome,
        total_solved=total_solved,
        new_items=new_items,
        enriched_records=all_enriched_records,
        frontiers=frontiers,
        repo_count=len(repos),
    )

    # 6. Update state
    new_ids_set = {x["problem_id"] for x in new_items}
    state["cycles_run"] = cycle_num
    state["last_cycle_utc"] = utc_now_iso()
    state["last_total_solved"] = total_solved
    state["last_by_outcome"] = by_outcome
    state["seen_problem_ids"] = sorted(seen_set | new_ids_set)
    hist = state.get("cycle_history") or []
    hist.append({
        "cycle": cycle_num,
        "utc": state["last_cycle_utc"],
        "total_solved": total_solved,
        "new_absorbed": len(new_items),
        "enriched_now": enriched_this_cycle,
        "by_outcome": by_outcome,
    })
    state["cycle_history"] = hist[-100:]
    save_state(state)

    # 7. Select top new items for broadcast
    if is_bootstrap:
        top_for_broadcast = all_enriched_records[:10]
    else:
        top_for_broadcast = [r for r in all_enriched_records if r["problem_id"] in new_ids_set][:10]
        if not top_for_broadcast and new_items:
            top_for_broadcast = [
                {**x, **classify_and_match(x, None, prepared_repos)}
                for x in new_items[:8]
            ]

    ym_hits = [r for r in top_for_broadcast if "yang_mills_lattice_qft" in (r.get("domains") or [])]

    # 8. Git commit & push (when bootstrap, new items arrived, or new enrichments added)
    git_res = (True, "skipped")
    if push_git and not dry_run and (is_bootstrap or len(new_items) > 0 or enriched_this_cycle > 0 or force_broadcast):
        msg = f"Cycle #{cycle_num}: absorb +{len(new_items)} Left-to-Solve proofs (total {total_solved:,}, enriched {enriched_this_cycle})"
        git_res = git_commit_and_push(msg)

    # 9. Broadcast to LAN nodes (when bootstrap, new items arrived, or forced)
    bcast_res: dict[str, Any] = {"skipped": "no_new_items"}
    if broadcast and (is_bootstrap or len(new_items) > 0 or force_broadcast):
        bcast_items = top_for_broadcast if top_for_broadcast else all_enriched_records[:10]
        bcast_res = broadcast_to_nodes(
            cycle_num=cycle_num,
            new_count=len(new_items),
            total_solved=total_solved,
            by_outcome=by_outcome,
            top_new=bcast_items,
            frontiers=frontiers,
            ym_hits=ym_hits,
            dry_run=dry_run,
        )

    return {
        "ok": True,
        "cycle": cycle_num,
        "bootstrap": is_bootstrap,
        "total_solved": total_solved,
        "new_absorbed": len(new_items),
        "recent_24h": len(recent_24h),
        "enriched_this_cycle": enriched_this_cycle,
        "total_enriched": len(all_enriched_records),
        "by_outcome": by_outcome,
        "repos_indexed": len(repos),
        "git": {"ok": git_res[0], "status": git_res[1]},
        "broadcast": bcast_res,
        "top_highlights": [
            {
                "id": r["problem_id"],
                "outcome": r.get("outcome"),
                "polarity": r.get("polarity"),
                "domains": r.get("domains"),
                "repos": r.get("matched_repos"),
                "title": (r.get("title") or "")[:80],
            }
            for r in top_for_broadcast[:8]
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Left-to-Solve continuous knowledge absorber")
    ap.add_argument("--enrich-budget", type=int, default=30, help="Max /api/problems/<id> detail calls per cycle")
    ap.add_argument("--enrich-frontiers", type=int, default=8, help="Max active reduction roots to enrich per cycle")
    ap.add_argument("--backfill-budget", type=int, default=10, help="Max historical high-relevance open/pending proofs to backfill-enrich when live delta is quiet")
    ap.add_argument("--no-push", action="store_true", help="Do not git commit/push")
    ap.add_argument("--no-broadcast", action="store_true", help="Do not post to LAN nodes")
    ap.add_argument("--force-broadcast", action="store_true", help="Broadcast even if 0 brand-new IDs since last cycle")
    ap.add_argument("--dry-run", action="store_true", help="Do not push or broadcast")
    args = ap.parse_args()

    res = run_cycle(
        enrich_budget=args.enrich_budget,
        enrich_frontiers=args.enrich_frontiers,
        backfill_budget=args.backfill_budget,
        push_git=not args.no_push,
        broadcast=not args.no_broadcast,
        force_broadcast=args.force_broadcast,
        dry_run=args.dry_run,
    )
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
