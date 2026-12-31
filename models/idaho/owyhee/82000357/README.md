---
nrhp_ref: '82000357'
name: Owyhee County Courthouse
state: idaho
county: owyhee
city: Murphy
address: ID 45
gers_id: 12876172-8bb0-4edf-bed2-c6961038938f
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.551157214
lat: 43.216721477
eave_height_m: 4.7
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000357.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000357.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000357
sculpt: sculpt.py
anchor:
  lon: -116.551157214
  lat: 43.216721477
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001700000026b330fa40235dc0d358b1aec09b4540770f75c446235dc09f4033e3c89b45405e6b4a0d48235dc0d06ee305c79b45408da72f9548235dc0d5873fd4c79b4540b0a5ec994a235dc0248d1bc8c49b45404626e0d748235dc0731c2e28c29b45406a4716d547235dc01f189bb1c39b4540354ef9c646235dc07f541e38c29b4540159c0b6d4a235dc028ab3308bd9b454010864bd848235dc0479c0425bb9b4540f85a86ee48235dc0d7906e3ab89b45408272dbbe47235dc03799a729b89b4540f3b7f3b347235dc0fbf6bf6db79b45409fcd058948235dc0323ecc5eb69b4540d0ca074e47235dc08ceb2983b49b4540b26fdd8346235dc08528ba89b59b45409648fd5044235dc0e0096245b29b4540fd080d0e40235dc0e3c85e4ab89b4540d221cbdd42235dc07c952133bc9b45407308c14f41235dc01c6d0b85be9b45407fcd830541235dc0da35c6f3be9b4540c12f3f8141235dc07a13e8b8bf9b454026b330fa40235dc0d358b1aec09b4540
  bbox:
  - -116.55142974853516
  - 43.21637725830078
  - -116.55078125
  - 43.217071533203125
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000357 — Owyhee County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; merged courthouse+additions footprint. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1936 single-story brick/concrete Art Deco courthouse, rectangular 105ft2in x 63ft plan lateral to street, additions both ends/rear in compatible reddish brick maintaining flat cornice, centered slightly outset entrance, five tall four-part windows each side plus one in end setbacks, cast-concrete square-arch entry with fluted pilasters, sunburst/frieze entablature, incised legend panel stepped above cornice, fluted concrete coping, four outset string courses above windows. Photos from north and entry viewed; lettering not modelled.

## Match decision

Chosen GERS `12876172-8bb0-4edf-bed2-c6961038938f` v3, true dist 0.0 m,
area 2192.9 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Point-in-footprint named 'Owyhee County Courthouse', 2192.9 m2 merged original+additions complex (original alone ~615 m2); identity exact by name+point, footprint_problem merged. Modelled original front block with end/rear additions inside merged outline, front NE.
Note: supplied idaho-matches.json scores/distances contain a scaling bug
(scaled outline vs origin; point-in flags ~120 m east of NRHP points), so
distances/identity here were recomputed from Overture 2026-12-16.0 outlines
in the tranche cache against the NRHP point, name and nomination dimensions.
Anchor = footprint ring vertex-mean (-116.551157214, 43.216721477), never the NRHP point
(-116.55126587299998, 43.21692432300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 66.9×51.2 m envelope on footprint axes
   (u at -45°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 4.7 m / total 5.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (HELD round, tranche1-3)

Original block rebuilt at stated 105ft2in x 63ft (32.1 x 19.2 m) inside merged outline, with end setbacks; end/rear additions subordinate, set back, own plain coping; full-width coping slab removed; five regular four-part windows per side on wall plane; fluted pilasters, sunburst discs, stepped legend panel, string courses on original front only. Identity exact but merged-footprint cap remains; addition placement within outline approximate.
`rounds/stage-5.gltf` = `candidate.gltf` (verified run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md and county index unchanged by this round.

## Stage 6 fix

Front windows enlarged to tall four-part units (0.85-4.05 m, centre mullion, string courses restacked above); entry rebuilt with door and sidelights on the surround face (door was buried inside the surround block behind a black recess slab); sunburst discs enlarged with rays; legend panel given brick field, concrete tablet and stepped coping so it reads; end-addition end windows and rear-addition windows/door added (were blank slabs). Identity exact, merged-footprint cap remains.
`rounds/stage-6.gltf` = `candidate.gltf` (verified no-arg run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md unchanged by this round.

## Judge reviews

# Judge review — 82000357 Owyhee County Courthouse

Independent critical judge (did not sculpt this model). Render of
`candidate.gltf` inspected against nomination Section 7 text and Photos
PDF sheets in the tranche cache; identity checked against `rematch.json`
true distances (recomputed from Overture outlines, not the scaled
idaho-matches.json). Regression/detail pass: window regularity, bay
rhythm and silhouette details checked against text+photos; unseen
elevations are undocumented, not credited as verified.

Scores: massing=2.5 openings=2.5 features=3.0 materials=3.5 footprint=2.0 mean=2.70
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Modelled complex is ~48 m wide with a full-width coping slab burying the flat cornice and windows detaching/floating in render; original 32 m Art Deco block with five tall four-part windows per side does not read.
footprintProblem: merged-footprint

Identity: Point-in-footprint, named 'Owyhee County Courthouse', 0.0 m - identity exact, but 2,192.9 m2 merged original+additions vs ~615 m2 original (105x63 ft); merged flagged.

Notes: Entry arch/entablature/legend panel present but fluted pilasters, sunburst frieze, string courses and stepped setbacks are absent or slab-like. Silhouette is a flat merged slab, not the photo's low brick block. Reddish brick plausible.

Fixes for next round: Rebuild original block at 105x63 ft inside merged outline, additions subordinate/set back, remove coping slab, regular tall windows, entry detail.

Pass bar: mean >=3.5, no category <3, footprint >=3. Ship everything
with quality noted either way; a held verdict triggers another round,
not exclusion.

## Independent re-judge (stage-5, tranche1-3)
Render (4 azimuths, candidate.gltf = rounds/stage-5.gltf verified) vs Section 7 + nomination photos; stage-3 regression/orientation check done. Scores massing/openings/features/materials/footprint.
Final scores: 3.5/3.0/3.0/3.0/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Original 105x63 ft block now reads inside the merged outline, but front windows are short/small vs the tall four-part windows in photo, entry is a black void with sunburst discs as dots and no stepped legend panel reading; additions are blank slabs. Identity exact, merged-footprint cap applies.
footprintProblem: merged-footprint

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3/4/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: Tall four-part front windows, entry and stepped legend panel now read, but merged outline additions are huge blank slabs dominating original 105x63 ft block
footprintProblem: merged
