---
nrhp_ref: '90000374'
nrhp_refs_all:
- '90000374'
name: Larson, Peter and Maria, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 611 31st St.
gers_id: 3ae7b300-fe79-4601-a4a8-f6e852df65d8
status: finished
publishable: true
held_reason: null
lon: -123.80952596666667
lat: 46.19080147777778
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000374.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000374.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000374
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90000374.py
model_file: models/oregon/clatsop/models-by-gers/3ae7b300-fe79-4601-a4a8-f6e852df65d8.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.80952596666667
  lat: 46.19080147777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000efb0e485cff35ec0036e275b6e184740607d97add0f35ec02d7d433c6d184740fbffdda7cff35ec0e1ffd8356b184740fbce2f4ad0f35ec0290efb986a1847400de19865cff35ec036f0fed368184740cd560339cdf35ec076638bee6a18474025e1e764cef35ec0153b75406d1847402b700dc7cef35ec0ceead3e06c184740efb0e485cff35ec0036e275b6e184740
  bbox:
  - -123.8096117
  - 46.1906991
  - -123.8094008
  - 46.1908678
  index_anchor_offset_m: 1.68
---

# 90000374 — Larson, Peter and Maria, House

611 31st St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `3ae7b300-fe79-4601-a4a8-f6e852df65d8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000374.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000374 — Larson, Peter and Maria, House (Astoria)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Larson House 2-story T-plan north+south wings right angles, gable boxed cornice, shiplap (west shingled), tall 4/4 windows architraves pedimented north, NE angle porch turned posts, south 4-bay front hip porch, ridge chimneys; photos south/east

Model: bespoke `pipeline/manual/90000374.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 152 m2, GERS `3ae7b300-fe79-4601-a4a8-f6e852df65d8`).
Eave 6.2 m, total 9.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
porch/chimneys underscaled; enlarged porch. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/90000374.py`; packet `models/oregon/by-gers/3ae7b300-fe79-4601-a4a8-f6e852df65d8/model.gltf` +
`metadata.json` (104565 bytes, sha256 79bac6d70bde…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/90000374-Text.pdf), nomination photos viewed (90000374-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to south 4-bay front; full-width porch narrowed/offset to innermost-west entrance bay hip porch per Sec7.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
