---
nrhp_ref: '100002097'
nrhp_refs_all:
- '100002097'
name: Spring Valley School
state: oregon
county: Polk
county_slug: polk
city: Zena
address: 8295 Spring Valley Rd. NW
gers_id: 96949c26-de37-4047-b5fa-82848fccc399
status: held
publishable: false
held_reason: 'footprint-merged-or-wrong: 165m2/10.0x16.5m (33x54ft) vs nomination school 39.5x27.5ft (~101m2);
  rectangle 1.63x stated plan, no porch/bay protrusion accounts for it'
lon: -123.0987176
lat: 45.0539686
eave_height_m: 3.9
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002097.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002097.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002097
quality:
  verdict: held
  held_reason: 'footprint-merged-or-wrong: 165m2/10.0x16.5m (33x54ft) vs nomination school 39.5x27.5ft
    (~101m2); rectangle 1.63x stated plan, no porch/bay protrusion accounts for it'
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    DEMOTED publishable->held: footprint 10.0x16.5m vs Sec7 39.5x27.5ft; belfry total corrected to 9.4m,
    azimuth to north front (embedded photos)'
sculpt: sculpt.py
source_script: pipeline/manual/100002097.py
model_file: models/oregon/polk/models-by-gers/96949c26-de37-4047-b5fa-82848fccc399.gltf
index: models/oregon/polk/index.yaml
---

# 100002097 — Spring Valley School

8295 Spring Valley Rd. NW, Zena, Polk County, Oregon.

Status **held** — held: footprint-merged-or-wrong: 165m2/10.0x16.5m (33x54ft) vs nomination school 39.5x27.5ft (~101m2); rectangle 1.63x stated plan, no porch/bay protrusion accounts for it. GERS `96949c26-de37-4047-b5fa-82848fccc399`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100002097.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: DEMOTED publishable->held: footprint 10.0x16.5m vs Sec7 39.5x27.5ft; belfry total corrected to 9.4m, azimuth to north front (embedded photos)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100002097 — Spring Valley School (Zena)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting. Photos embedded in Text PDF; Photos PDF placeholder/not-digitized, labelled in metadata materials.

Evidence: 1-story wood-frame school 39.5x27.5ft, shiplap, gable composite roof, north front porch two levels, square louvered belfry north, brick chimney south, tall side windows; embedded photos in Text PDF

Model: bespoke `pipeline/manual/100002097.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 165 m2, GERS `96949c26-de37-4047-b5fa-82848fccc399`).
Eave 3.9 m, total/ridge 6.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
chimney_at(b,b.cx,b.cy-5,7.6,s=0.65). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/100002097.py`; packet `models/oregon/by-gers/96949c26-de37-4047-b5fa-82848fccc399/model.gltf` +
`metadata.json` (65551 bytes, sha256 2841e15c2f84…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: DEMOTED publishable->held: footprint 10.0x16.5m vs Sec7 39.5x27.5ft; belfry total corrected to 9.4m, azimuth to north front (embedded photos).

Render3: render3. Verdict: HELD (demoted by reviewer). Held reason: footprint-merged-or-wrong: 165m2/10.0x16.5m (33x54ft) vs nomination school 39.5x27.5ft (~101m2); rectangle 1.63x stated plan, no porch/bay protrusion accounts for it.
