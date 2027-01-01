---
nrhp_ref: '80004539'
name: Drammen Farmers' Club
state: minnesota
county: lincoln
city: Lake Benton
address: Co. Hwy. 13
gers_id: e1da3bfe-77f7-44c8-ada1-6881f707e41e
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive 33.5/6.5m only candidate'
lon: -96.38279065
lat: 44.32772511
eave_height_m: 3.5
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004539.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004539.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004539
sculpt: sculpt.py
anchor:
  lon: -96.38279065
  lat: 44.32772511
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005ac1cafc7e1858c02b2680acf1294640bf44bc757e1858c019e9a0a6f1294640a8d4db557e1858c0b73e517ef72946403b8bdea9801858c028b27b97f7294640899b53c9801858c01f1ca2c0f12946405388916f801858c0375e70bcf129464065c57075801858c0af66f8aaf0294640a19e3e027f1858c0a32e089bf02946405ac1cafc7e1858c02b2680acf1294640
  bbox:
  - -96.3828605
  - 44.3276552
  - -96.3827109
  - 44.3278684
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive 33.5/6.5m only candidate'
  sculptor_agent: mn14 50b89f2e
  judge_agent: mn14 judge 0c88e5df (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004539 — Drammen Farmers' Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1921 one-story frame hall, rectangular, gable roof wide eaves exposed rafter tails, clapboard, 1/1 double-hung, poured concrete foundation, south+east entries in lower vestibule with similar pitched roof, stage north end. Photos: south gable front (paired windows, door, DRAMMEN FARMERS CLUB sign in gable), long side 6 windows + vestibule viewed.

## Match decision

Chosen GERS `e1da3bfe-77f7-44c8-ada1-6881f707e41e` v4, score 33.5, dist 6.5 m,
area 250.5 m², sources Microsoft ML Buildings. score 33.5 just under 34, dist 6.5m nearest by far (only candidate), area 250m2; footprint 11.4x23.4m with south vestibule notch matches hall+vestibule plan - assumptive, identity_held.
Anchor = footprint ring vertex-mean (-96.38279065, 44.32772511), never the NRHP point [-96.38288699099996, 44.327608689000044].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.4×23.4 m frame (u at -1.7°),
   roof/massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: trim/bands, porch/balcony/portico, chimneys, signs as documented
   (Stage 3); lettering not modelled.

Palette wall [0.9, 0.87, 0.8, 1] / roof [0.42, 0.4, 0.38, 1] / accent [0.3, 0.34, 0.36, 1],
texture clapboard. Heights eave 3.5 m / total 6.3 m
from nomination + photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 80004539 Drammen Farmers' Club

Independent judge (mn14 retry2), not the sculptor. Local only; sculpt.py not edited.

Scores: 4/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: long-side windows are sparse and irregular in size/spacing versus the photo's regular row of six 1/1 windows; gable sign is a blank window-like panel, lettering absent
footprintProblem: unsure-match

Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
Nomination Section 7 + Photos (south gable front, long side with vestibule) in cache-mn14; candidate render viewed. One-story gabled hall with wide eaves, lower vestibule with pitched roof, clapboard palette and concrete foundation read correctly and massing is close. Openings are the weak point: side bay rhythm does not reproduce the regular six-window row, and front paired windows/door are under-articulated. Rafter-tail/bracket detail is nominal. Match is assumptive (score 33.5, just under 34) but shape/vestibule convergence and sole-candidate status make the footprint plausible; flagged unsure-match, not wrong-building.

## Regression/detail check
Stage-3 candidate compared with nomination text/photos: window regularity and bay rhythm checked per elevation; silhouette details (tower/finial, dormers, chimneys, signage, balcony/portico, dome/eagle where documented) verified against evidence above; no complexity added without evidence was credited, and absent lettering/pattern detail is recorded as a discrepancy rather than assumed present.
