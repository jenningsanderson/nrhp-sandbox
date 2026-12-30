---
nrhp_ref: '81000476'
nrhp_refs_all:
- '81000476'
name: Taylor, George, House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 504 SW 6th St.
gers_id: 8f35311f-d347-4bc2-ba8d-85c8ab4d4454
status: finished
publishable: true
held_reason: null
lon: -123.2622548
lat: 44.56938092666667
eave_height_m: 6.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000476.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000476.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000476
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/81000476.py
model_file: models/oregon/benton/models-by-gers/8f35311f-d347-4bc2-ba8d-85c8ab4d4454.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.2622548
  lat: 44.56938092666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000a57098c3c9d05ec0fe20dcaee14846402178d734cad05ec0706c2c17e04846404c8a8f4fc8d05ec0e774b405df4846409450fa42c8d05ec0b71e2a32df4846400b11cbc1c7d05ec023032fe9de484640ff379b33c7d05ec0f20291eae0484640d59e48e6c7d05ec02211644ee14846406a02fb9ec7d05ec00911154fe24846407c53477dc8d05ec0aa9212cce24846402810d143c8d05ec0446b459be3484640162c7a4cc9d05ec0c1a09630e448464063af1cc6c9d05ec0b03bdd79e248464051161978c9d05ec0e091674de2484640401e55a8c9d05ec087a8c29fe1484640a57098c3c9d05ec0fe20dcaee1484640
  bbox:
  - -123.2623417
  - 44.5693027
  - -123.2621583
  - 44.5694638
  index_anchor_offset_m: 0.28
---

# 81000476 — Taylor, George, House

504 SW 6th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `8f35311f-d347-4bc2-ba8d-85c8ab4d4454`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000476.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000476 — Taylor, George, House (Corvallis)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st vernacular Rural Gothic farmhouse, steep gable, vertical proportions, plain trim, 1st kitchen wing and carriage-house wing; photo from south

Model: bespoke `pipeline/manual/81000476.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 148 m2, GERS `8f35311f-d347-4bc2-ba8d-85c8ab4d4454`).
Eave 6.4 m, total 10.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
steepness understated; ridge raised and chimney added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/81000476.py`; packet `models/oregon/by-gers/8f35311f-d347-4bc2-ba8d-85c8ab4d4454/model.gltf` +
`metadata.json` (98027 bytes, sha256 12b71a9af1d3…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/81000476-Text.pdf`), nomination photos viewed (`81000476-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: porch narrowed, south bay window added (Sec7), chimney slimmed. Regenerated bespoke script (no procedural generator), render3 saved: render3.
