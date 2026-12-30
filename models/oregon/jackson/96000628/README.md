---
nrhp_ref: '96000628'
nrhp_refs_all:
- '96000628'
name: Chavner Family House
state: oregon
county: Jackson
county_slug: jackson
city: Gold Hill
address: 12162 Blackwell Rd.
gers_id: 5be3dae4-0a10-4881-9a7d-c27b56ddf482
status: finished
publishable: true
held_reason: null
lon: -123.03528895172414
lat: 42.43052808275863
eave_height_m: 7.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000628.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000628.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000628
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96000628.py
model_file: models/oregon/jackson/models-by-gers/5be3dae4-0a10-4881-9a7d-c27b56ddf482.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -123.03528895172414
  lat: 42.43052808275863
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001d000000074c964943c25ec0057b02171a3745402593533b43c25ec0993ad9171a3745405517f03243c25ec023522ee818374540cc36813342c25ec02f8a1ef818374540ea94473742c25ec07003e38519374540263acb2c42c25ec005c3b98619374540917af42b42c25ec0f357c85c19374540c146489341c25ec0589302661937454020668a9441c25ec0947da191193745402c2b4d4a41c25ec07c3bd39519374540f6a1c15c41c25ec02174d0251c374540bbb7223141c25ec051267f411c374540af68290f41c25ec02703f6871c374540d9d0cdfe40c25ec07a5d75d31c374540970f520141c25ec01bb1602c1d37454097265b1341c25ec009d0a56e1d3745401ad7643241c25ec003f9c89c1d374540df5ff36041c25ec09deba0b71d374540b5f74e7141c25ec0562536c41d374540e4a9fd8c41c25ec02ca688c21d3745406d48ed8f41c25ec0f17332271e374540378b170b43c25ec0a97fb50f1e374540c62ef60343c25ec09800570d1d374540a23e6e6443c25ec086c377071d37454049241b5943c25ec0b64d4c721b3745400175b97743c25ec0f80ec86f1b374540ba97457243c25ec0f2f56ba11a37454025aa5c4d43c25ec01c7519a31a374540074c964943c25ec0057b02171a374540
  bbox:
  - -123.0353679
  - 42.4304476
  - -123.035217
  - 42.4306077
  index_anchor_offset_m: 1.25
---

# 96000628 — Chavner Family House

12162 Blackwell Rd., Gold Hill, Jackson County, Oregon.

Status **finished**. GERS `5be3dae4-0a10-4881-9a7d-c27b56ddf482`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000628.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Chavner Family House (96000628) — Gold Hill**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 3st Queen Anne siding1st cedar shingle upper, S L porch wrap W turned posts balustrade, bay ornate gable, granite foundation, steep tower/gables in photo S front
- Model: 3 modelled floors, eave 7.4 m, total 11.6 m, gable roof, principal-facade azimuth 180°
- Root: Overture footprint/GERS `5be3dae4-0a10-4881-9a7d-c27b56ddf482`, footprint area 168 m², queue height 4.846451282501221 m / floors None, match score 78.9 (medium), NRHP point distance 3.3 m
- Bespoke features: tower_corner(b,FRONT,1,3.2,10.2,3.4,mat='wall',octagon=False); porch_front(b,FRONT,0.75,2.1,3.2,5); bay_front(b,FRONT,2,EAVE,0.25,2.7); chimneys(b,1,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/96000628.py`, render1, render2, `models/oregon/by-gers/5be3dae4-0a10-4881-9a7d-c27b56ddf482/model.gltf`, `models/oregon/by-gers/5be3dae4-0a10-4881-9a7d-c27b56ddf482/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: square tower moved/enlarged to front, L porch widened per Sec7/S photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
