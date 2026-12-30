---
nrhp_ref: '87000333'
nrhp_refs_all:
- '87000333'
name: Cain House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 208 Alder St.
gers_id: afeaa9cc-799f-4de0-9c18-d487d44d3f68
status: held
publishable: false
held_reason: Latest Overture ML footprint afeaa9cc 207m2 vs 26x32ft T-plan house (77m2) merges adjacent
  mass; exact address identity but footprint-fit 1.5/5, held pending split/redraw.
lon: -123.0739913
lat: 45.2201952
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000333
quality:
  verdict: held
  held_reason: Latest Overture ML footprint afeaa9cc 207m2 vs 26x32ft T-plan house (77m2) merges adjacent
    mass; exact address identity but footprint-fit 1.5/5, held pending split/redraw.
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Footprint 207m2/12-19m edges vs nomination 26x32ft
    (7.9x9.8m,77m2) 1st house; oversize/merges adjacent mass, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/87000333.py
model_file: models/oregon/yamhill/models-by-gers/afeaa9cc-799f-4de0-9c18-d487d44d3f68.gltf
index: models/oregon/yamhill/index.yaml
---

# 87000333 — Cain House

208 Alder St., Dayton, Yamhill County, Oregon.

Status **held** — held: Latest Overture ML footprint afeaa9cc 207m2 vs 26x32ft T-plan house (77m2) merges adjacent mass; exact address identity but footprint-fit 1.5/5, held pending split/redraw.. GERS `afeaa9cc-799f-4de0-9c18-d487d44d3f68`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000333.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Footprint 207m2/12-19m edges vs nomination 26x32ft (7.9x9.8m,77m2) 1st house; oversize/merges adjacent mass, needs rematch; modelled on footprint as held packet, excluded from publishable
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Held — Footprint 207m2/12-19m edges vs nomination 26x32ft (7.9x9.8m,77m2) 1st house; oversize/merges adjacent mass, needs rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000333 — Cain House (Dayton)**

Verdict: Held — Footprint 207m2/12-19m edges vs nomination 26x32ft (7.9x9.8m,77m2) 1st house; oversize/merges adjacent mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/87000333-Text.pdf`, `87000333-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: T-plan 1st 26x32ft, tongue-groove siding, gable wood shingles boxed eaves, hip-roof front porch 4 turned posts, 3 bays; photo small cottage porch

Model: bespoke `pipeline/manual/87000333.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 207 m2, GERS `afeaa9cc-799f-4de0-9c18-d487d44d3f68`).
Eave 3.4 m, total 5.6 m, roof `gable`, floors/opening rows 1.
Features written in script: porch.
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

Files: script `pipeline/manual/87000333.py`; packet `models/oregon/by-gers/afeaa9cc-799f-4de0-9c18-d487d44d3f68/model.gltf` +
`metadata.json` (60409 bytes, sha256 8fa923d5620a…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/87000333-Text.pdf`), nomination photos viewed (`87000333-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed: footprint long merged mass vs 26x32ft T-plan cottage in photo; azimuth corrected to front porch elevation, porch widened. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
