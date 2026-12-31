---
nrhp_ref: '79000774'
name: Kootenai Inn
state: idaho
county: benewah
city: St. Maries
address: 130 N. 9th St.
gers_id: 70422949-3847-4397-8ba9-f434bb6d21d3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.569132225
lat: 47.3169878
eave_height_m: 9.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000774.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000774.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000774
sculpt: sculpt.py
anchor:
  lon: -116.569132225
  lat: 47.3169878
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e7bfacf56a245dc07d86263f98a847407afd497c6e245dc01d50db2b98a84740f74c405d6e245dc0a6b4a3dd8da847402f6f0ed76a245dc005ebeef08da84740e7bfacf56a245dc07d86263f98a84740
  bbox:
  - -116.56924438476562
  - 47.31682205200195
  - -116.56900787353516
  - 47.31714630126953
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000774 — Kootenai Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1910 three-story Tudor-emulating inn, rectangular with east side addition (1920s, same style), gabled roof overhanging eaves exposed rafters, brick veneer first two stories (first painted white), half-timber-and-stucco third-story facade, veranda wraps north/east/west with low hipped roof on square columns, paired double-hung windows first two stories, wider single third-story windows, lobby entered north side of east addition. Photo from north viewed.

## Match decision

Chosen GERS `70422949-3847-4397-8ba9-f434bb6d21d3` v2, true dist 2.6 m,
area 568.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest footprint 2.6 m, 568.5 m2, 16.2x35.0 m N-S; fits inn+veranda+east wing. Next candidate is Masonic temple footprint east, rejected.
Note: supplied idaho-matches.json scores/distances contain a scaling bug
(scaled outline vs origin; point-in flags ~120 m east of NRHP points), so
distances/identity here were recomputed from Overture 2026-12-16.0 outlines
in the tranche cache against the NRHP point, name and nomination dimensions.
Anchor = footprint ring vertex-mean (-116.569132225, 47.316987800), never the NRHP point
(-116.56899067199998, 47.31700889800004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.8×35.0 m envelope on footprint axes
   (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 9.6 m / total 13.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (HELD round, tranche1-3)

Low hipped veranda roof wrapping north/east/west (east interrupted by wing) on square columns with geometric capitals; white-painted first storey; stucco third storey with half-timber studs/rails on front, west and east faces and in gable; exposed rafter tails. Identity sound.
`rounds/stage-5.gltf` = `candidate.gltf` (verified run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md and county index unchanged by this round.

## Stage 6 fix

Veranda decks added under all columns (they started at 0.35 m, floating); east columns restricted to the east veranda roof/deck length (south pair was detached beyond the slab); veranda hip ridges raised (4.25->4.6 m) with fasciae on north/west/east; first-storey openings under veranda added/tallened (main north door, west doors, east door, taller windows). Identity sound, no footprint cap.
`rounds/stage-6.gltf` = `candidate.gltf` (verified no-arg run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md unchanged by this round.

## Judge reviews

# Judge review — 79000774 Kootenai Inn

Independent critical judge (did not sculpt this model). Render of
`candidate.gltf` inspected against nomination Section 7 text and Photos
PDF sheets in the tranche cache; identity checked against `rematch.json`
true distances (recomputed from Overture outlines, not the scaled
idaho-matches.json). Regression/detail pass: window regularity, bay
rhythm and silhouette details checked against text+photos; unseen
elevations are undocumented, not credited as verified.

Scores: massing=3.0 openings=3.0 features=2.5 materials=2.5 footprint=3.5 mean=2.90
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Veranda is flat slabs on columns, not the low hipped veranda roof wrapping north/east/west in Section 7/photo; half-timber-and-stucco third storey is only front studs over uniform brick.
footprintProblem: none

Identity: Nearest footprint 2.6 m, 568.5 m2, 16.2x35.0 m fits inn+veranda+east wing; next candidate is the Masonic temple footprint, correctly rejected. Identity sound.

Notes: Three-storey gabled massing and east addition present, but first storey should be painted white brick, third stucco/half-timber - palette is uniform brick. Paired windows regular; exposed rafters/overhanging eaves weak. North gable silhouette under-reads.

Fixes for next round: Hipped veranda roof, white first storey, stucco+half-timber third storey all sides, rafter tails.

Pass bar: mean >=3.5, no category <3, footprint >=3. Ship everything
with quality noted either way; a held verdict triggers another round,
not exclusion.

## Independent re-judge (stage-5, tranche1-3)
Render (4 azimuths, candidate.gltf = rounds/stage-5.gltf verified) vs Section 7 + nomination photos; stage-3 regression/orientation check done. Scores massing/openings/features/materials/footprint.
Final scores: 3.0/3.0/2.5/3.0/3.5 = 3.00
Verdict: HELD
Largest discrepancy: Half-timber third storey now wraps, but veranda roof reads as a flat shed slab not a low hipped roof and several veranda columns stand detached/floating beyond the slab ends in all azimuths (pre-existing at stage-3, not fixed); first-storey openings under veranda largely missing.
footprintProblem: none

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3/3.5/3.5/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Veranda columns/decks seated and first-storey openings added, but elongated mass and flat veranda slabs lose compact three-storey half-timbered front of photo
footprintProblem: none
