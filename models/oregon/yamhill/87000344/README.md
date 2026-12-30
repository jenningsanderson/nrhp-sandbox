---
nrhp_ref: '87000344'
nrhp_refs_all:
- '87000344'
name: Diehl--Seitters House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 527 Church St.
gers_id: 0b42a8e1-3b40-4bc7-b1d1-de35cb680296
status: held
publishable: false
held_reason: Latest Overture footprint 0b42a8e1 204m2 plain parallelogram ~24m long vs 28x54ft house (140m2)
  merges rear structures with no delineated lobe; exact address identity but footprint-fit 2/5, held pending
  split/redraw.
lon: -123.081011
lat: 45.220711
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000344
quality:
  verdict: held
  held_reason: Latest Overture footprint 0b42a8e1 204m2 plain parallelogram ~24m long vs 28x54ft house
    (140m2) merges rear structures with no delineated lobe; exact address identity but footprint-fit 2/5,
    held pending split/redraw.
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 204m2 rect 24x8.4m vs nomination 28x54ft=140m2;
    length oversize/merges rear structures, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/87000344.py
model_file: models/oregon/yamhill/models-by-gers/0b42a8e1-3b40-4bc7-b1d1-de35cb680296.gltf
index: models/oregon/yamhill/index.yaml
---

# 87000344 — Diehl--Seitters House

527 Church St., Dayton, Yamhill County, Oregon.

Status **held** — held: Latest Overture footprint 0b42a8e1 204m2 plain parallelogram ~24m long vs 28x54ft house (140m2) merges rear structures with no delineated lobe; exact address identity but footprint-fit 2/5, held pending split/redraw.. GERS `0b42a8e1-3b40-4bc7-b1d1-de35cb680296`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000344.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W
- HELD: Footprint 204m2 rect 24x8.4m vs nomination 28x54ft=140m2; length oversize/merges rear structures, needs rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 204m2 rect 24x8.4m vs nomination 28x54ft=140m2; length oversize/merges rear structures, needs rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000344 — Diehl--Seitters House (Dayton)**

Verdict: HELD — Footprint 204m2 rect 24x8.4m vs nomination 28x54ft=140m2; length oversize/merges rear structures, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/87000344-Text.pdf, 87000344-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 1st Classic Revival clapboard 28x54ft, medium gable eave to SE street, rear shed wing, small front porch lattice; photo white gable house porch

Model: bespoke `pipeline/manual/87000344.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 204 m2, GERS `0b42a8e1-3b40-4bc7-b1d1-de35cb680296`).
Eave 3.4 m, total 5.8 m, roof `gable`, floors/opening rows 1,
front azimuth ~144deg. Features written in script: porch_small, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W. HELD: Footprint 204m2 rect 24x8.4m vs nomination 28x54ft=140m2; length oversize/merges rear structures, needs rematch
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/87000344.py`; packet `models/oregon/by-gers/0b42a8e1-3b40-4bc7-b1d1-de35cb680296/model.gltf` +
`metadata.json` (59242 bytes, sha256 c64b0d888961…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/87000344-Text.pdf`), nomination photos viewed (`87000344-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (204m2 vs 28x54ft=140m2, length oversize); lattice front porch and boxed-eave cornice per Sec7 added; held flag retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.
