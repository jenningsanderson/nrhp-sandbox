---
nrhp_ref: '11000699'
name: St. Maries Masonic Temple No. 63
state: idaho
county: benewah
city: St. Maries
address: 208 S. 8th St.
gers_id: c0acdd1e-dbf7-43be-a1e1-80c98594b6de
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.568466613
lat: 47.316963638
eave_height_m: 9.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000699.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000699.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000699
sculpt: sculpt.py
anchor:
  lon: -116.568466613
  lat: 47.316963638
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ec8a749a60245dc012c2fe4696a8474090ffb8b365245dc09544f64196a847401382b0ae65245dc0c9b898558ea84740e68585a460245dc0dbf5775b8ea84740100533a660245dc03f6df9ed90a84740dbac551660245dc0d42cd0ee90a847403acc971760245dc0f6e2d58393a84740c30bc79860245dc06123ff8293a84740ec8a749a60245dc012c2fe4696a84740
  bbox:
  - -116.56871032714844
  - 47.316837310791016
  - -116.56835174560547
  - 47.31709289550781
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000699 — St. Maries Masonic Temple No. 63

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; merged footprint, temple modelled inset. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

Three-story Neoclassical/Greek Revival Masonic temple, footprint 37x81 ft, east-west, front west, concrete/stucco raised foundation, gabled composition roof, entry door glass-block trim pedimented hood consoles split stairs, foundation 1/1 windows flanking, four colossal inset pilasters with ionic-like volutes supporting large pediment/entablature, two louvered vents in pediment, 1/1 windows between pilasters with bracketed sills and 8-triangular-pane fixed windows above, north elevation west third mimics front, rear five foundation windows, south mirror, chimney near SE roof. Exterior photo looking northeast viewed (Photos in Text PDF; Photos PDF is a 1.9KB stub).

## Match decision

Chosen GERS `c0acdd1e-dbf7-43be-a1e1-80c98594b6de` v2, true dist 0.0 m,
area 649.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Point-in-footprint 649.8 m2 but outline 23.5x26.8 m is merged/oversize vs stated 11.3x24.7 m temple; identity by point+corner lot, footprint_problem merged. Temple modelled as 24.7x11.3 m block in western/northern part of outline, front west.
Note: supplied idaho-matches.json scores/distances contain a scaling bug
(scaled outline vs origin; point-in flags ~120 m east of NRHP points), so
distances/identity here were recomputed from Overture 2026-12-16.0 outlines
in the tranche cache against the NRHP point, name and nomination dimensions.
Anchor = footprint ring vertex-mean (-116.568466613, 47.316963638), never the NRHP point
(-116.56856748499996, 47.31698031800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.9×26.8 m envelope on footprint axes
   (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 9.2 m / total 11.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (HELD round, tranche1-3)

North/south fenestration corrected per text/photo: tall windows in western third only under pedimented hood, five foundation windows with small high paired windows over rear two-thirds; triangular pediment with raking cornice and paired louver vents over colossal pilasters; light concrete foundation. Merged/oversize footprint cap remains; inset placement within outline unverified.
`rounds/stage-5.gltf` = `candidate.gltf` (verified run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md and county index unchanged by this round.

## Stage 6 fix

Foundation band offset lowered (0.08->0.02) so it no longer buries the foundation windows, which are enlarged to tall 1.1x1.8 m units (front, sides, and rear five added); entry widened/tallened with glass-block sidelights and trim surround, wider steps. Merged/oversize footprint cap remains; inset placement unverified.
`rounds/stage-6.gltf` = `candidate.gltf` (verified no-arg run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md unchanged by this round.

## Judge reviews

# Judge review — 11000699 St. Maries Masonic Temple No. 63

Independent critical judge (did not sculpt this model). Render of
`candidate.gltf` inspected against nomination Section 7 text and Photos
PDF sheets in the tranche cache; identity checked against `rematch.json`
true distances (recomputed from Overture outlines, not the scaled
idaho-matches.json). Regression/detail pass: window regularity, bay
rhythm and silhouette details checked against text+photos; unseen
elevations are undocumented, not credited as verified.

Scores: massing=3.5 openings=2.5 features=3.0 materials=3.0 footprint=2.5 mean=2.90
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: North elevation fenestration is wrong: model repeats six tall windows, photo (looking northeast) shows tall windows only in west third and small high windows east; pediment is not modelled as a triangle over the colossal pilasters.
footprintProblem: merged-footprint

Identity: Point-in-footprint 0.0 m but 649.8 m2, 23.5x26.8 m merged/oversize vs stated 37x81 ft (11.3x24.7 m) temple modelled inset; merged flagged, placement within outline unverified.

Notes: Three-storey gabled massing, pilasters, entablature, entry hood and chimney present in sculpt but front is weak in silhouette. Dark foundation band contradicts light concrete/stucco raised foundation. Exterior photo is in Text PDF; Photos PDF is a stub - labelled as such.

Fixes for next round: Fix north/south window pattern per photo, triangular pediment with vents, light foundation, confirm inset placement in merged outline.

Pass bar: mean >=3.5, no category <3, footprint >=3. Ship everything
with quality noted either way; a held verdict triggers another round,
not exclusion.

## Independent re-judge (stage-5, tranche1-3)
Render (4 azimuths, candidate.gltf = rounds/stage-5.gltf verified) vs Section 7 + nomination photos; stage-3 regression/orientation check done. Scores massing/openings/features/materials/footprint.
Final scores: 3.5/3.0/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Pediment and corrected north fenestration (tall west third, small high east) now read, but foundation windows are tiny slits vs tall foundation windows in photo and front entry door barely reads. Merged/oversize footprint, inset placement unverified.
footprintProblem: merged-footprint

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Tall foundation windows and entry now read under pediment, but side fenestration sparse and merged/oversize footprint inset placement unverified
footprintProblem: merged
