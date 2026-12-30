---
nrhp_ref: '88000092'
nrhp_refs_all:
- '88000092'
name: Cooper, James S. and Jennie M., House
state: oregon
county: Polk
county_slug: polk
city: Independence
address: 487 S. Third St.
gers_id: fd83ceb7-4c92-49e8-8112-b56645df890d
status: held
publishable: false
held_reason: Footprint 1778m2 bbox37x60m merged complex vs 1.5st Gothic house; clearly merged, needs rematch
lon: -123.1871462
lat: 44.8497086
eave_height_m: 4.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000092.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000092.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000092
quality:
  verdict: held
  held_reason: Footprint 1778m2 bbox37x60m merged complex vs 1.5st Gothic house; clearly merged, needs
    rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 1778m2 bbox37x60m merged complex vs 1.5st
    Gothic house; clearly merged, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/88000092.py
model_file: models/oregon/polk/models-by-gers/fd83ceb7-4c92-49e8-8112-b56645df890d.gltf
index: models/oregon/polk/index.yaml
---

# 88000092 — Cooper, James S. and Jennie M., House

487 S. Third St., Independence, Polk County, Oregon.

Status **held** — held: Footprint 1778m2 bbox37x60m merged complex vs 1.5st Gothic house; clearly merged, needs rematch. GERS `fd83ceb7-4c92-49e8-8112-b56645df890d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88000092.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 1778m2 bbox37x60m merged complex vs 1.5st Gothic house; clearly merged, needs rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 1778m2 bbox37x60m merged complex vs 1.5st Gothic house; clearly merged, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88000092 — Cooper, James S. and Jennie M., House (Independence)**

Verdict: HELD — Footprint 1778m2 bbox37x60m merged complex vs 1.5st Gothic house; clearly merged, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Gothic Revival 1.5st wood weatherboard T-plan, tall sharp gable central facade gable, wood shingle diamond band finials, porches; photo steep central gable lancet

Model: bespoke `pipeline/manual/88000092.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 1778 m2, GERS `fd83ceb7-4c92-49e8-8112-b56645df890d`).
Eave 4.4 m, total 9.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (chimney_at(b,b.cx+5,b.cy,9.8); band2(b,3.9,4.3,'accent',0.14)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/88000092.py`; packet `models/oregon/by-gers/fd83ceb7-4c92-49e8-8112-b56645df890d/model.gltf` +
`metadata.json` (296432 bytes, sha256 36da3935c0f1…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed; azimuth to west Gothic front 3/4. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
