---
nrhp_ref: 83004055
name: Morse, Capt. Thomas, Farm
state: new-hampshire
county: cheshire
city: Dublin
address: Old Marlborough Rd.
gers_id: 7cfc63bf-8e46-4f2e-8cda-5c9e651b8c71
overture_version: 4
status: finished
lon: -72.105796525
lat: 42.9001777
eave_height_m: 3.3
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004055
sculpt: sculpt.py
anchor:
  lon: -72.105796525
  lat: 42.9001777
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000029e55a59c70652c0dc0253173a73454017f032c3c60652c0b433f1b336734540a23e6e64c30652c0cc1363f437734540e9d32afac30652c0f3e2c4573b73454029e55a59c70652c0dc0253173a734540
  bbox:
  - -72.1059173
  - 42.9001069
  - -72.1056758
  - 42.9002485
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004055 — Morse, Capt. Thomas, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `rounds/stage-5.gltf` (= candidate, stage-5 fix).
Status held, assumptive identity (identity_held) as below; awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

Late-18th-c. 1.5-story frame Cape cottage, 2-room plan, red painted white trim, 6/6 windows, ell + full-length front porch on north, small 2nd-floor gabled screened porch facing golf course west, central transomed door flanked by 2 windows beneath porch; part of Capt. Thomas Morse house, partly demolished late 19th c., golf clubhouse. Photo 1 viewed: red facade, white porch columns, shingle gable roof, screened upper porch right.

## Match decision

Chosen 7cfc63bf v4 score15.4 dist24.6m area201.4m2 17.3x11.8m; only candidate within 166m; footprint includes main cottage+porch+ell, modelled as such inside outline. Assumptive identity_held: <=25m nearest, no road/name evidence, size larger than cottage alone explained by porch/ell additions.
Anchor = footprint ring vertex-mean (-72.105796525, 42.9001777), never the NRHP point [-72.10558921199998, 42.900452346000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/ell/wing volumes and roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors, windows, dormers per text/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, bands, porch columns/deck, shutters/steps as documented.

Eave 3.3m/total 6.7m main (ell 3.0/5.9m, porch roof 3.05-3.55m) from 1.5-story form + photo. Palette in sculpt.py WALL/ROOF/ACCENT/TEXTURE from text/photo.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge: screened porch solid white tower over east ell): small dark-screened gabled porch moved to west end over front porch with white posts; ell lowered (2.7/5.0m); chimney/accent dark brick-grey, trim stays white. Identity still assumptive.

## Judge reviews

# Judge review — 83004055 Morse, Capt. Thomas, Farm
Judge agent: f7013783-a33a-4a7a-a595-ef115fcd7635 (separate judge)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Screened upper porch is a solid white gabled tower over the east ell; make it small, screened/dark-opening and correctly placed at the west end.
footprintProblem: unsure-match
Text/photo: small red 1.5-story Cape cottage, white trim, full-length north porch, central transomed door flanked by 2 windows, ell and small 2nd-floor gabled screened porch west. Model has red/white palette, porch columns and correct front bay count, but ell+porch inflate the cottage and screened porch reads as solid white tower. Chimney is white trim, not brick/grey. Only candidate within 166m at 24.6m; 201.4m2 includes additions, identity assumptive.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Ell/full-length porch still inflate the small Cape and identity remains assumptive at 24.6m; verify match and porch extent over ell.
footprintProblem: unsure-match
Improvement vs prior 3.00: screened porch is now small, dark-screened with white posts at the west end, ell lowered, chimney dark brick-grey, red/white palette retained.
No regression vs stage 3: front door flanked by two regular windows, porch columns and openings stay regular; added detail is documented.
