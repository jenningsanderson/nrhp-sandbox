---
nrhp_ref: '83002169'
nrhp_refs_all:
- '83002169'
name: Clovelly Garden Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6309 NE Union Ave.
gers_id: ea428a72-04dc-49a3-b02d-59c9885d14bf
status: finished
publishable: true
held_reason: null
lon: -122.66180844444445
lat: 45.5679517037037
eave_height_m: 6.2
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002169.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002169.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002169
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
source_script: pipeline/manual/83002169.py
model_file: models/oregon/multnomah/models-by-gers/ea428a72-04dc-49a3-b02d-59c9885d14bf.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66180844444445
  lat: 45.5679517037037
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001b0000003075a1035caa5ec0201b92a4b5c84640661536035caa5ec0797a00e6b5c84640dca1bcea5caa5ec00e3ad7e6b5c84640dca1bcea5caa5ec0c71748abb5c846404d0faf905eaa5ec08556ccadb5c846400b4e33935eaa5ec04573ae72b2c84640f3226ea95eaa5ec04573ae72b2c84640f3226ea95eaa5ec02e03ce52b2c84640dec7d11c59aa5ec05d876a4ab2c846407387a81d59aa5ec03acb2c42b1c846400549449d5eaa5ec00b47904ab1c84640c487c89f5eaa5ec0e97c1dddadc84640cb1fc2ae5caa5ec0957ec2d9adc84640cb1fc2ae5caa5ec05a9423aeadc846400830760c59aa5ec0dd161ba9adc8464073709f0b59aa5ec0ca1bbb9faec846401ba19fa957aa5ec00cdd369daec84640504134a957aa5ec0833bab60afc84640c746205e57aa5ec0833bab60afc84640aae8595a57aa5ec09e280989b4c84640b590db8a58aa5ec05c678d8bb4c8464020d1048a58aa5ec08b5bbba3b5c84640f0bcf9b259aa5ec0b5da68a5b5c84640f0bcf9b259aa5ec0267ca5e2b5c84640efd0668b5aaa5ec0bb3b7ce3b5c84640efd0668b5aaa5ec0f69be4a2b5c846403075a1035caa5ec0201b92a4b5c84640
  bbox:
  - -122.6620277
  - 45.5677997
  - -122.6615816
  - 45.5680512
  index_anchor_offset_m: 13.77
---

# 83002169 — Clovelly Garden Apartments

6309 NE Union Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `ea428a72-04dc-49a3-b02d-59c9885d14bf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002169.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002169 — Clovelly Garden Apartments (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st brick English Cottage/Tudor elongated U-plan, steep gables, half-timber stucco pediments, Tudor entrance porches; photo Holman front

Model: bespoke `pipeline/manual/83002169.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 792 m2, GERS `ea428a72-04dc-49a3-b02d-59c9885d14bf`).
Eave 6.2 m, total 9.9 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (porch_cols(b,FRONT,width_frac=0.28,h=2.9,depth=1.8,ncols=2)) and flipped azimuth to photo front. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/83002169.py`; packet `models/oregon/by-gers/ea428a72-04dc-49a3-b02d-59c9885d14bf/model.gltf` +
`metadata.json` (270124 bytes, sha256 fc03379fc945…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: Clovelly gablets moved off occluded courtyard edge7 to outer Holman south edge13 (x2) + Union east edge18, half-timber stucco overlays + timber story band, two double-entry porches on south, tall brick chimney; azimuth to SE 3/4. Regenerated bespoke script; render3: render3. Verdict: Publishable.
