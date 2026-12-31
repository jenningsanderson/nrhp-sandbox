---
nrhp_ref: 80000280
name: Sawyer Tavern
state: new-hampshire
county: cheshire
city: Keene
address: 63 Arch St.
gers_id: eec65525-bdc5-4f15-a88b-d457b923c3b1
overture_version: 4
status: held
lon: -72.3161576
lat: 42.939263675
eave_height_m: 6.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000280
sculpt: sculpt.py
anchor:
  lon: -72.3161576
  lat: 42.939263675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000776bf4c5391452c02aba3f2839784540faea4f873a1452c0116c01463c78454069c537143e1452c02a58e36c3a784540e745dc523d1452c0d865f84f37784540776bf4c5391452c02aba3f2839784540
  bbox:
  - -72.316289
  - 42.939188
  - -72.3160262
  - 42.9393394
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-2): ASSUMPTIVE identity_held, REASSIGNED:
  rejected top candidate 24af14f9 score 39.3 dist 0.7m 609.4m2 31.3x19.7m ML blob
  - far deeper/larger than house+ell plan. Chosen eec65525 score 38.4 dist 1.6m 206.4m2
  18.8x11.2m, main block + long ell/sheds length... footprint fit 3 (JUDGE, mean 3.40
  HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-2): ASSUMPTIVE identity_held,
    REASSIGNED: rejected top candidate 24af14f9 score 39.3 dist 0.7m 609.4m2 31.3x19.7m
    ML blob - far deeper/larger than house+ell plan. Chosen eec65525 score 38.4 dist
    1.6m 206.4m2 18.8x11.2m, main block + long ell/sheds length... footprint fit 3
    (JUDGE, mean 3.40 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000280 — Sawyer Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c1803-06 tavern, main house full two stories plus attic on fieldstone foundation, two chimneys, central entrance, 12/12 sash with Indian shutters, small 1.5-story rear ell (summer kitchen), row of six carriage sheds attached, four stalls enclosed as rooms. Photo p1 viewed: white clapboard gable end with paired windows, long side elevation, low carriage-shed ell to left, dark shutters, two brick chimneys.

## Match decision

ASSUMPTIVE identity_held, REASSIGNED: rejected top candidate 24af14f9 score 39.3 dist 0.7m 609.4m2 31.3x19.7m ML blob - far deeper/larger than house+ell plan. Chosen eec65525 score 38.4 dist 1.6m 206.4m2 18.8x11.2m, main block + long ell/sheds length convergence, north side of Arch St front south. Margin small, identity held. Chosen GERS `eec65525-bdc5-4f15-a88b-d457b923c3b1` v4, score 38.4,
dist 1.6 m, area 206.4 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.316157600, 42.939263675), never the NRHP point
(-72.31609180499999, 42.93935001300008).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof and documented wings/extensions
   (u axis 19.3°; see sculpt.py `massing()`).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos
   (`openings()`).
3. Refinement: bands/cornices, chimneys, porch/tower/bays, steps as documented
   (`refinement()`); lettering not modelled.
5. Stage-5 fix (judge 3/3/3/3/3, HELD): conflated west ell split into taller set-back summer-kitchen ell (own gable, door/sash, brick fireplace chimney, porch hood) and separate low carriage-shed range with six stall doors; main chimneys now brick (accent recoloured brick, foundation band grey fieldstone); exterior shutter boxes removed (documented interior Indian shutters).

Heights eave 6.8 m / total 10.0 m from nomination
form/dimensions and photo proportion. Unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000280 Sawyer Tavern
Judge agent: separate judge 081919be-7838-4171-9346-30474e2cf715
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Separate the rear summer-kitchen ell from the six carriage sheds instead of one conflated west ell; use brick chimneys.
footprintProblem: unsure-match
Two-storey-plus-attic white main house, central entrance, five-bay front rhythm, two chimneys and low attached shed range are recognisable from text/photo.
Main block is near-square and the back ell plus six carriage sheds (four enclosed) are merged into a single flush-front west block with four stall doors.
Exterior shutter boxes are partial and contradict interior Indian shutters; chimneys are roof-dark not brick, ell fireplace chimney/porch absent.
Reassigned assumptive footprint fills bbox but margin over rejected ML blob was small; identity held.

## Re-judge after stage 5
Re-judge scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Lengthen the carriage-shed range: six stalls are cramped into 4.6 m with 0.52 m doors, and four enclosed stalls should read as windowed rooms.
footprintProblem: unsure-match
Summer-kitchen ell is now separate/set back with brick fireplace chimney and porch hood, main chimneys are brick, foundation fieldstone; main block remains near-square and exterior shutters visible in photo were removed.
Improvement from prior 3.00, but shed scale/openings and unsure match keep it HELD.
