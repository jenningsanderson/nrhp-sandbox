---
nrhp_ref: 83001118
name: Humphrey House
state: nevada
county: washoe
city: Reno
address: 467 Ralston St.
gers_id: a1bba2b5-4d26-423a-a680-f7db32ed0b94
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.82146456666668
lat: 39.529768133333334
eave_height_m: 6.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001118
anchor:
  lon: -119.82146456666668
  lat: 39.529768133333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000514eb4ab90f45dc02ba1bb24cec34340b00e362b91f45dc0d6f21483d1c34340d2f24de493f45dc07dad4b8dd0c343404f4244c593f45dc0259694bbcfc34340d83c581094f45dc01f6393a1cfc34340fc2ce0af93f45dc0cd28f114cdc34340514eb4ab90f45dc02ba1bb24cec34340
  bbox:
  - -119.8215371
  - 39.5296961
  - -119.82133
  - 39.5298313
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001118 — Humphrey House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1906 two-story stucco Mission Revival, rectangular, gabled roof, scrolled parapets above roof on all elevations with circular windows, paired dormer-like windows north, central parapet three arched windows behind second-floor balcony, square bays with three windows, arched corner entrance paired columns (Section 7; photo front east elevation).

Cache: `cache-tranche2-5b/83001118-Text.pdf`, `83001118-Photos.pdf`, `83001118-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 90, point-in, 186 m2. Anchor = footprint ring vertex-mean (-119.8214646, 39.5297681),
never the NRHP point. Footprint 186 m2, score 90.0, dist 0.0 m,
Overture name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 3 front bays, 3 side/rear bays, 2 floor(s),
   arch openings, features ['scrolled_parapet', 'bay_front', 'balcony', 'disc'].
3. Materials/refinement: palette/texture (stucco), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 6.8 m, total 9.0 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 7.622514724731445 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge. See `JUDGE.md`.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 3/3/3/3.5/3.5 = 3.20 HELD. Largest discrepancy: Scrolled parapet front only, duplicate discs, balcony/bay overlap, corner entrance absent.
Fix: Scrolled parapets + circular windows all elevations, central 3 arches behind balcony, two square 3-window bays, arched corner entrance paired columns, paired north dormer windows.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).
