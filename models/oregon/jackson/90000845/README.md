---
nrhp_ref: '90000845'
nrhp_refs_all:
- '90000845'
name: Anderson, Thomas N., House
state: oregon
county: Jackson
county_slug: jackson
city: Gold Hill
address: 719 Second Ave.
gers_id: 8766b60f-4565-4757-ac58-5d8350f23920
status: finished
publishable: true
held_reason: null
lon: -123.05301949999999
lat: 42.43214611818182
eave_height_m: 5.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000845.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000845.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000845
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
source_script: pipeline/manual/90000845.py
model_file: models/oregon/jackson/models-by-gers/8766b60f-4565-4757-ac58-5d8350f23920.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -123.05301949999999
  lat: 42.43214611818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000000822e6ed63c35ec042226de34f374540201cfd7964c35ec013cce20f50374540a947bf2264c35ec017df066b52374540fca13e6e64c35ec05fd3838252374540505b7e3b64c35ec0cfe451e0533745405b5f24b465c35ec0c96999565437454060a692a666c35ec02c2e8eca4d37454073d2a00d65c35ec038ae354a4d374540675595c764c35ec0433c122f4f374540a930b61064c35ec0259930f54e3745400822e6ed63c35ec042226de34f374540
  bbox:
  - -123.0531403
  - 42.4320462
  - -123.0529742
  - 42.4322613
  index_anchor_offset_m: 3.61
---

# 90000845 — Anderson, Thomas N., House

719 Second Ave., Gold Hill, Jackson County, Oregon.

Status **finished**. GERS `8766b60f-4565-4757-ac58-5d8350f23920`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000845.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000845 — Anderson, Thomas N., House (Gold Hill)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne vernacular brick house, shed wall dormers granite quoins/lintels, south porch spindles beveled posts, octagon vent shingled gable; distant photo brick gable

Model: bespoke `pipeline/manual/90000845.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 202 m2, GERS `8766b60f-4565-4757-ac58-5d8350f23920`).
Eave 5.8 m, total 9.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (band2(b,0.0,0.6,'stone',0.16); chimney_at(b,b.cx+3,b.cy-3,9.6)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/90000845.py`; packet `models/oregon/by-gers/8766b60f-4565-4757-ac58-5d8350f23920/model.gltf` +
`metadata.json` (122759 bytes, sha256 786104b23b0e…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: porch + gable moved from west long side to south front edge6 (Sec7 south elevation, 67x28ft T-plan), shed wall dormers added, azimuth to south front. Regenerated bespoke script; render3: render3. Verdict: Publishable.
