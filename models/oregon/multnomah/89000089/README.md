---
nrhp_ref: '89000089'
nrhp_refs_all:
- '89000089'
name: Gowanlock, Elizabeth B., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 808 SE 28th
gers_id: e36fd578-f94f-4249-b133-c856b3dcbc82
status: held
publishable: false
held_reason: Footprint 147m2/11x13.3m fragment vs nomination ~40x60ft (12.2x18.3m,223m2) with projecting
  bays/volumes; only core part, needs rematch
lon: -122.6368179
lat: 45.5169746
eave_height_m: 6.6
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000089.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000089.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000089
quality:
  verdict: held
  held_reason: Footprint 147m2/11x13.3m fragment vs nomination ~40x60ft (12.2x18.3m,223m2) with projecting
    bays/volumes; only core part, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Footprint 147m2/11x13.3m fragment vs nomination ~40x60ft
    (12.2x18.3m,223m2) with projecting bays/volumes; only core part, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/89000089.py
model_file: models/oregon/multnomah/models-by-gers/e36fd578-f94f-4249-b133-c856b3dcbc82.gltf
index: models/oregon/multnomah/index.yaml
---

# 89000089 — Gowanlock, Elizabeth B., House

808 SE 28th, Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 147m2/11x13.3m fragment vs nomination ~40x60ft (12.2x18.3m,223m2) with projecting bays/volumes; only core part, needs rematch. GERS `e36fd578-f94f-4249-b133-c856b3dcbc82`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000089.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment

## Gaps

- Footprint 147m2/11x13.3m fragment vs nomination ~40x60ft (12.2x18.3m,223m2) with projecting bays/volumes; only core part, needs rematch; modelled on footprint as held packet, excluded from publishable
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Held — Footprint 147m2/11x13.3m fragment vs nomination ~40x60ft (12.2x18.3m,223m2) with projecting bays/volumes; only core part, needs rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000089 — Gowanlock, Elizabeth B., House (Portland)**

Verdict: Held — Footprint 147m2/11x13.3m fragment vs nomination ~40x60ft (12.2x18.3m,223m2) with projecting bays/volumes; only core part, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/89000089-Text.pdf`, `89000089-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: Craftsman/Colonial 2.5st ~40x60ft bellcast gable E-W cross gable NW, shed dormer south, shingle walls halftimber stucco gables, recessed south porch round columns pedimented entry, bays; photo gable porch dormer

Model: bespoke `pipeline/manual/89000089.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 147 m2, GERS `e36fd578-f94f-4249-b133-c856b3dcbc82`).
Eave 6.6 m, total 10.1 m, roof `gable`, floors/opening rows 3.
Features written in script: porch, dormerShed, chim, halftimber.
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

Files: script `pipeline/manual/89000089.py`; packet `models/oregon/by-gers/e36fd578-f94f-4249-b133-c856b3dcbc82/model.gltf` +
`metadata.json` (131082 bytes, sha256 1101929663bc…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89000089-Text.pdf`), nomination photos viewed (`89000089-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed: fragment footprint vs ~40x60ft house; half-timber band floated across shingle wall, removed (half-timber is gable ends only), azimuth to south front. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
