#!/usr/bin/env python3
"""
Multi-Platform Lean 4 & Open-Math Knowledge Absorber for Lluis Eriksson Research Lab.

Integrates zero-auth live feeds from sibling mathematical formalization platforms
into `lefttosolve-knowledge-hub` and broadcasts compact briefings to LAN nodes:
  1. Prove2Me / Formalpedia (prove2me/formalpedia + prove2me/or-formalization-drive)
  2. Palomar Registry (https://data.palomar-registry.org/api/v1/results)
  3. Erdős Problems Database (teorth/erdosproblems data/problems.yaml)
  4. DeepMind Formal Papers / PaperLib & Formal Conjectures

Zero third-party dependencies (pure Python stdlib); reuses repo matcher and
LAN broadcasters from `absorb_lefttosolve.py`.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import absorb_lefttosolve as base

ROOT = base.ROOT
STATE_DIR = base.STATE_DIR
CATALOG_DIR = base.CATALOG_DIR
BRIDGES_DIR = base.BRIDGES_DIR

PLATFORMS_STATE_PATH = STATE_DIR / "platforms_state.json"
USER_AGENT = "airr-multiplatform-absorber/1.0 (lluiseriksson)"

FORMALPEDIA_MANIFEST = "https://raw.githubusercontent.com/prove2me/formalpedia/main/MANIFEST.json"
FORMALPEDIA_ENV_API = "https://api.github.com/repos/prove2me/formalpedia/contents/envs/{env}"
FORMALPEDIA_RAW = "https://raw.githubusercontent.com/prove2me/formalpedia/main/envs/{env}/{fname}"
OR_DRIVE_MILESTONES = "https://raw.githubusercontent.com/prove2me/or-formalization-drive/main/milestones.json"
PALOMAR_RESULTS = "https://data.palomar-registry.org/api/v1/results?order=updated"
ERDOS_PROBLEMS_YAML = "https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml"
FORMAL_PAPERS_YAML = "https://raw.githubusercontent.com/google-deepmind/formal-papers/main/formalization.yaml"
FORMAL_PAPERS_COMMITS = "https://api.github.com/repos/google-deepmind/formal-papers/commits?per_page=15"
FORMAL_CONJ_COMMITS = "https://api.github.com/repos/google-deepmind/formal-conjectures/commits?per_page=15"


def http_get_text(url: str, timeout: float = 25.0, max_bytes: int | None = None) -> tuple[bool, str]:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "application/json, text/plain, */*"},
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read(max_bytes) if max_bytes is not None else resp.read()
            return True, raw.decode("utf-8", errors="replace")
    except Exception as exc:
        return False, str(exc)


def http_get_sample_lines(url: str, max_bytes: int = 1_600_000, timeout: float = 25.0) -> list[str]:
    """Stream up to `max_bytes` from a large JSONL shard (complete lines only, zero Range 416 issues)."""
    req = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT},
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read(max_bytes).decode("utf-8", errors="replace")
            lines = raw.splitlines()
            if len(lines) > 1 and not raw.endswith("\n"):
                lines = lines[:-1]
            return [ln for ln in lines if ln.strip()]
    except Exception:
        return []


def parse_erdos_problems_yaml(text: str) -> list[dict[str, Any]]:
    """Zero-dependency deterministic parser for teorth/erdosproblems data/problems.yaml."""
    items: list[dict[str, Any]] = []
    cur: dict[str, Any] | None = None
    section: str | None = None

    def _clean(val: str) -> str:
        val = val.strip()
        if len(val) >= 2 and ((val[0] == '"' and val[-1] == '"') or (val[0] == "'" and val[-1] == "'")):
            return val[1:-1]
        return val

    def _parse_list(val: str) -> list[str]:
        val = val.strip()
        if not (val.startswith("[") and val.endswith("]")):
            return [_clean(val)] if val else []
        inner = val[1:-1].strip()
        if not inner:
            return []
        return [_clean(part) for part in inner.split(",") if _clean(part)]

    for raw in text.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith("- number:"):
            if cur:
                items.append(cur)
            cur = {"number": _clean(raw.split(":", 1)[1]), "tags": [], "oeis": []}
            section = None
            continue
        if cur is None:
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        stripped = raw.strip()
        if indent == 2 and ":" in stripped:
            k, v = stripped.split(":", 1)
            k = k.strip()
            v = v.strip()
            if not v:
                section = k
                if k not in cur:
                    cur[k] = {}
            else:
                section = None
                if k in ("tags", "oeis"):
                    cur[k] = _parse_list(v)
                else:
                    cur[k] = _clean(v)
        elif indent == 4 and section and ":" in stripped and isinstance(cur.get(section), dict):
            sk, sv = stripped.split(":", 1)
            cur[section][sk.strip()] = _clean(sv)
    if cur:
        items.append(cur)
    return items


def fetch_formalpedia(prepared_repos: list[dict[str, Any]], max_items_per_env: int = 800) -> dict[str, Any]:
    """Ingest Formalpedia MANIFEST, newest shards across environments, and OR Drive milestones."""
    ok_m, manifest, _ = base.http_get_json(FORMALPEDIA_MANIFEST, timeout=20.0)
    if not ok_m or not isinstance(manifest, dict):
        return {"ok": False, "error": str(manifest)}

    envs = manifest.get("environments") or []
    records: list[dict[str, Any]] = []
    open_targets: list[dict[str, Any]] = []
    sketch_targets: list[dict[str, Any]] = []
    env_summaries: list[dict[str, Any]] = []

    for env in envs:
        edir = env.get("dir")
        if not edir:
            continue
        env_summaries.append({
            "dir": edir,
            "toolchain": env.get("toolchain"),
            "theorems": env.get("theorems", 0),
            "definitions": env.get("definitions", 0),
            "solutions": env.get("solutions", 0),
            "edges": env.get("edges", 0),
        })
        # Find newest index-NNN.jsonl shard for this environment
        ok_list, listing, _ = base.http_get_json(FORMALPEDIA_ENV_API.format(env=edir), timeout=15.0)
        shards = []
        if ok_list and isinstance(listing, list):
            shards = sorted(x["name"] for x in listing if isinstance(x, dict) and re.match(r"^index-\d+\.jsonl$", x.get("name", "")))
        target_shard = shards[-1] if shards else "index-000.jsonl"
        lines = http_get_sample_lines(FORMALPEDIA_RAW.format(env=edir, fname=target_shard), max_bytes=1_600_000)
        parsed = []
        for ln in lines[:max_items_per_env]:
            try:
                parsed.append(json.loads(ln))
            except Exception:
                continue

        for row in parsed:
            st = row.get("status") or ""
            sols = row.get("solutions") or []
            has_sketch = any(s.get("status") == "SKETCH_ACCEPTED" for s in sols)
            fake_item = {
                "problem_id": f"prove2me:{row.get('theorem_name') or row.get('id')}",
                "title": f"{row.get('title') or ''} {row.get('theorem_name') or ''} {row.get('source') or ''}",
                "outcome": "open" if st == "Open" else ("step" if has_sketch else "known"),
                "step": has_sketch,
            }
            match = base.classify_and_match(fake_item, None, prepared_repos)
            entry = {
                "platform": "prove2me_formalpedia",
                "env": edir,
                "id": row.get("id"),
                "theorem_name": row.get("theorem_name") or "",
                "title": (row.get("title") or "")[:180],
                "status": st,
                "has_sketch": has_sketch,
                "author": row.get("author") or "",
                "source": row.get("source") or "",
                "url": row.get("url") or "",
                "statement_path": row.get("statement_path") or "",
                "created_at": row.get("created_at") or "",
                **match,
            }
            if st == "Open":
                open_targets.append(entry)
            if has_sketch:
                sketch_targets.append(entry)
            if st in ("Open", "Proved", "Disproved") and (match["matched_repos"] or match["domains"] or st == "Open" or has_sketch):
                records.append(entry)

    # Also summarize Prove2Me OR Formalization Drive milestones
    ok_or, or_data, _ = base.http_get_json(OR_DRIVE_MILESTONES, timeout=20.0)
    or_missions_count = 0
    or_unlinked_milestones = 0
    or_samples: list[dict[str, Any]] = []
    if ok_or and isinstance(or_data, dict):
        missions = or_data.get("missions") or {}
        if isinstance(missions, dict):
            or_missions_count = len(missions)
            for mid, mobj in list(missions.items())[:80]:
                if not isinstance(mobj, dict):
                    continue
                mstones = mobj.get("milestones") or []
                unlinked = sum(1 for ms in mstones if isinstance(ms, dict) and not ms.get("theorem"))
                or_unlinked_milestones += unlinked
                if len(or_samples) < 12:
                    or_samples.append({
                        "mission_id": mid,
                        "name": (mobj.get("name") or "")[:100],
                        "milestones": len(mstones),
                        "unlinked": unlinked,
                    })

    records.sort(key=lambda r: (r["priority_score"], r.get("created_at") or ""), reverse=True)
    open_targets.sort(key=lambda r: (r["priority_score"], r.get("created_at") or ""), reverse=True)
    sketch_targets.sort(key=lambda r: (r["priority_score"], r.get("created_at") or ""), reverse=True)

    return {
        "ok": True,
        "generated_at": manifest.get("generated_at"),
        "environments": env_summaries,
        "total_theorems": sum(e["theorems"] for e in env_summaries),
        "total_definitions": sum(e["definitions"] for e in env_summaries),
        "total_edges": sum(e["edges"] for e in env_summaries),
        "sampled_matched_records": records[:120],
        "open_targets": open_targets[:80],
        "sketch_targets": sketch_targets[:50],
        "or_drive": {
            "missions": or_missions_count,
            "unlinked_milestones_sampled": or_unlinked_milestones,
            "sample_missions": or_samples,
        },
    }


def fetch_palomar(prepared_repos: list[dict[str, Any]], max_pages: int = 4) -> dict[str, Any]:
    """Ingest recent peer-verified Lean 4 preprints from data.palomar-registry.org."""
    entries: list[dict[str, Any]] = []
    totals: dict[str, Any] = {}
    url = PALOMAR_RESULTS

    for _ in range(max_pages):
        ok, data, _ = base.http_get_json(url, timeout=20.0)
        if not ok or not isinstance(data, dict):
            break
        if not totals:
            totals = data.get("totals") or {}
        for item in data.get("entries") or []:
            thm_names = (item.get("formalization") or {}).get("theorem_names") or []
            src_repo = (item.get("source") or {}).get("repository") or ""
            trust_obj = item.get("trust") or {}
            trust_level = trust_obj.get("level") if isinstance(trust_obj, dict) else str(trust_obj)
            title = item.get("title") or ""
            title_blob = f"{title} {item.get('abstract') or ''} {' '.join(thm_names)}"
            fake_item = {
                "problem_id": f"palomar:{item.get('id') or ''}",
                "title": title_blob,
                "outcome": "known",
                "step": False,
            }
            match = base.classify_and_match(fake_item, None, prepared_repos)
            entries.append({
                "platform": "palomar",
                "id": item.get("id") or "",
                "title": title[:160],
                "arxiv_cats": (item.get("classification") or {}).get("arxiv") or [],
                "repository": src_repo,
                "trust": trust_level or "unknown",
                "published_at": item.get("published_at") or "",
                "abstract": (item.get("abstract") or "").replace("\n", " ")[:280],
                "theorem_names": thm_names[:6],
                **match,
            })
        nxt = data.get("next")
        if not nxt:
            break
        url = f"{PALOMAR_RESULTS}&cursor={urllib.parse.quote(str(nxt), safe='')}"

    entries.sort(key=lambda r: (r.get("published_at") or "", r["priority_score"]), reverse=True)
    return {
        "ok": bool(entries) or bool(totals),
        "totals": totals,
        "fetched_count": len(entries),
        "entries": entries,
    }


def fetch_erdos_problems(prepared_repos: list[dict[str, Any]]) -> dict[str, Any]:
    """Parse teorth/erdosproblems data/problems.yaml and surface open high-prize / bridge targets."""
    ok, raw = http_get_text(ERDOS_PROBLEMS_YAML, timeout=25.0)
    if not ok:
        return {"ok": False, "error": raw}

    parsed = parse_erdos_problems_yaml(raw)
    counts: dict[str, int] = {}
    open_high_value: list[dict[str, Any]] = []
    open_with_lean_pr: list[dict[str, Any]] = []

    for row in parsed:
        inf = ((row.get("informal_status") or {}) if isinstance(row.get("informal_status"), dict) else {}).get("state") or "unknown"
        fmt = ((row.get("formal_status") or {}) if isinstance(row.get("formal_status"), dict) else {}).get("state") or ""
        fmt_url = ((row.get("formal_status") or {}) if isinstance(row.get("formal_status"), dict) else {}).get("url") or ""
        counts[inf] = counts.get(inf, 0) + 1

        prize_str = str(row.get("prize") or "")
        prize_num = 0
        m_p = re.search(r"(\d+)", prize_str.replace(",", ""))
        if m_p:
            prize_num = int(m_p.group(1))

        if inf == "open":
            tags = row.get("tags") or []
            fake_item = {
                "problem_id": f"Erdos{row['number']}",
                "title": f"Erdos {row['number']} {' '.join(tags)} {' '.join(row.get('oeis') or [])}",
                "outcome": "open",
                "step": False,
            }
            match = base.classify_and_match(fake_item, None, prepared_repos)
            rec = {
                "platform": "erdosproblems",
                "number": row["number"],
                "prize": prize_str,
                "prize_usd": prize_num,
                "informal_status": inf,
                "formal_status": fmt,
                "formal_url": fmt_url,
                "oeis": row.get("oeis") or [],
                "tags": tags,
                "url": f"https://www.erdosproblems.com/{row['number']}",
                **match,
            }
            if fmt_url:
                open_with_lean_pr.append(rec)
            if prize_num >= 100 or match["matched_repos"]:
                open_high_value.append(rec)

    open_high_value.sort(key=lambda r: (r["prize_usd"], r["priority_score"]), reverse=True)
    return {
        "ok": True,
        "total_problems": len(parsed),
        "status_counts": counts,
        "open_with_lean_claim_count": len(open_with_lean_pr),
        "open_with_lean_claims": open_with_lean_pr[:30],
        "open_high_value": open_high_value[:80],
    }


def fetch_deepmind_paperlib() -> dict[str, Any]:
    """Fetch metadata + recent commits from google-deepmind/formal-papers and formal-conjectures."""
    ok_y, yaml_txt = http_get_text(FORMAL_PAPERS_YAML, timeout=15.0)
    ok_p, fp_commits, _ = base.http_get_json(FORMAL_PAPERS_COMMITS, timeout=15.0)
    ok_c, fc_commits, _ = base.http_get_json(FORMAL_CONJ_COMMITS, timeout=15.0)

    def _commits(raw_list: Any) -> list[dict[str, str]]:
        if not isinstance(raw_list, list):
            return []
        out = []
        for c in raw_list[:8]:
            commit = c.get("commit") or {}
            author = commit.get("author") or {}
            out.append({
                "sha": (c.get("sha") or "")[:10],
                "date": (author.get("date") or "")[:19],
                "message": (commit.get("message") or "").splitlines()[0][:110],
            })
        return out

    return {
        "ok": ok_y or ok_p or ok_c,
        "formal_papers_has_yaml": ok_y and "PaperLib" in yaml_txt,
        "formal_papers_commits": _commits(fp_commits) if ok_p else [],
        "formal_conjectures_commits": _commits(fc_commits) if ok_c else [],
    }


def load_platforms_state() -> dict[str, Any]:
    if PLATFORMS_STATE_PATH.exists():
        try:
            return json.loads(PLATFORMS_STATE_PATH.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"cycles": 0, "seen_ids": [], "last_run_utc": None}


def save_platforms_state(state: dict[str, Any]) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    PLATFORMS_STATE_PATH.write_text(json.dumps(state, indent=2, ensure_ascii=False), encoding="utf-8")


def write_multiplatform_reports(
    cycle_num: int,
    fp: dict[str, Any],
    pal: dict[str, Any],
    erd: dict[str, Any],
    dm: dict[str, Any],
) -> None:
    now = base.utc_now_iso()
    BRIDGES_DIR.mkdir(parents=True, exist_ok=True)
    CATALOG_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Machine-readable unified JSON catalog
    catalog = {
        "updated_utc": now,
        "cycle": cycle_num,
        "platforms": {
            "prove2me_formalpedia": {
                "ok": fp.get("ok"),
                "generated_at": fp.get("generated_at"),
                "total_theorems": fp.get("total_theorems", 0),
                "total_definitions": fp.get("total_definitions", 0),
                "total_edges": fp.get("total_edges", 0),
                "environments": fp.get("environments") or [],
                "or_drive": fp.get("or_drive") or {},
            },
            "palomar": {
                "ok": pal.get("ok"),
                "totals": pal.get("totals") or {},
                "recent_entries": (pal.get("entries") or [])[:40],
            },
            "erdosproblems": {
                "ok": erd.get("ok"),
                "total_problems": erd.get("total_problems", 0),
                "status_counts": erd.get("status_counts") or {},
                "open_high_value": (erd.get("open_high_value") or [])[:40],
                "open_with_lean_claims": (erd.get("open_with_lean_claims") or [])[:25],
            },
            "deepmind_paperlib": dm,
        },
        "top_open_targets": (fp.get("open_targets") or [])[:40],
        "top_sketch_targets": (fp.get("sketch_targets") or [])[:30],
    }
    (CATALOG_DIR / "multi_platform_catalog.json").write_text(
        json.dumps(catalog, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # 2. Markdown digest: bridges/MULTI_PLATFORM_DIGEST.md (< 20 KB)
    dmd = [
        f"# Multi-Platform Lean 4 & Open-Math Knowledge Digest — Cycle #{cycle_num}",
        "",
        f"- **Updated (UTC):** `{now}`",
        "- **Unified Hub:** Connects **Left-to-Solve**, **Prove2Me / Formalpedia**, **Palomar Registry**, **Erdős Problems (`teorth/erdosproblems`)**, and **Google DeepMind `formal-papers` / `formal-conjectures`** to all `lluiseriksson` repos.",
        "",
        "## Live Platform Coverage Snapshot",
        "",
        "| Platform | Scale | Snapshot / Freshness | Role for MSI / `pc-main` / `lenovo-ym` |",
        "|---|---|---|---|",
        f"| **Left-to-Solve** | `lefttosolve.com` (see `LATEST_DIGEST.md`) | Live every 10 min | Solved proofs, disproofs & fine-grained Lean reduction gaps |",
        f"| **Prove2Me / Formalpedia** | `{fp.get('total_theorems', 0):,}` thms / `{fp.get('total_definitions', 0):,}` defs / `{fp.get('total_edges', 0):,}` edges | `{fp.get('generated_at') or 'daily'}` | Reusable Apache-2.0 lemmas, `Open` mission targets & `SKETCH_ACCEPTED` DAGs (`{ (fp.get('or_drive') or {}).get('missions', 0) }` OR missions) |",
        f"| **Palomar Registry** | `{(pal.get('totals') or {}).get('results', 0):,}` results across `{(pal.get('totals') or {}).get('projects', 0):,}` projects | Live cursor API (CC0) | Peer-audited arXiv + Erdős Lean 4 formalizations (`trust=high`) |",
        f"| **Erdős Problems** | `{erd.get('total_problems', 0):,}` problems (`{(erd.get('status_counts') or {}).get('open', 0)}` open) | Live `problems.yaml` | Canonical prizes (`$25..$5000`), tags, OEIS & informal-vs-Lean deltas |",
        "| **DeepMind PaperLib & FormalConjectures** | Cross-repo feeds | Live GitHub commits | Megatheorem interfaces & upstream formal conjecture statements |",
        "",
        "## Recent Palomar Verified Research Papers",
        "",
        "| Updated | Palomar ID | Trust | Matched Repos | Summary |",
        "|---|---|---|---|---|",
    ]
    for e in (pal.get("entries") or [])[:15]:
        repos = ", ".join(f"`{r}`" for r in (e.get("matched_repos") or [])[:3]) or "—"
        summary = (e.get("title") or e.get("abstract") or "").replace("|", "/")[:85]
        dmd.append(f"| `{(e.get('published_at') or '')[:10]}` | `{e.get('id')}` | `{e.get('trust')}` | {repos} | {summary} |")

    dmd.extend([
        "",
        "## Recent Prove2Me / Formalpedia Matched Theorems",
        "",
        "| Env | Status | Theorem | Matched Repos | Title / Source |",
        "|---|---|---|---|---|",
    ])
    for r in (fp.get("sampled_matched_records") or [])[:18]:
        repos = ", ".join(f"`{x}`" for x in (r.get("matched_repos") or [])[:3]) or "—"
        title = (r.get("title") or r.get("source") or "").replace("|", "/")[:70]
        dmd.append(f"| `{r['env']}` | `{r['status']}` | `{r['theorem_name'][:42]}` | {repos} | {title} |")

    if dm.get("formal_papers_commits"):
        dmd.extend(["", "## DeepMind `formal-papers` Recent Activity", ""])
        for c in dm["formal_papers_commits"][:5]:
            dmd.append(f"- `{c['date']}` (`{c['sha']}`): {c['message']}")

    (BRIDGES_DIR / "MULTI_PLATFORM_DIGEST.md").write_text("\n".join(dmd) + "\n", encoding="utf-8")

    # 3. Markdown open frontier queue: bridges/MULTI_PLATFORM_GAPS.md
    gmd = [
        "# Multi-Platform Open Targets & Sketches Queue",
        "",
        f"Updated `{now}` (Cycle #{cycle_num}). Prioritized open theorems, accepted sketch DAG leaves, and high-prize Erdős targets.",
        "",
        "## 1. Prove2Me / Formalpedia `Open` & `SKETCH_ACCEPTED` Targets",
        "",
    ]
    for r in (fp.get("open_targets") or [])[:20]:
        repos = ", ".join(f"`{x}`" for x in (r.get("matched_repos") or [])[:3]) or "general"
        gmd.append(f"- **[Open `{r['env']}`] `{r['theorem_name']}`** ({repos}) — {r.get('title') or r.get('source')}")
        if r.get("statement_path"):
            gmd.append(f"  - Path: `{r['statement_path']}` | URL: {r.get('url')}")
    for r in (fp.get("sketch_targets") or [])[:15]:
        repos = ", ".join(f"`{x}`" for x in (r.get("matched_repos") or [])[:3]) or "general"
        gmd.append(f"- **[SKETCH `{r['env']}`] `{r['theorem_name']}`** ({repos}) — {r.get('title') or ''}")

    gmd.extend([
        "",
        "## 2. High-Value Open Erdős Problems (With Prize or Repo Bridge)",
        "",
        "| Erdős # | Prize | Formal Status | Tags | Matched `lluiseriksson` Repos |",
        "|---|---|---|---|---|",
    ])
    for r in (erd.get("open_high_value") or [])[:25]:
        repos = ", ".join(f"`{x}`" for x in (r.get("matched_repos") or [])[:3]) or "—"
        tags = ", ".join((r.get("tags") or [])[:3])
        gmd.append(f"| [`#{r['number']}`]({r['url']}) | {r.get('prize') or '—'} | `{r.get('formal_status') or 'none'}` | {tags} | {repos} |")

    (BRIDGES_DIR / "MULTI_PLATFORM_GAPS.md").write_text("\n".join(gmd) + "\n", encoding="utf-8")


def broadcast_multiplatform(cycle_num: int, new_entries: list[dict[str, Any]], pal: dict[str, Any], fp: dict[str, Any], erd: dict[str, Any], dry_run: bool = False) -> dict[str, Any]:
    msg = (
        f"[multiplatform_cycle_{cycle_num}] Integrated Prove2Me/Formalpedia ({fp.get('total_theorems', 0):,} thms), "
        f"Palomar ({(pal.get('totals') or {}).get('results', 0):,} results), "
        f"ErdosProblems ({erd.get('total_problems', 0):,} problems; {(erd.get('status_counts') or {}).get('open', 0)} open), "
        f"and DeepMind PaperLib into bridges/MULTI_PLATFORM_DIGEST.md & MULTI_PLATFORM_GAPS.md. "
        f"+{len(new_entries)} new highlights."
    )
    if dry_run:
        return {"dry_run": True, "bytes": len(msg.encode("utf-8"))}
    headers = {"X-Bridge-Token": base.BRIDGE_TOKEN}
    ok_msi, resp_msi = base.http_post_json(
        base.MSI_MESSAGES,
        {"from": "multiplatform-absorber", "type": "knowledge_radar", "body": msg},
        headers,
    )
    ok_pc, resp_pc = base.http_post_json(
        base.PC_MAIN_INSIGHTS,
        {"kind": "knowledge_radar", "node": "multiplatform-absorber", "topic": f"multiplatform_{cycle_num}", "note": msg},
        headers,
    )
    return {"msi": {"ok": ok_msi, "resp": resp_msi}, "pc_main": {"ok": ok_pc, "resp": resp_pc}}


def run_cycle(push_git: bool = True, broadcast: bool = True, dry_run: bool = False) -> dict[str, Any]:
    state = load_platforms_state()
    cycle_num = int(state.get("cycles", 0)) + 1

    repos = base.refresh_lluis_repo_index()
    prepared_repos = base.build_repo_matcher(repos)

    fp = fetch_formalpedia(prepared_repos)
    pal = fetch_palomar(prepared_repos)
    erd = fetch_erdos_problems(prepared_repos)
    dm = fetch_deepmind_paperlib()

    write_multiplatform_reports(cycle_num, fp, pal, erd, dm)

    seen = set(state.get("seen_ids") or [])
    current_ids: list[str] = []
    new_entries: list[dict[str, Any]] = []
    for e in (pal.get("entries") or []):
        uid = f"palomar:{e.get('id')}"
        current_ids.append(uid)
        if uid not in seen:
            new_entries.append(e)
    for r in (fp.get("open_targets") or []) + (fp.get("sketch_targets") or []):
        uid = f"prove2me:{r.get('id')}"
        current_ids.append(uid)
        if uid not in seen:
            new_entries.append(r)

    state["cycles"] = cycle_num
    state["last_run_utc"] = base.utc_now_iso()
    state["seen_ids"] = sorted((seen | set(current_ids)))[-15000:]
    save_platforms_state(state)

    git_res = (True, "skipped")
    if push_git and not dry_run:
        msg = f"Multi-platform sync #{cycle_num}: Prove2Me/Formalpedia + Palomar + ErdosProblems + PaperLib"
        git_res = base.git_commit_and_push(msg)

    bcast_res = {"skipped": "no_new_or_disabled"}
    if broadcast and (cycle_num == 1 or len(new_entries) > 0):
        bcast_res = broadcast_multiplatform(cycle_num, new_entries, pal, fp, erd, dry_run=dry_run)

    return {
        "ok": True,
        "cycle": cycle_num,
        "formalpedia_theorems": fp.get("total_theorems", 0),
        "formalpedia_open_sampled": len(fp.get("open_targets") or []),
        "formalpedia_sketch_sampled": len(fp.get("sketch_targets") or []),
        "palomar_total_results": (pal.get("totals") or {}).get("results", 0),
        "erdos_total": erd.get("total_problems", 0),
        "erdos_open": (erd.get("status_counts") or {}).get("open", 0),
        "new_entries": len(new_entries),
        "git": {"ok": git_res[0], "status": git_res[1]},
        "broadcast": bcast_res,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Multi-platform Lean 4 knowledge integrator")
    ap.add_argument("--no-push", action="store_true", help="Do not git commit/push")
    ap.add_argument("--no-broadcast", action="store_true", help="Do not post to LAN nodes")
    ap.add_argument("--dry-run", action="store_true", help="Run without git push or LAN post")
    args = ap.parse_args()
    res = run_cycle(push_git=not args.no_push, broadcast=not args.no_broadcast, dry_run=args.dry_run)
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
