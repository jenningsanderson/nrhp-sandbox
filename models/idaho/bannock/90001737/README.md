---
nrhp_ref: '90001737'
name: A. F. R. Building
state: idaho
county: bannock
city: Pocatello
address: 501 N. Main St.
gers_id: 9afdca6b-1ed4-4357-82ed-3a17bc751f62
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.45464061666667
lat: 42.86520556666667
eave_height_m: 8.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001737.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001737.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001737
sculpt: sculpt.py
anchor:
  lon: -112.45464061666667
  lat: 42.86520556666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000837a4496161d5cc03d659016c26e45405e0ebbef181d5cc0b0123d3abf6e4540ed0a22f7191d5cc0af68290fc16e45401581fb4b1c1d5cc0b7d5ac33be6e4540a52daef1191d5cc0c5a97b09ba6e4540d7c3f242151d5cc07a13e8b8bf6e4540837a4496161d5cc03d659016c26e4540
  bbox:
  - -112.4548521
  - 42.8650524
  - -112.4544227
  - 42.8652981
publishable: false
footprint_problem: wrong-shape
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001737 — A. F. R. Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1903 two-story brick commercial, rectangular with cut-away corner entrance Main/Wyeth, flat roof, pressed-brick/sandstone Romanesque/Renaissance facades NE/SE, round/segmental arches, corbelled cornice, pilasters, carved A.F.R. panel (lettering not modelled), cast-iron storefront NE, double-hung sash. Photos east/south: arched upper windows, storefronts, parapet piers.

## Match decision

Score35.4 margin over 30.1, 4.6m, 30.3x18.4m; chosen 9afdca6b, historic block inset, corner entrance modelled at east corner.
Candidate score 35.4, dist 4.6m, area 433.0m2, evidence ['dist 4.6m'].
Anchor = footprint ring vertex-mean (-112.45464061666667, 42.86520556666667), never the NRHP point [-112.45437242999998, 42.86524391200004].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 39.4deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 8.6 m / total 9.0 m from nomination stories/dimensions and photo proportion.
Wall [0.58, 0.32, 0.24, 1], roof [0.32, 0.3, 0.28, 1], accent [0.88, 0.84, 0.74, 1], texture brick — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), roof-coloured flat roof, diagonal cut-away corner double entry, large cast-iron storefront picture windows with columns, sandstone bands, corbelled cornice and parapet piers. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

# Independent judge — stage-3 — 90001737 A. F. R. Building

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 3
- openings/bays: 2.5
- features: 2.5
- materials/color: 3.5
- footprint fit: 3
- mean: 2.90

## Verdict
HELD

## Largest discrepancy
Cut-away corner entrance and cast-iron storefronts missing (ground floor blank/triangle motifs), corbelled cornice/parapet piers and sandstone banding weak vs east/south photos.

## footprintProblem
inset — 4.6 m, 30.3x18.4 m historic block inset with corner entrance asserted at east corner; capped at 3

Two-story brick commercial block, arched upper windows and pilasters match Section 7.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 2.90). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Cut-away corner entrance still square; storefront glazing invented on south facade vs small documented windows
footprintProblem: wrong-shape
