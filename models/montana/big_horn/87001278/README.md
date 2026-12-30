---
nrhp_ref: '87001278'
nrhp_refs_all:
- '87001278'
name: Pease's, George, Second Store
state: montana
county: Big Horn
county_slug: big_horn
city: Lodge Grass
address: 8 N. Main St.
gers_id: 5e7688f6-6879-496d-b19e-785986c09f72
status: held
publishable: false
held_reason: Footprint 1259m2 merged zigzag polygon vs single-story false-front store in nomination; model
  sculpted at east portion but held from manifest/map pending rematch.
lon: null
lat: null
eave_height_m: 3.6
total_height_m: 6.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001278
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: Footprint 1259m2 merged zigzag polygon vs single-story false-front store in nomination;
    model sculpted at east portion but held from manifest/map pending rematch.
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001278.py
model_file: models/montana/big_horn/models-by-gers/5e7688f6-6879-496d-b19e-785986c09f72.gltf
index: models/montana/big_horn/index.yaml
---

# 87001278 — Pease's, George, Second Store

8 N. Main St., Lodge Grass, Big Horn County, Montana.

Status **held** — held: Footprint 1259m2 merged zigzag polygon vs single-story false-front store in nomination; model sculpted at east portion but held from manifest/map pending rematch.. GERS `5e7688f6-6879-496d-b19e-785986c09f72`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001278.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001278 Pease's, George, Second Store — manual review (Tier B tranche 3/5)**

Sources: nomination Text + Photos PDFs cache-first in `conflation/batch2/cache/` (sequential fetch, 2s pauses), text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/87001278.py`, footprint-rooted via `_batch2_builder.py` helpers copied/adapted from `90001204.py`. No generic generator, no photo textures.
Packet: `models/montana/by-gers/5e7688f6-6879-496d-b19e-785986c09f72/` (metadata.json + model.gltf). No manifest edit.

View compared: E false front + porch vs 1986/c1908 photos.

### Iteration 1 -> 2
Render1 false front low; raised false front + cap. HELD: 1259m2 merged zigzag footprint vs single-story store; sculpted at E portion only.
Renders: render1, render2 (viewed vs photos; painter-sort fan artifacts on flat roofs are render-only, glTF is double-sided).

### Remaining gaps / flags
Held pending rematch; porch restored from c1908 photo.

### Iteration 3 — Independent review (tranche 3, reviewer did not sculpt)
Re-read cache Text PDF, viewed cache Photos PDF pages and render2, checked REVIEW/script/metadata. Largest discrepancy fixed: HELD retained (only held in tranche). False front was full-width tall slab vs c.1908/1986 photos; narrowed upper false-front panel over full-width band and added porch posts.
Rerun with arg 3; render3 (render3) viewed against photos. Metadata updated: iterations=3, independentReview recorded, renders include render3. Held: YES — held pending rematch, unchanged.
