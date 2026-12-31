---
nrhp_ref: '85003425'
name: Woolley Apartments
state: idaho
county: bannock
city: Pocatello
address: 303 N. Hayes Ave.
gers_id: 15c0e1e4-e651-435c-8282-6e3c01759543
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.45589403333334
lat: 42.861600833333334
eave_height_m: 13.2
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003425.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003425.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003425
sculpt: sculpt.py
anchor:
  lon: -112.45589403333334
  lat: 42.861600833333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000358af6c22e1d5cc0cbe89150446e45404a1e99582a1d5cc0cec133a1496e45408b55dee9291d5cc02ee411dc486e4540a49de458281d5cc07b336abe4a6e4540a86851442b1d5cc0e31934f44f6e4540cbaec5b82c1d5cc0d8b969334e6e45400dfd135c2c1d5cc04f4c288e4d6e4540647b88a1301d5cc0885d2569486e4540290417d0301d5cc081b45abb486e45402e90a0f8311d5cc06aa6d656476e4540b87f1b182f1d5cc0cc368133426e4540779329302e1d5cc0676bd84a436e4540358af6c22e1d5cc0cbe89150446e4540
  bbox:
  - -112.456175
  - 42.8613953
  - -112.4555876
  - 42.861815
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003425 — Woolley Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Four-story brick Prairie/Craftsman apartments, east front 5 bays (recessed 2nd/4th single 4/1, 1st/5th triple 6/1, center entrance sidelights/transom, stair windows), north/south 14 bays with six projecting wood bays alternating recessed, wide entablature + sheet-metal cornice, concrete foundation. Photos NW: flat parapet, projecting bay towers.

## Match decision

Point-in-footprint 15c0e1e4 score90, 44.4x23.9m complex polygon; modelled as main block with projecting side bays, not overscaled slab.
Candidate score 90.0, dist 0.0m, area 831.5m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-112.45589403333334, 42.861600833333334), never the NRHP point [-112.45575851799998, 42.86171425300006].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 39.2deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 13.2 m / total 13.6 m from nomination stories/dimensions and photo proportion.
Wall [0.52, 0.28, 0.2, 1], roof [0.32, 0.3, 0.28, 1], accent [0.72, 0.62, 0.5, 1], texture brick — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), roof-coloured flat roof/parapet, wide entablature with dentils, all six projecting wood bays fenestrated front and sides, east triple pattern completed, west rhythm added. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

# Independent judge — stage-3 — 85003425 Woolley Apartments

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 3
- openings/bays: 2
- features: 2
- materials/color: 3
- footprint fit: 3
- mean: 2.60

## Verdict
HELD

## Largest discrepancy
Six projecting wood bays and 14-bay side rhythm do not read (one long elevation near-blank), east 5-bay triple/single pattern and wide entablature/sheet-metal cornice weak, windows tiny X units, flat roof wall-coloured.

## footprintProblem
merged/complex — point-in-footprint but 44.4x23.9 m complex polygon modelled as main block + bays; capped at 3

Four-story brick apartment massing and cornice band match NW photos in outline.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 2.60). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3.5/3.5/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Projecting bays now read but are brick with single windows vs wood bays with triple sash; entablature is a plain cream band
footprintProblem: one-of-several
