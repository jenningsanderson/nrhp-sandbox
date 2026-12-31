---
nrhp_ref: 83001115
name: First United Methodist Church
state: nevada
county: washoe
city: Reno
address: W. 1st and West Sts.
gers_id: 31b4fe39-6bff-4038-a519-d551ee52ecb1
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.81593243809523
lat: 39.52530710952381
eave_height_m: 11.0
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001115.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001115.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001115
anchor:
  lon: -119.81593243809523
  lat: 39.52530710952381
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000016000000e9fb5f6438f45dc04fe78a5242c343402219726c3df45dc0099d216640c34340342bdb873cf45dc012a04bdd3ac34340f9b605f03bf45dc02f432d173bc34340ed670cce3bf45dc06beb4c463ac34340cb9761ed39f45dc0538fd9fe3ac34340a174d8333af45dc0a5b50eb33cc34340e882fa9639f45dc0edd79dee3cc343405f121db839f45dc034b275ba3dc34340190dcf0138f45dc07b5e3b623ec343406cdd17e137f45dc0c9433a973dc343401f9f909d37f45dc0f2c2e7983dc34340d820dd1937f45dc0835b2d663ac3434055e69c8e36f45dc0b840dd9b3ac34340670c738236f45dc065e65d503ac34340623bce2335f45dc06ba395d63ac343405015f82f35f45dc0befd14223bc34340629a8ea534f45dc05f23ee563bc343407935e5af35f45dc0492a53cc41c3434074d4d17135f45dc026dea6e441c34340f096f5ac35f45dc0cca6125443c34340e9fb5f6438f45dc04fe78a5242c34340
  bbox:
  - -119.816249
  - 39.5252159
  - -119.8157133
  - 39.5254922
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001115 — First United Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1925-26 Gothic Revival poured-concrete cathedral, modified-U complex with parish house/connecting wing, large gabled nave, cross gable north, tower with two upper tiers of open arches ~four stories at inside corner, heavy corner piers, south arched entry under three stained-glass panels in pointed arch, east tall arched stained-glass panels over aisle (Section 7; photo south elevation). Model cathedral+wing massing only.

Cache: `cache-tranche2-5b/83001115-Text.pdf`, `83001115-Photos.pdf`, `83001115-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 108.6, point-in, name match, 869 m2 complex footprint. Anchor = footprint ring vertex-mean (-119.8159324, 39.5253071),
never the NRHP point. Footprint 869 m2, score 108.6, dist 0.0 m,
Overture name 'First Methodist Church of Reno', sources ['OpenStreetMap'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 3 front bays, 4 side/rear bays, 3 floor(s),
   gothic openings, features ['tower', 'cross', 'buttress', 'steps'].
3. Materials/refinement: palette/texture (ashlar), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 11.0 m, total 16.5 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height None checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge. See `JUDGE.md`.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 2/2/2.5/3/2.5 = 2.40 HELD. Largest discrepancy: 39x27m 3-floor slab with windows all sides; nave/cross-gable/U-plan/tower tiers absent.
Fix: Nave + north cross gable + lower parish wing + inside-corner tower with two open-arch tiers, pointed-arch entry/3 stained panels, east tall panels, corner piers.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).
