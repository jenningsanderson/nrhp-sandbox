---
nrhp_ref: '84003020'
nrhp_refs_all:
- '84003020'
name: McLean, Robert and Lucy, House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 724 NW 4th St.
gers_id: 78ce85a5-27c4-4f14-b7e7-1cd1a7aa0c18
status: finished
publishable: true
held_reason: null
lon: -123.32673844000001
lat: 42.44536496
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003020.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003020.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003020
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
source_script: pipeline/manual/84003020.py
model_file: models/oregon/josephine/models-by-gers/78ce85a5-27c4-4f14-b7e7-1cd1a7aa0c18.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.32673844000001
  lat: 42.44536496
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000c91ccbbbead45ec0ca14185701394540601624c7e7d45ec09b68a1aeff38454030ac2c1be7d45ec0cf5b8649023945409ab2d30fead45ec0fe07fdf103394540c91ccbbbead45ec0ca14185701394540
  bbox:
  - -123.326827
  - 42.4453028
  - -123.3266056
  - 42.4454329
  index_anchor_offset_m: 1.85
---

# 84003020 — McLean, Robert and Lucy, House

724 NW 4th St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `78ce85a5-27c4-4f14-b7e7-1cd1a7aa0c18`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003020.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84003020 — McLean, Robert and Lucy, House (Grants Pass)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1890-91 Queen Anne/Stick-Eastlake 1.5st irregular 26x55ft channel siding brick foundation, projecting facade bay + gable covering upper balcony spindle railing fan brackets, steep gables dormers stickwork, S porch lattice, corbelled brick chimney; photo bay balcony porch

Model: bespoke `pipeline/manual/84003020.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 150 m2, GERS `78ce85a5-27c4-4f14-b7e7-1cd1a7aa0c18`).
Eave 5.2 m, total 8.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
corbelled interior brick chimney; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/84003020.py`; packet `models/oregon/by-gers/78ce85a5-27c4-4f14-b7e7-1cd1a7aa0c18/model.gltf` +
`metadata.json` (106241 bytes, sha256 176cbfa11daf…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/84003020-Text.pdf), nomination photos viewed (conflation/oregon/cache/84003020-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: upper balcony deck added, two-storey porch narrowed/raised, facade bay glass reduced. Regenerated bespoke script (no procedural generator), render3 saved: render3.
