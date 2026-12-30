---
nrhp_ref: '81000495'
nrhp_refs_all:
- '81000495'
name: Calhoun, George, House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 612 NW 5th St.
gers_id: 87216176-3673-45e1-bc20-9718713e8f0a
status: held
publishable: false
held_reason: Footprint 283m2/27m long vs nomination main 32x34ft (101m2)+porch+12x14ft garage; oversize/merges
  adjacent mass, needs rematch
lon: -123.326077
lat: 42.4438296
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000495.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000495.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000495
quality:
  verdict: held
  held_reason: Footprint 283m2/27m long vs nomination main 32x34ft (101m2)+porch+12x14ft garage; oversize/merges
    adjacent mass, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Footprint 283m2/27m long vs nomination main 32x34ft
    (101m2)+porch+12x14ft garage; oversize/merges adjacent mass, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/81000495.py
model_file: models/oregon/josephine/models-by-gers/87216176-3673-45e1-bc20-9718713e8f0a.gltf
index: models/oregon/josephine/index.yaml
---

# 81000495 — Calhoun, George, House

612 NW 5th St., Grants Pass, Josephine County, Oregon.

Status **held** — held: Footprint 283m2/27m long vs nomination main 32x34ft (101m2)+porch+12x14ft garage; oversize/merges adjacent mass, needs rematch. GERS `87216176-3673-45e1-bc20-9718713e8f0a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000495.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Footprint 283m2/27m long vs nomination main 32x34ft (101m2)+porch+12x14ft garage; oversize/merges adjacent mass, needs rematch; modelled on footprint as held packet, excluded from publishable
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Held — Footprint 283m2/27m long vs nomination main 32x34ft (101m2)+porch+12x14ft garage; oversize/merges adjacent mass, needs rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000495 — Calhoun, George, House (Grants Pass)**

Verdict: Held — Footprint 283m2/27m long vs nomination main 32x34ft (101m2)+porch+12x14ft garage; oversize/merges adjacent mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/81000495-Text.pdf`, `81000495-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1910 Craftsman box 2st main 32x34ft hip roof dormer, corner pavilions hip roofs, east porch shingled arcade balcony, lap lower/dark shingle upper, 12x14 garage SW; photo porch arcade/pavilions

Model: bespoke `pipeline/manual/81000495.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 283 m2, GERS `87216176-3673-45e1-bc20-9718713e8f0a`).
Eave 6.4 m, total 9.0 m, roof `hip`, floors/opening rows 2.
Features written in script: porch, dormers, chim, balcony.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was front-edge/render-azimuth choice hiding the principal facade features
(and, where applicable, roof/feature placement noted in script comments).
Render2 after fix: render azimuth corrected to principal front elevation,
feature placement corrected where render1 put it on a long side.
Renders: render1, render2.

Gaps: Secondary elevations/additions simplified to footprint walls + principal
roof mass; fine ornament (brackets, cresting, patterned shingles/brick,
signage) is represented by bands/blocks, not literal detail.
Held packet excluded from publishable; needs rematch/split before publishing. Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/81000495.py`; packet `models/oregon/by-gers/87216176-3673-45e1-bc20-9718713e8f0a/model.gltf` +
`metadata.json` (144891 bytes, sha256 515468220aaf…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/81000495-Text.pdf`), nomination photos viewed (`81000495-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed: oversize long footprint vs 32x34ft Craftsman box; azimuth corrected to east front porch arcade. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
