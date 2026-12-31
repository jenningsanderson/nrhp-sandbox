---
nrhp_ref: '87001580'
name: Benewah County Courthouse
state: idaho
county: benewah
city: St. Maries
address: College Ave. and Seventh St.
gers_id: 61818c54-ab99-4613-a881-4e3fd9d8371d
overture_version: 2
status: finished
held_reason: null
lon: -116.567151487
lat: 47.315070287
eave_height_m: 13.0
total_height_m: 13.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001580.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001580.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001580
sculpt: sculpt.py
anchor:
  lon: -116.567151487
  lat: 47.315070287
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000582a55f47245dc009956e0157a84740f648de944d245dc09e82572657a84740d2e5289b4d245dc07b849a2155a84740c0779b374e245dc06342cc2555a847403df5a33c4e245dc088c2c2a453a84740b58762974d245dc034c467a153a84740bba35a9f4d245dc01e46521c51a847402f185c7347245dc0895869f750a847400582a55f47245dc009956e0157a84740
  bbox:
  - -116.56727600097656
  - 47.314964294433594
  - -116.56684112548828
  - 47.31516647338867
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001580 — Benewah County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1924 detached three-story Neoclassical courthouse on raised basement, rectangular plan, five-bay front divided by terra-cotta attached columns/brick pilasters, each bay three vertical window sections, middle three bays recessed, centered entrance, ivory pressed brick street sides (north/east), red brick other walls, concrete foundation, flat roof, 1/1 sash singly/groups of three, diagonal-muntin window banks upper center bays, basketweave/diamond raised-brick panels, terra-cotta entry surround rosette, bracketed entablature, denticulated terra-cotta cornice. Photo from northeast viewed.

## Match decision

Chosen GERS `61818c54-ab99-4613-a881-4e3fd9d8371d` v2, true dist 0.0 m,
area 599.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Point-in-footprint named 'Benewah County Courthouse', 599.6 m2, 31.6x20.9 m; exact name+point identity.
Note: supplied idaho-matches.json scores/distances contain a scaling bug
(scaled outline vs origin; point-in flags ~120 m east of NRHP points), so
distances/identity here were recomputed from Overture 2026-12-16.0 outlines
in the tranche cache against the NRHP point, name and nomination dimensions.
Anchor = footprint ring vertex-mean (-116.567151487, 47.315070287), never the NRHP point
(-116.56688941499999, 47.31506634800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.6×20.9 m envelope on footprint axes
   (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 13.0 m / total 13.7 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (HELD round, tranche1-3)

Middle three front bays recessed 0.8 m behind outer bays; bay pilasters/columns with capitals/bases on bay planes; three-section window banks per bay with diagonal muntins on centre bays; two-tone brick (ivory street front/east, red south/west via reddened roof material); diamond/basketweave panels, rosette entry. Identity exact.
`rounds/stage-5.gltf` = `candidate.gltf` (verified run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md and county index unchanged by this round.

## Judge reviews

# Judge review — 87001580 Benewah County Courthouse

Independent critical judge (did not sculpt this model). Render of
`candidate.gltf` inspected against nomination Section 7 text and Photos
PDF sheets in the tranche cache; identity checked against `rematch.json`
true distances (recomputed from Overture outlines, not the scaled
idaho-matches.json). Regression/detail pass: window regularity, bay
rhythm and silhouette details checked against text+photos; unseen
elevations are undocumented, not credited as verified.

Scores: massing=3.5 openings=3.0 features=3.0 materials=3.0 footprint=4.0 mean=3.30
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Five-bay front does not read: middle three bays are not recessed, attached columns/pilasters appear only as front posts, and three-section window banks with diagonal muntins are regular single windows.
footprintProblem: none

Identity: Point-in-footprint, named 'Benewah County Courthouse', 0.0 m, 599.6 m2 - identity exact and footprint fit good.

Notes: Flat-roof three-storey block on raised basement and cornice band match silhouette. Ivory pressed brick (street sides) vs red brick (other walls) is uniform ivory; diamond/basketweave panels are square approximations; entry surround/rosette token.

Fixes for next round: Recess centre bays, bay pilasters/columns, grouped window banks, two-tone brick, terra-cotta entry/cornice detail.

Pass bar: mean >=3.5, no category <3, footprint >=3. Ship everything
with quality noted either way; a held verdict triggers another round,
not exclusion.

## Independent re-judge (stage-5, tranche1-3)
Render (4 azimuths, candidate.gltf = rounds/stage-5.gltf verified) vs Section 7 + nomination photos; stage-3 regression/orientation check done. Scores massing/openings/features/materials/footprint.
Final scores: 3.5/4.0/3.5/3.5/4.0 = 3.70
Verdict: PASS
Largest discrepancy: Five-bay front with recessed centre bays, pilasters, three-section banks and diagonal muntins now reads against northeast photo; largest remaining error is the red-brown flat roof plane/thin cornice and over-dark basement band. No regression, identity exact.
footprintProblem: none
