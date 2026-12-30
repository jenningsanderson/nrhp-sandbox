---
nrhp_ref: '81000493'
nrhp_refs_all:
- '81000493'
name: Medford Carnegie Library
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 413 W. Main St.
gers_id: 2c4f2dd9-68f3-4438-a988-3895bb70d311
status: finished
publishable: true
held_reason: null
lon: -122.87680201428573
lat: 42.32358119285714
eave_height_m: 7.42
total_height_m: 9.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000493.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000493.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000493
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable. | Verdict: **publishable**. independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/81000493.py
model_file: models/oregon/jackson/models-by-gers/2c4f2dd9-68f3-4438-a988-3895bb70d311.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87680201428573
  lat: 42.32358119285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000000e000000af3ced951eb85ec09ec25b316d294540f08403c61fb85ec05e633cef6b294540cd27863f1eb85ec03cf5edc96829454043835ec91fb85ec0b3452d2867294540f03fe88f1fb85ec04e80bcb266294540e5df1dcf1db85ec0744ea2146329454005c3b98619b85ec0adca749e67294540e0b5f0611bb85ec052a115736b294540e17371651ab85ec0c85bae7e6c2945408681f80a1cb85ec01aaabde36f294540e510cc2c1db85ec0bb03e1af6e294540e583f9861db85ec0cd261b6a6f294540afaf1af01eb85ec0b0e595eb6d294540af3ced951eb85ec09ec25b316d294540
  bbox:
  - -122.8769401
  - 42.3233362
  - -122.876558
  - 42.3237271
  index_anchor_offset_m: 4.88
---

# 81000493 — Medford Carnegie Library

413 W. Main St., Medford, Jackson County, Oregon.

Status **finished**. GERS `2c4f2dd9-68f3-4438-a988-3895bb70d311`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000493.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Pediment inscription, Ionic volutes, balustrade geometric pattern simplified
- Annex window rows inferred 2-story rhythm from photos; rear junction simplified
- Render1 viewed: columns lost behind pediment, roof slab dark/dominant, annex windows rendered white - columns enlarged/moved out, pediment raised, roof lightened/lowered, annex windows direct dark boxes for render2

## Judge / review summary

Review verdicts: Verdict: publishable. | Verdict: **publishable**. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000493 Medford Carnegie Library — manual review**

Verdict: publishable.
Sources: nomination Text read, Photos viewed (1911, 1980).
Evidence: 1911–12, 1 story on high basement, main 43×75 ft buff brick on concrete basement; Ionic prostyle portico N, pediment, broad stairs, leaded transom/sidelights, globe lamps, wood entablature, low gable behind geometric parapet balustrade + curvilinear parapet, grouped plate windows/granite belt sill, high side windows; 1951 annex 51×81 ft, 2-story flat-roof stucco, tripartite metal windows, offset SW rear.
Footprint decomposition (u NE/v NW): main 23.0×14.3 m, portico projection, annex 26.5×17.2 m — matches text dims. Eave 7.42, pediment 9.45 (Overture 6.70 ≈ entablature).
Iterations: render1 columns lost, roof dark/dominant, annex windows white → columns enlarged/out, pediment raised, roof lightened/lowered, annex windows direct dark boxes. Render2 portico/balustrade/annex read correctly.
Gaps: pediment inscription, Ionic volutes, balustrade pattern simplified; annex junction simplified.

### Independent review — iteration 3
Reviewer did not sculpt this model. Sources: cache Text read, cache Photos viewed (pages 1-13 odd), render2 viewed; fixed largest discrepancies in `pipeline/manual/81000493.py`, reran with argument `3`, viewed render3.
Verdict: **publishable**.
Fixes: Portico corrected from 4 columns to TWO Ionic columns in antis between buff anta pilasters (photos 1/3); pediment changed white to buff brick.
Remaining: Pediment inscription/Ionic volutes/balustrade pattern simplified; annex junction simplified; annex flat-roof slab is in glTF though painter render3 partly overdraws it.
Renders: render1, render2, render3.
