---
nrhp_ref: '79002110'
nrhp_refs_all:
- '79002110'
name: Methodist Episcopal Church South
state: oregon
county: Linn
county_slug: linn
city: Albany
address: 238 E. 3rd St
gers_id: 95d53f37-da19-4110-bce6-6350c9333f92
status: finished
publishable: true
held_reason: null
lon: -123.10218496666668
lat: 44.63592803333333
eave_height_m: 5.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002110.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002110.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002110
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002110.py
model_file: models/oregon/linn/models-by-gers/95d53f37-da19-4110-bce6-6350c9333f92.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.10218496666668
  lat: 44.63592803333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000007f8f55a588c65ec08caa155c62514640c60d092989c65ec0a1eea8d667514640d75e55078ac65ec08f83b7ac6751464042cd902a8ac65ec0b2c92b2169514640b36b312e8bc65ec065a2adef68514640541edd088bc65ec0d1e80e62675146407767edb68bc65ec024b9574167514640ee27be358bc65ec0ec2818df615146407f8f55a588c65ec08caa155c62514640
  bbox:
  - -123.1022775
  - 44.6357993
  - -123.1020902
  - 44.6360208
  index_anchor_offset_m: 4.33
---

# 79002110 — Methodist Episcopal Church South

238 E. 3rd St, Albany, Linn County, Oregon.

Status **finished**. GERS `95d53f37-da19-4110-bce6-6350c9333f92`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002110.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002110 — Methodist Episcopal Church South, Albany**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: frame Gothic church,N front pointed-arch windows+fanlight,side lancets,clapboard,belfry/steeple removed c.1957 (not modelled),entry awning,photo N+side
Model: eave 5.0 m, total 8.8 m; GERS 95d53f37-da19-4110-bce6-6350c9333f92; Overture footprint area 258 m2, queue height 5.882846832275391, floors None, match score 60.1. Bespoke script pipeline/manual/79002110.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/79002110.py; models/oregon/by-gers/95d53f37-da19-4110-bce6-6350c9333f92/model.gltf; models/oregon/by-gers/95d53f37-da19-4110-bce6-6350c9333f92/metadata.json; render1; render2; 79002110-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: steep front gable (TOTAL 8.8->9.8), fanlight and entry awning enlarged per N photo/Sec7 (belfry removed, not modelled). Regenerated bespoke script (no procedural generator), render3 saved: render3.
