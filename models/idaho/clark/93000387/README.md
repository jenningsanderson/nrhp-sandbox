---
nrhp_ref: '93000387'
name: St. James' Episcopal Mission Church
state: idaho
county: clark
city: Dubois
address: Reynolds St. (Old Co. Hwy. 91)
gers_id: 58feb47f-5732-48d0-8e45-a3f904ce85c0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.2276015
lat: 44.1752435
eave_height_m: 3.9
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000387.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000387.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000387
sculpt: sculpt.py
anchor:
  lon: -112.2276015
  lat: 44.1752435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007558e1968f0e5cc0d95e0b7a6f1646402c2ae274920e5cc0d95e0b7a6f1646402c2ae274920e5cc051f701486d1646407558e1968f0e5cc051f701486d1646407558e1968f0e5cc0d95e0b7a6f164640
  bbox:
  - -112.22769165039062
  - 44.175209045410156
  - -112.22750091552734
  - 44.17527770996094
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000387 — St. James' Episcopal Mission Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive dimension-convergence match at 26.2 m. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1905 single-story Gothic Revival frame mission church approx 48x20 ft, fieldstone foundation, steeply pitched gabled nave, gabled transept/vestry projecting southeast with separate entry, articulated gabled chancel, deep soffits/pent extensions, gabled entry with six-part paneled double doors, square bell tower truncated steeple centered on main gable above entry with louvered belfry and bell, square brick chimney. Photos front/side viewed (tower spire in photo).

## Match decision

Chosen GERS `58feb47f-5732-48d0-8e45-a3f904ce85c0` v2, true dist 26.2 m,
area 104.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest footprint 26.2 m (just over 25 m assumptive gate), 104.5 m2, 14.0x7.4 m vs stated 14.6x6.1 m church; identity by dimension convergence + Reynolds St/Old Hwy 91 frontage, next candidate 88.8 m2 squarer at 31.6 m rejected. Assumptive flagged; footprint axis E-W modelled as surveyed.
Note: supplied idaho-matches.json scores/distances contain a scaling bug
(scaled outline vs origin; point-in flags ~120 m east of NRHP points), so
distances/identity here were recomputed from Overture 2026-12-16.0 outlines
in the tranche cache against the NRHP point, name and nomination dimensions.
Anchor = footprint ring vertex-mean (-112.227601500, 44.175243500), never the NRHP point
(-112.22724067399997, 44.17540586700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.0×7.4 m envelope on footprint axes
   (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.9 m / total 7.1 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (HELD round, tranche1-3)

Bell tower scaled to photo: 1.36 m square louvered belfry centred on main gable above entry, truncated steeple/spire to 8.4 m (sculpt TOTAL updated from 7.1 m nave ridge; README front-matter total superseded by this note); chimney reduced to simple square stack near entry; pent roof extensions, chancel three-part window, transept entry, rafter tails. ASSUMPTIVE dimension-convergence identity cap remains.
`rounds/stage-5.gltf` = `candidate.gltf` (verified run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md and county index unchanged by this round.

## Stage 6 fix

Spire raised and narrowed to the tall steep photo silhouette (TOTAL 8.4->9.6 m, finial); belfry openings rebuilt as cream louver panels with horizontal slats on all faces (were black lancets); chimney seated into the roof slope in brick-brown accent with top just above ridge (was a tall dark slab floating above the slope). ASSUMPTIVE dimension-convergence identity (26.2 m) cap remains.
`rounds/stage-6.gltf` = `candidate.gltf` (verified no-arg run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md unchanged by this round.

## Judge reviews

# Judge review — 93000387 St. James' Episcopal Mission Church

Independent critical judge (did not sculpt this model). Render of
`candidate.gltf` inspected against nomination Section 7 text and Photos
PDF sheets in the tranche cache; identity checked against `rematch.json`
true distances (recomputed from Overture outlines, not the scaled
idaho-matches.json). Regression/detail pass: window regularity, bay
rhythm and silhouette details checked against text+photos; unseen
elevations are undocumented, not credited as verified.

Scores: massing=3.5 openings=3.5 features=3.5 materials=4.0 footprint=2.5 mean=3.40
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Bell tower/spire is overscale and chimney is a tall dark slab; tower should be a square louvered belfry with truncated steeple/spire centred on the main gable above the entry, per photo (text says truncated, photo shows spire - photo governs silhouette).
footprintProblem: unsure-match

Identity: ASSUMPTIVE dimension-convergence match at 26.2 m (just over 25 m gate), 104.5 m2, 14.0x7.4 m vs stated ~48x20 ft church; 88.8 m2 squarer candidate at 31.6 m rejected. Identity plausible, not proven - flagged.

Notes: Steep gabled nave, gabled entry/chancel, transept/vestry, lancets and white clapboard/fieldstone foundation all present and regular. Best silhouette in tranche, held only on identity/footprint certainty and tower/chimney scale.

Fixes for next round: Scale tower/belfry/chimney to photo, verify match identity; then re-judge for pass.

Pass bar: mean >=3.5, no category <3, footprint >=3. Ship everything
with quality noted either way; a held verdict triggers another round,
not exclusion.

## Independent re-judge (stage-5, tranche1-3)
Render (4 azimuths, candidate.gltf = rounds/stage-5.gltf verified) vs Section 7 + nomination photos; stage-3 regression/orientation check done. Scores massing/openings/features/materials/footprint.
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Tower/belfry scaled down and centred over entry, but spire is short/pyramidal vs tall steep spire in photo, belfry louvers read as black lancets, and chimney remains a tall dark slab. ASSUMPTIVE dimension-convergence identity (26.2 m) cap applies.
footprintProblem: unsure-match

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Tall steep spire, cream louvered belfry and seated brick chimney now read, but assumptive dimension-convergence identity (26.2 m) cap stands
footprintProblem: unsure-match
