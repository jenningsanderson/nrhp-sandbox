#!/usr/bin/env python3
"""Build an inspectable sculpting stages HTML from a models/<state>/<county>/<NRHP_REF>/ dir.

Jennings 2026-12-29: instead of PNG renders, show the ACTUAL model at each
stage. Each building becomes a nice little stages package you can inspect: an HTML
page with a three.js viewer, a stage stepper/slider, the judge's text review,
rubric scores, evidence links, anchor/footprint, and the sculptor README.
Relative hosting only (no embedded/duplicated variant): stages.html fetches
stage GLBs from stages/*.glb. View offline with a local HTTP server, e.g.
  python3 -m http.server 8000 --directory models/<state>/<county>
then open http://localhost:8000/<NRHP_REF>/stages.html

Refined 1-5 stage protocol (this generator maps legacy sculpt.py stages onto it):
  1  Footprint lock + massing     plan outline/orientation/scale from Overture
                                  footprint; roof form + silhouette. No detail.
  2  Identity                     openings/bays, porch/tower/features that make
                                  it recognisable from the nomination photo.
  3  Materials + refinement       materials/colour, trim, sculptor self-check
                                  render-vs-photo. This is the candidate judged.
  4  Independent judge gate       SAME geometry as stage 3, shown with the blind
                                  judge's rubric scores + largest discrepancy.
                                  (Legacy "stage 4 = judge fix" geometry is
                                  remapped to stage 5; the gate itself must not
                                  silently change the model it is scoring.)
  5+ Fix loop + re-judge          largest-discrepancy fix applied, re-scored;
                                  held rounds append stage 6, 7, ... until pass.
                                  If stage 4 passed: stage 5 = verified final
                                  (same geometry, labelled, no fake iteration).
                                  If held: stage 5 = held state + rematch reason.

Outputs (per sculpting dir):
  stages.html             canonical inspection page; fetches stage models from
                          stages/*.glb (relative hosting: S3/Pages or local
                          HTTP server). No embedded variant.
  stages/<sha12>.glb      unique stage models, binary, cacheable, deduped by
                          sha256 (stages 3/4/5 often share)
  stages.json             machine-readable manifest: stages, hashes, stats,
                          scores, verdict, anchor, footprint, evidence links

Stage models come from rounds/stage-<N>.gltf, saved while the building was
being sculpted (not in git). The committed sculpt.py builds only the final
model, so it must match the last saved round.

Without saved rounds, a clean script's package shows just its final model.
Older scripts that take a stage are run once per stage instead (adapters: --stage CLI, write(stage,slug),
write_candidate(build(stage),slug,stage)); GLB conversion is the same lossless
single-buffer conversion as pipeline/build_geoparquet.py:to_glb.

Usage:
  uv run build-sculpting-package models/<state>/<county>/<NRHP_REF> [...]
  python3 -m http.server 8000 --directory models/<state>/<county>
  # open http://localhost:8000/<NRHP_REF>/stages.html
"""
import argparse, base64, hashlib, html, json, math, re, struct, subprocess, sys, tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

STAGE_DEFS = [
    (1, "Footprint lock + massing",
     "Plan outline, orientation and scale rooted in the Overture footprint; "
     "roof form and silhouette only. If this stage is wrong, nothing later fixes it."),
    (2, "Identity: openings + features",
     "Openings/bays and the features that make the building recognisable "
     "against the nomination photo (porch, tower, dormers, arch)."),
    (3, "Materials + refinement (candidate)",
     "Materials/colour, trim and refinement; sculptor render-vs-photo self-check. "
     "This exact geometry is what the judge scores."),
    (4, "Independent judge gate",
     "Same geometry as stage 3 — the gate does not change the model it scores. "
     "Blind judge rubric + largest discrepancy shown alongside."),
    (5, "Fix loop + re-judge / final",
     "Largest-discrepancy fix applied and re-judged; or, if stage 4 passed, the "
     "verified final (same geometry, labelled); or the held state with reason."),
]

def stage_def(n):
    if n <= len(STAGE_DEFS):
        return STAGE_DEFS[n-1][1], STAGE_DEFS[n-1][2]
    return (f"Fix loop round {n} + re-judge",
            "Held verdict triggered another sculpt-fix round addressing the "
            "judge's largest discrepancy, then independent re-judge. Held is "
            "never terminal unless impossible with evidence.")

# ---------------------------------------------------------------- glb / gltf
def to_glb(gltf_bytes: bytes) -> bytes:
    """glTF JSON + base64 buffer -> GLB (same as build_geoparquet.to_glb)."""
    j = json.loads(gltf_bytes); binb = b""
    for buf in j.get("buffers", []):
        uri = buf.pop("uri", "")
        if uri.startswith("data:"):
            binb += base64.b64decode(uri.split(",", 1)[1])
    js = json.dumps(j, separators=(",", ":")).encode()
    js += b" " * ((4 - len(js) % 4) % 4)
    binb += b"\0" * ((4 - len(binb) % 4) % 4)
    return (struct.pack("<III", 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(binb))
            + struct.pack("<I4s", len(js), b"JSON") + js
            + struct.pack("<I4s", len(binb), b"BIN\0") + binb)

def gltf_stats(gltf_bytes: bytes) -> dict:
    j = json.loads(gltf_bytes)
    tris = 0; lo = [1e18] * 3; hi = [-1e18] * 3
    for mesh in j.get("meshes", []):
        for prim in mesh.get("primitives", []):
            acc = j["accessors"]
            if "indices" in prim:
                tris += acc[prim["indices"]]["count"] // 3
            pos = acc[prim["attributes"]["POSITION"]]
            if "indices" not in prim:
                tris += pos["count"] // 3
            for i in range(3):
                lo[i] = min(lo[i], pos["min"][i]); hi[i] = max(hi[i], pos["max"][i])
    return {"triangles": tris,
            "boundsM": {"xEast": [round(lo[0], 2), round(hi[0], 2)],
                        "yUp": [round(lo[1], 2), round(hi[1], 2)],
                        "zSouth": [round(lo[2], 2), round(hi[2], 2)]},
            "widthM": round(hi[0] - lo[0], 2), "heightM": round(hi[1] - lo[1], 2),
            "depthM": round(hi[2] - lo[2], 2)}

# ------------------------------------------------------------- stage running
RUNNER = r'''
import importlib.util, inspect, json, sys
from pathlib import Path
here, stage, out = Path(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3])
spec = importlib.util.spec_from_file_location("sculpt", here / "sculpt.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
slug = f"_pkg_stage{stage}"
if hasattr(m, "write"):
    m.write(stage, slug); src = here / f"{slug}.gltf"
elif hasattr(m, "write_stage"):
    m.write_stage(stage, slug); src = here / f"{slug}.gltf"
elif hasattr(m, "write_candidate"):
    args = (m.build(stage), slug, stage)[:len(inspect.signature(m.write_candidate).parameters)]
    m.write_candidate(*args); src = here / f"{slug}.gltf"
else:
    raise SystemExit("no write/write_stage/write_candidate adapter in sculpt.py")
out.write_bytes(src.read_bytes()); src.unlink()
print(json.dumps({"ok": True, "bytes": out.stat().st_size}))
'''

def run_stage(sculpt_dir: Path, stage: int, tmp: Path) -> bytes:
    """Regenerate one native stage model from the bespoke sculpt.py."""
    src = (sculpt_dir / "sculpt.py").read_text()
    out = tmp / f"stage{stage}.gltf"
    if '"--stage"' in src or "'--stage'" in src or "cli_main(" in src:
        r = subprocess.run([sys.executable, str(sculpt_dir / "sculpt.py"),
                            "--stage", str(stage), "--out", str(out)],
                           capture_output=True, text=True, cwd=sculpt_dir)
    else:
        r = subprocess.run([sys.executable, "-c", RUNNER, str(sculpt_dir),
                            str(stage), str(out)],
                           capture_output=True, text=True, cwd=sculpt_dir)
    if r.returncode != 0 or not out.exists():
        raise RuntimeError(f"stage {stage} regeneration failed:\n{r.stdout}\n{r.stderr}")
    return out.read_bytes()

def saved_rounds(sculpt_dir: Path) -> dict:
    """{stage: glTF bytes} saved in rounds/ during the sculpting run."""
    found = {}
    for p in (sculpt_dir / "rounds").glob("stage-*.gltf"):
        m = re.fullmatch(r"stage-([1-9]\d*)\.gltf", p.name)
        if not m:
            raise RuntimeError(f"unexpected file {p}; name rounds stage-<N>.gltf")
        found[int(m[1])] = p.read_bytes()
    return dict(sorted(found.items()))

def check_final_round(sculpt_dir: Path, rounds: dict) -> None:
    """The committed sculpt.py must build the last saved round."""
    out = sculpt_dir / "candidate.gltf"
    out.unlink(missing_ok=True)
    r = subprocess.run([sys.executable, str(sculpt_dir / "sculpt.py")],
                       capture_output=True, text=True, cwd=sculpt_dir)
    if r.returncode != 0 or not out.exists():
        raise RuntimeError(f"sculpt.py failed:\n{r.stdout}\n{r.stderr}")
    if to_glb(out.read_bytes()) != to_glb(rounds[max(rounds)]):
        raise RuntimeError(f"sculpt.py does not build rounds/stage-{max(rounds)}.gltf, "
                           "the last saved round; save the final model as the last "
                           "round, or fix sculpt.py")

def rounds_plan(rounds: dict) -> tuple:
    """(plan, notes) for saved rounds: every one shown under its own number."""
    plan = [(n, n) for n in rounds]
    notes = {n: "Judge's largest fix applied; re-judged." for n in rounds if n >= 5}
    if 3 in rounds and 4 not in rounds:
        plan.append((4, 3))
        notes[4] = "Judge gate on stage-3 geometry."
    return sorted(plan), notes

def native_geometry_stages(src: str) -> list:
    """Which native sculpt.py stages change geometry (1..3 always, 4+ maybe).

    Held-loop rounds extend beyond 5 (stage 6, 7, ...); detect them so the
    stages page always shows the latest geometry, never a stale stage 5.
    """
    stages = [1, 2, 3]
    found = set()
    for pat in (r"def (?:sculptor_)?stage(\d+)\b", r"stage\s*>=\s*(\d+)",
                r"stage\s*==\s*(\d+)"):
        found.update(int(m) for m in re.findall(pat, src))
    for m in re.findall(r"\(\s*1,\s*2,\s*3((?:,\s*\d+)+)\s*\)", src):
        found.update(int(x) for x in re.findall(r"\d+", m))
    stages.extend(sorted(n for n in found if n >= 4))
    return stages

# ------------------------------------------------------------------- parsing
def first_heading(md: str, fallback: str) -> str:
    for line in md.splitlines():
        if line.startswith("# "):
            return re.sub(r"\s+", " ", line[2:]).strip()
    return fallback

def parse_verdict(judge: str) -> str:
    hits = [(m.start(), m.group(1).upper()) for m in re.finditer(
        r"(?:verdict\s*:\s*\**|\*\*)(PASS|PUBLISHABLE|HELD|FAIL)\b", judge, re.I)]
    if hits:
        v = hits[-1][1]
        return "HELD" if v in ("HELD", "FAIL") else "PASS"  # PUBLISHABLE == PASS
    return "UNJUDGED"

def parse_scores(judge: str) -> list:
    """Best-effort rubric extraction; full JUDGE.md is embedded regardless."""
    out = []
    for m in re.finditer(r"(initial|final|blind|re-?judge)[^\n:]*scores?[^\n:]*:\s*([^\n]+)",
                         judge, re.I):
        if re.search(r"\d\.\d|\d\s*/\s*\d|mean\s*[\d.]", m.group(2), re.I):
            out.append({"label": m.group(1).title(), "scores": m.group(2).strip()})
    for m in re.finditer(r"\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|"
                         r"\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|", judge):
        out.append({"label": "Judge table",
                    "scores": " / ".join(m.groups()) + " (footprint/massing/roof/facade/identity/mean)"})
    return out

def parse_largest_fix(judge: str) -> str:
    m = re.search(r"\*\*Largest fix:\*\*\s*(.+?)(?:\n\n|\Z)", judge, re.S)
    if m:
        return re.sub(r"\s+", " ", m.group(1)).strip()
    m = re.search(r"Largest discrepancy:\s*(.+?)(?:\n- |\n\n|\Z)", judge, re.S)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""

def footprint_local(gers: str, sculpt_dir=None):
    """Footprint ring in local metres about sculpt origin, from the building
    README front matter `anchor:` (fallback: county index.yaml anchor)."""
    entry = None
    if sculpt_dir is not None:
        readme = Path(sculpt_dir) / "README.md"
        if readme.exists():
            m = re.match(r"---\n(.*?)\n---\n", readme.read_text(errors="ignore"), re.S)
            if m:
                try:
                    import yaml as _yaml
                    fm = _yaml.safe_load(m.group(1)) or {}
                    a = fm.get("anchor") or {}
                    if a.get("footprint_wkb_hex"):
                        entry = {"lon": a["lon"], "lat": a["lat"], "verified": a.get("verified"),
                                 "footprintWkbHex": a["footprint_wkb_hex"]}
                except Exception: pass
        if entry is None:
            idx = Path(sculpt_dir).parent / "index.yaml"
            if idx.exists():
                try:
                    import yaml as _yaml
                    models = (_yaml.safe_load(idx.read_text()) or {}).get("models") or {}
                    entry = (models.get(gers) or {}).get("anchor")
                except Exception: pass
    if not gers or not entry or not entry.get("footprintWkbHex"):
        return None, entry
    raw = bytes.fromhex(entry["footprintWkbHex"])
    endian = "<" if raw[0] == 1 else ">"
    gtype = struct.unpack_from(endian + "I", raw, 1)[0] % 1000
    off = 5
    if gtype == 6:
        off += 4 + 5
    nrings = struct.unpack_from(endian + "I", raw, off)[0]; off += 4
    rings = []
    for _ in range(nrings):
        n = struct.unpack_from(endian + "I", raw, off)[0]; off += 4
        rings.append([struct.unpack_from(endian + "dd", raw, off + i * 16)
                      for i in range(n)])
        off += n * 16
    lon0, lat0 = entry["lon"], entry["lat"]
    local = [[[round((lon - lon0) * 111320 * math.cos(math.radians(lat0)), 2),
               round((lat - lat0) * 110540, 2)] for lon, lat in ring]
             for ring in rings]
    return local, entry

def md_to_html(md: str) -> str:
    """Tiny markdown renderer: headings, lists, tables, bold/code/links, paras."""
    def inline(s):
        s = html.escape(s)
        s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)",
                   r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
        s = re.sub(r"(https?://[^\s<]+)", r'<a href="\1" target="_blank" rel="noopener">\1</a>', s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        return s
    out, in_list, in_table = [], False, False
    for line in md.splitlines():
        s = line.rstrip()
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", c or "-") for c in cells):
                continue
            tag = "th" if not in_table else "td"
            if not in_table:
                out.append("<table>"); in_table = True
            out.append("<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in cells) + "</tr>")
            continue
        if in_table:
            out.append("</table>"); in_table = False
        m = re.match(r"(#{1,4})\s+(.*)", s)
        if m:
            if in_list: out.append("</ul>"); in_list = False
            lvl = len(m.group(1)) + 1
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>")
        elif re.match(r"\s*[-*]\s+", s):
            if not in_list: out.append("<ul>"); in_list = True
            out.append(f"<li>{inline(re.sub(r'^s*[-*]s+', '', s.strip()[2:]))}</li>")
        elif not s.strip():
            if in_list: out.append("</ul>"); in_list = False
        else:
            if in_list: out.append("</ul>"); in_list = False
            out.append(f"<p>{inline(s)}</p>")
    if in_list: out.append("</ul>")
    if in_table: out.append("</table>")
    return "\n".join(out)

# -------------------------------------------------------------------- viewer
HTML_TEMPLATE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__ — sculpting stages</title>
<style>
:root{color-scheme:light dark;--bg:#f7f4ee;--fg:#22201c;--card:#fffdf8;--line:#d8d0c0;--accent:#8a5a2b}
@media(prefers-color-scheme:dark){:root{--bg:#171512;--fg:#ece5d8;--card:#211e19;--line:#3d372d;--accent:#d9a45b}}
body{margin:0;font:15px/1.55 system-ui,sans-serif;background:var(--bg);color:var(--fg)}
header{padding:14px 18px 6px} h1{font-size:20px;margin:0 0 4px}
.meta{opacity:.85;font-size:13px} .verdict{font-weight:700;padding:2px 8px;border-radius:10px;border:1px solid var(--accent)}
main{display:grid;grid-template-columns:minmax(0,3fr) minmax(280px,2fr);gap:14px;padding:12px 18px}
@media(max-width:900px){main{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 14px}
#view{width:100%;height:62vh;display:block;border-radius:8px;background:linear-gradient(#cfdde8,#eef0e6)}
@media(prefers-color-scheme:dark){#view{background:linear-gradient(#232b33,#2c2c24)}}
.stepper{display:flex;gap:6px;flex-wrap:wrap;margin:10px 0}
.stepper button{flex:1;min-width:96px;padding:8px 6px;border:1px solid var(--line);border-radius:8px;background:transparent;color:var(--fg);cursor:pointer;font-size:12.5px}
.stepper button.on{background:var(--accent);color:#fff;border-color:var(--accent)}
input[type=range]{width:100%} label{font-size:13px;margin-right:14px}
table{border-collapse:collapse;margin:8px 0} th,td{border:1px solid var(--line);padding:4px 8px;font-size:13px}
code{font-size:12.5px} a{color:var(--accent)} .small{font-size:12.5px;opacity:.85}
section.doc{margin:0 18px 14px} h2{font-size:16px}
</style>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}</script>
</head><body>
<header><h1>__TITLE__</h1><div class="meta">__META__</div></header>
<main>
<div class="card">
<canvas id="view"></canvas>
<div class="stepper" id="stepper"></div>
<input type="range" id="slider" min="1" step="1" aria-label="Stage">
<div><label><input type="checkbox" id="ghost"> ghost previous stage</label>
<label><input type="checkbox" id="fp" checked> footprint + anchor</label>
<label><input type="checkbox" id="spin"> auto-rotate</label>
<button id="play">▶ play stages</button></div>
<p class="small">Drag to orbit, scroll to zoom. Stage 4 is the judge gate: same geometry as stage 3, verdict alongside. Stage models are the actual GLBs in stages/, not renders.</p>
</div>
<div class="card" id="stageinfo"></div>
</main>
<section class="card doc"><h2>Judge review</h2>__JUDGE_HTML__</section>
<section class="card doc"><h2>Building README (front matter, materials, judge summaries)</h2>__README_HTML__</section>
<script>window.STAGES = __STAGES_JSON__;</script>
<script type="module">
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
const P = window.STAGES, canvas = document.getElementById('view');
const renderer = new THREE.WebGLRenderer({canvas, antialias:true});
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(45, 1, 0.1, 5000);
const controls = new OrbitControls(camera, canvas);
scene.add(new THREE.HemisphereLight(0xffffff, 0x8a7a5f, 1.15));
const sun = new THREE.DirectionalLight(0xffffff, 2.2); sun.position.set(60,90,40); scene.add(sun);
scene.add(new THREE.GridHelper(200, 40, 0x999077, 0xbbb49c));
let fpGroup = new THREE.Group(); scene.add(fpGroup);
if (P.footprintLocal) for (const ring of P.footprintLocal) {
  const pts = ring.map(([x,y]) => new THREE.Vector3(x, 0.06, -y));
  fpGroup.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts),
    new THREE.LineBasicMaterial({color:0xc0392b})));
}
const anchorMark = new THREE.Mesh(new THREE.SphereGeometry(0.35,16,12),
  new THREE.MeshBasicMaterial({color:0xc0392b})); anchorMark.position.y = 0.35; fpGroup.add(anchorMark);
const loader = new GLTFLoader(), cache = new Map();
let current = null, ghost = null, cur = P.stages.length;
async function blobBytes(stage){
  const b = P.blobs[stage.blob];
  if (cache.has(stage.blob)) return cache.get(stage.blob);
  const buf = await (await fetch(b.file)).arrayBuffer();
  cache.set(stage.blob, buf); return buf;
}
async function loadStage(n, asGhost=false){
  const stage = P.stages[n-1], buf = await blobBytes(stage);
  const gltf = await loader.parseAsync(buf.slice(0), '');
  const obj = gltf.scene;
  if (asGhost) obj.traverse(o=>{ if(o.isMesh){ o.material = new THREE.MeshBasicMaterial(
    {color:0x3388cc, transparent:true, opacity:0.22, wireframe:true}); }});
  return obj;
}
function frame(obj){
  const box = new THREE.Box3().setFromObject(obj), c = box.getCenter(new THREE.Vector3()),
        s = box.getSize(new THREE.Vector3()), r = Math.max(s.x,s.y,s.z);
  controls.target.copy(c);
  camera.position.set(c.x + r*1.15, c.y + r*0.75, c.z + r*1.15);
  camera.near = r/100; camera.far = r*30; camera.updateProjectionMatrix();
}
async function show(n){
  cur = n;
  document.querySelectorAll('#stepper button').forEach((b,i)=>b.classList.toggle('on', i===n-1));
  document.getElementById('slider').value = n;
  if (current) scene.remove(current);
  if (ghost) { scene.remove(ghost); ghost = null; }
  current = await loadStage(n); scene.add(current);
  if (document.getElementById('ghost').checked && n > 1) {
    ghost = await loadStage(n-1, true); scene.add(ghost);
  }
  if (!show.framed) { frame(current); show.framed = true; }
  const s = P.stages[n-1], b = P.blobs[s.blob];
  document.getElementById('stageinfo').innerHTML =
    `<h2>Stage ${s.stage}: ${s.label}</h2><p>${s.description}</p>` +
    (s.note ? `<p><strong>${s.note}</strong></p>` : '') +
    `<table><tr><th>triangles</th><td>${b.triangles.toLocaleString()}</td></tr>` +
    `<tr><th>bounds (m)</th><td>${b.widthM} × ${b.depthM}, height ${b.heightM}</td></tr>` +
    `<tr><th>GLB</th><td>${(b.bytes/1024).toFixed(0)} KB · sha256 ${b.sha256.slice(0,12)}…</td></tr>` +
    `<tr><th>geometry</th><td>${s.geometryNote}</td></tr></table>` +
    `<h3>Judge</h3><p>Verdict: <span class="verdict">${P.verdict}</span></p>` +
    (P.scores.length ? '<table>' + P.scores.map(x=>`<tr><th>${x.label}</th><td>${x.scores}</td></tr>`).join('') + '</table>' : '') +
    (P.largestFix ? `<p><strong>Largest fix:</strong> ${P.largestFix}</p>` : '') +
    `<h3>Evidence</h3><ul>${P.evidenceLinks.map(u=>`<li><a target="_blank" rel="noopener" href="${u}">${u}</a></li>`).join('')}</ul>` +
    `<p class="small">Anchor (sculpt origin): ${P.anchor ? P.anchor.lon.toFixed(6)+', '+P.anchor.lat.toFixed(6) : 'unverified'} · GERS ${P.gers || '—'}<br>` +
    `Reproduce: <code>uv run build-sculpting-package ${P.sculptingDir}</code></p>`;
}
const stepper = document.getElementById('stepper');
P.stages.forEach((s,i)=>{ const b=document.createElement('button');
  b.textContent = `${s.stage}. ${s.label.split(':')[0]}`; b.title = s.label;
  b.onclick = ()=>show(i+1); stepper.appendChild(b); });
document.getElementById('slider').oninput = e=>show(+e.target.value);
document.getElementById('ghost').onchange = ()=>show(cur);
document.getElementById('fp').onchange = e=>fpGroup.visible = e.target.checked;
document.getElementById('play').onclick = async ()=>{ for (let n=1;n<=P.stages.length;n++){ await show(n);
  await new Promise(r=>setTimeout(r,1600)); } };
function resize(){ const w=canvas.clientWidth,h=canvas.clientHeight;
  renderer.setSize(w,h,false); camera.aspect=w/h; camera.updateProjectionMatrix(); }
new ResizeObserver(resize).observe(canvas); resize();
renderer.setAnimationLoop(()=>{ controls.autoRotate = document.getElementById('spin').checked;
  controls.update(); renderer.render(scene,camera); });
const slider=document.getElementById('slider'); slider.max=P.stages.length; slider.value=P.stages.length;
show(P.stages.length);
</script></body></html>
"""

# --------------------------------------------------------------------- build
def build_package(sculpt_dir: Path) -> dict:
    ref = sculpt_dir.name
    readme = (sculpt_dir / "README.md").read_text() if (sculpt_dir / "README.md").exists() else ""
    judge = (sculpt_dir / "JUDGE.md").read_text() if (sculpt_dir / "JUDGE.md").exists() else ""
    src = (sculpt_dir / "sculpt.py").read_text()
    title = first_heading(readme, ref)
    gers_m = re.search(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b",
                       src + readme)
    gers = gers_m.group(0) if gers_m else ""
    verdict = parse_verdict(judge) or parse_verdict(readme)
    legacy = not any(k in src for k in ("def write(", "def write_stage", "def write_candidate", "cli_main("))
    rounds = saved_rounds(sculpt_dir)
    if rounds:
        check_final_round(sculpt_dir, rounds)
    native = [] if rounds else [3] if legacy else native_geometry_stages(src)

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        native_bytes = dict(rounds)
        for st in native:
            try:
                if legacy:
                    r = subprocess.run([sys.executable, str(sculpt_dir / "sculpt.py")],
                                       capture_output=True, text=True, cwd=sculpt_dir)
                    cands = [sculpt_dir / "candidate.gltf",
                             REPO / "public/models" / sculpt_dir.parent.parent.name / f"{ref}.gltf"]
                    # NOTE: never fall back to county models-by-gers/*.gltf glob:
                    # alphabetically-first is another building's geometry.
                    found = next((c for c in cands if c.exists()), None)
                    # legacy scripts often fail in a post-write render step;
                    # a model file written this run is still the final model.
                    import time as _t
                    fresh = found and (_t.time() - found.stat().st_mtime < 600)
                    if not found or (r.returncode != 0 and not fresh):
                        raise RuntimeError(f"legacy sculpt.py failed:\n{r.stdout}\n{r.stderr}")
                    native_bytes[st] = found.read_bytes()
                else:
                    native_bytes[st] = run_stage(sculpt_dir, st, tmp)
            except Exception as e:  # fall back to candidate for final stage
                if st == max(native) and (sculpt_dir / "candidate.gltf").exists():
                    native_bytes[st] = (sculpt_dir / "candidate.gltf").read_bytes()
                    print(f"  ! stage {st} regen failed, used candidate.gltf: {e}", file=sys.stderr)
                else:
                    raise
    # Map native geometry onto refined protocol; rounds beyond 5 append.
    extra = [n for n in native if n >= 6]
    if rounds:
        plan, notes = rounds_plan(rounds)
    elif legacy:
        plan = [(3, 3), (4, 3), (5, 3)]
        notes = {3: "Legacy single-stage sculpt.py final geometry; stages 1-2 were not recorded as separate geometry (no fake iteration).",
                 4: "Judge gate on candidate geometry; see review/quality in README.",
                 5: "Ships with quality noted; iteration continues up to 10 rounds while improving."}
    elif 5 in native:
        plan = [(1, 1), (2, 2), (3, 3), (4, 3), (5, 5)] + [(n, n) for n in extra]
        notes = {4: "Judge gate on stage-3 geometry.", 5: "Judge largest-fix applied; re-judged."}
        notes.update({n: f"Held-loop round {n} fix applied; independently re-judged."
                      for n in extra})
    elif 4 in native:
        plan = [(1, 1), (2, 2), (3, 3), (4, 3), (5, 4)] + [(n, n) for n in extra]
        notes = {4: "Judge gate on stage-3 geometry (legacy stage-4 fix remapped to stage 5).",
                 5: "Judge fix applied (legacy sculpt.py stage 4); re-judged."}
    else:
        plan = [(1, 1), (2, 2), (3, 3), (4, 3), (5, 3)] + [(n, n) for n in extra]
        notes = {4: "Judge gate on stage-3 geometry.",
                 5: ("Verified final — stage 4 passed, no geometry change."
                     if verdict == "PASS" else
                     "Below pass bar — ships with quality noted; iteration continues (up to 10 rounds while improving). See judge review.")}
    blobs, blob_index = [], {}
    stages = []
    for stage_no, native_no in plan:
        gltf = native_bytes[native_no]
        glb = to_glb(gltf)
        sha = hashlib.sha256(glb).hexdigest()
        if sha not in blob_index:
            stats = gltf_stats(gltf)
            blob_index[sha] = len(blobs)
            blobs.append({"sha256": sha, "bytes": len(glb), "glb": glb, **stats})
        label, desc = stage_def(stage_no)
        stages.append({"stage": stage_no, "label": label, "description": desc,
                       "note": notes.get(stage_no, ""), "blob": blob_index[sha],
                       "nativeStage": native_no,
                       "geometryNote": (f"{'saved round' if rounds else 'sculpt.py stage'} {native_no}" if native_no == stage_no
                                        else f"same geometry as stage {native_no} (see note)")})
    footprint, anchor_entry = footprint_local(gers, sculpt_dir)
    anchor = ({"lon": anchor_entry["lon"], "lat": anchor_entry["lat"],
               "verified": anchor_entry.get("verified")} if anchor_entry else None)
    evidence = [f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{ref}.pdf",
                f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{ref}.pdf",
                f"https://npgallery.nps.gov/AssetDetail/NRIS/{ref}"]
    for u in re.findall(r"https?://[^\s)]+", readme + judge):
        if u not in evidence:
            evidence.append(u.rstrip(".,;"))
    try:
        rel_dir = str(sculpt_dir.resolve().relative_to(REPO))
    except ValueError:
        rel_dir = str(sculpt_dir)
    pkg = {"nrhpRef": ref, "title": title, "gers": gers, "verdict": verdict,
           "scores": parse_scores(judge), "largestFix": parse_largest_fix(judge),
           "evidenceLinks": evidence, "anchor": anchor, "footprintLocal": footprint,
           "sculptingDir": rel_dir, "stages": stages,
           "protocol": "sculpting-stages/v1: 1 footprint+massing, 2 identity, "
                       "3 materials/refinement, 4 judge gate, 5 fix/re-judge"}
    meta = (f"NRHP {ref} · GERS {gers or '—'} · verdict "
            f"<span class='verdict'>{verdict}</span> · actual stage models, not renders")

    def render_html() -> str:
        p = json.loads(json.dumps(pkg))
        p["blobs"] = [{**{k: v for k, v in b.items() if k != "glb"},
                       "file": f"stages/{b['sha256'][:12]}.glb"} for b in blobs]
        return (HTML_TEMPLATE.replace("__TITLE__", html.escape(title))
                .replace("__META__", meta)
                .replace("__JUDGE_HTML__", md_to_html(judge) or "<p>No JUDGE.md.</p>")
                .replace("__README_HTML__", md_to_html(readme) or "<p>No README.md.</p>")
                .replace("__STAGES_JSON__", json.dumps(p)))

    stages_dir = sculpt_dir / "stages"; stages_dir.mkdir(exist_ok=True)
    for b in blobs:
        (stages_dir / f"{b['sha256'][:12]}.glb").write_bytes(b["glb"])
    # Canonical name is stages.html (Jennings 2026-12-29); remove stale
    # package.* / duplicated variants. No backwards compat, no duplication.
    for stale in ("package.html", "package.json", "package-relative.html"):
        (sculpt_dir / stale).unlink(missing_ok=True)
    out = sculpt_dir / "stages.html"
    out.write_text(render_html())
    sizes = {"stages.html": out.stat().st_size,
             "stages/*.glb": sum(b["bytes"] for b in blobs)}
    manifest = {**pkg, "blobs": [{k: v for k, v in b.items() if k != "glb"} for b in blobs],
                "sizes": sizes}
    (sculpt_dir / "stages.json").write_text(json.dumps(manifest, indent=2))
    return manifest

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("dirs", nargs="+", help="models/<state>/<county>/<NRHP_REF> directories")
    a = ap.parse_args()
    failed = []
    for d in a.dirs:
        try:
            m = build_package(Path(d).resolve())
        except Exception as e:
            failed.append(d); print(f"FAILED {d}: {e}", file=sys.stderr); continue
        print(f"{m['nrhpRef']} {m['title'][:60]} verdict={m['verdict']} "
              f"uniqueBlobs={len(m['blobs'])} sizes={m['sizes']}")
    if failed:
        print(f"{len(failed)} failed: {failed}", file=sys.stderr); sys.exit(1)

if __name__ == "__main__":
    main()
