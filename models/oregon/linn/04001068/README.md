---
nrhp_ref: 04001068
nrhp_refs_all:
- 04001068
name: Archibald, Steven and Elizabeth, Farmstead
state: oregon
county: Linn
county_slug: linn
city: Tangent
address: 31888 Wirth Rd.
gers_id: 6bc5f11a-463b-479b-b187-2285142a7121
status: finished
publishable: true
held_reason: null
lon: -123.08010879999999
lat: 44.51223304
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001068
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/04001068.py
model_file: models/oregon/linn/models-by-gers/6bc5f11a-463b-479b-b187-2285142a7121.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.08010879999999
  lat: 44.51223304
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000725de79521c55ec06363b9008f414640d82ec8f11ec55ec0042d6eed8e414640383701e11ec55ec0ba545ba0934146400706b58421c55ec01a8ba6b393414640725de79521c55ec06363b9008f414640
  bbox:
  - -123.0801749
  - 44.5121743
  - -123.0800097
  - 44.51232
  index_anchor_offset_m: 2.03
---

# 04001068 — Archibald, Steven and Elizabeth, Farmstead

31888 Wirth Rd., Tangent, Linn County, Oregon.

Status **finished**. GERS `6bc5f11a-463b-479b-b187-2285142a7121`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04001068.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**04001068 — Archibald, Steven and Elizabeth, Farmstead (Tangent)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1876 Rural Gothic Vernacular 2st drop-siding farmhouse, brick foundation, wood-shingle gable roof, flat-roofed porch with jigsaw railing serving as balcony, tall 4/4 sash main facade; photo E front gable + side wing porch

Model: bespoke `pipeline/manual/04001068.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 204 m2, GERS `6bc5f11a-463b-479b-b187-2285142a7121`).
Eave 6.2 m, total 9.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
brick fireplace chimney added; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/04001068.py`; packet `models/oregon/by-gers/6bc5f11a-463b-479b-b187-2285142a7121/model.gltf` +
`metadata.json` (112036 bytes, sha256 840f96cc7eee…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/04001068-Text.pdf), nomination photos viewed (conflation/oregon/cache/04001068-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: porch narrowed to photo bay, balcony deck/rail added over flat porch roof, front gable offset to photo composition. Regenerated bespoke script (no procedural generator), render3 saved: render3.
