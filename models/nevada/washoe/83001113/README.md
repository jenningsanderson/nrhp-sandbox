---
nrhp_ref: 83001113
name: 20th Century Club
state: nevada
county: washoe
city: Reno
address: 335 W. First St.
gers_id: 8569c60b-6965-4a4d-8b85-7a69ddb64227
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.8178866111111
lat: 39.52505928888889
eave_height_m: 4.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001113.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001113.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001113
anchor:
  lon: -119.8178866111111
  lat: 39.52505928888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000382d78d157f45dc065faca283bc34340952309675cf45dc05a9a006839c34340ea865c5f5af45dc02b2dc83b2cc34340f871344756f45dc078f2e9b12dc3434063f7787c56f45dc0718b9e002fc343401ba19fa957f45dc0a39aed6536c34340cd1a61f657f45dc031abc14538c34340df1225c657f45dc013ee3ac038c34340d9b1118857f45dc0609fef5d39c34340382d78d157f45dc065faca283bc34340
  bbox:
  - -119.8181398
  - 39.5247874
  - -119.817766
  - 39.5252429
publishable: false
footprint_problem: merged-footprint
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001113 — 20th Century Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1925 20th Century Club, Prairie/Classical brick clubhouse: taller central facade section with projecting cornice wrapping parapet, shorter wings, paired 6/1 windows in wings, central entrance flanked by paired arched 10/1 windows under fanlights, split ramped entry, hip/shed roofs masked by parapet, small vented cupola at rear (Section 7; photo south elevation).

Cache: `cache-tranche2-5b/83001113-Text.pdf`, `83001113-Photos.pdf`, `83001113-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top by distance: 20.2 m, 1032 m2 bbox32x50 merged northward beyond 70x100 ft parcel; model clubhouse on south portion, footprintProblem merged-footprint, anchor unverified. Anchor = footprint ring vertex-mean (-119.8178866, 39.5250593),
never the NRHP point. Footprint 1032 m2, score 19.8, dist 20.2 m,
Overture name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 5 front bays, 4 side/rear bays, 1 floor(s),
   arch openings, features ['parapet', 'bands', 'cupola', 'steps'].
3. Materials/refinement: palette/texture (brick), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 4.6 m, total 6.2 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 8.401327133178711 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge. See `JUDGE.md`.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 2.5/2.5/2.5/3/2.5 = 2.60 HELD. Largest discrepancy: Single hip block: taller centre/shorter wings, paired windows, fanlights, split ramp absent; cupola misplaced.
Fix: Taller central parapet section, lower shed wings, paired 6/1 wing windows, arched pair + fanlight discs, split ramp, rear cupola on roof.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).
