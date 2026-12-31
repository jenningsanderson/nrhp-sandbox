---
nrhp_ref: '100000958'
name: Institute Canal Company Pump House
state: idaho
county: washington
city: Weiser
address: S. end of Fairview St. at the Galloway Canal
gers_id: 290f27d9-3a1b-49f7-8159-a27cf5ab0c3d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.96999285000001
lat: 44.256630225
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000958.pdf
  nomination_photos: included in NPS Text PDF (Photos PDF not digitized, placeholder
    returned)
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000958
sculpt: sculpt.py
anchor:
  lon: -116.96999285000001
  lat: 44.256630225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e9706369163e5dc031a9eb9ada204640cb29a677163e5dc003e9071ad8204640629c6450123e5dc04a8160e9d720464080e32142123e5dc00d011b6bda204640e9706369163e5dc031a9eb9ada204640
  bbox:
  - -116.9701213
  - 44.2565891
  - -116.9698644
  - 44.2566713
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

# 100000958 — Institute Canal Company Pump House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1919 one-story brick pump house 20x58 ft, variegated red brick common bond, concrete buttressed foundation/piers, medium front-gabled asphalt roof, triangular knee brackets, open eaves, east facade slat double door segmental arch + gable window, north no windows + NW door + foundation pipe arches, west 2 segmental windows + gable window, south 6 windows 3 paired sets. NPS Text PDF incl photos (Photos PDF not digitized placeholder).

## Match decision

Score38.7 margin, 1.3m, 20.2x8.5m merged foundation; documented 58x20ft inset u-8.8..8.8 v-3..3.
Candidate score 38.7, dist 1.3m, area 171.0m2, evidence ['dist 1.3m'].
Anchor = footprint ring vertex-mean (-116.96999285000001, 44.256630225), never the NRHP point [-116.96984822899998, 44.256651702000056].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -1.8deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 3.6 m / total 6.2 m from nomination stories/dimensions and photo proportion.
Wall [0.56, 0.3, 0.22, 1], roof [0.32, 0.3, 0.28, 1], accent [0.88, 0.84, 0.74, 1], texture brick — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), light metal roof colour, south six windows in three paired segmental sets, east slat double door with horizontal slats, buttressed foundation piers, north pipe arches, enlarged knee brackets. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

# Independent judge — stage-3 — 100000958 Institute Canal Company Pump House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 3.5
- openings/bays: 2.5
- features: 2.5
- materials/color: 3
- footprint fit: 3
- mean: 2.90

## Verdict
HELD

## Largest discrepancy
South six windows in three paired sets incomplete, east slat double door renders as fan/X motif, knee brackets are dots, buttressed foundation/piers and pipe arches weak; roof too dark vs light metal in Text-PDF photos (Photos PDF placeholder).

## footprintProblem
merged — 1.3 m, 20.2x8.5 m merged foundation, documented 58x20 ft inset; capped at 3

One-story variegated-red-brick front-gabled pump house at documented scale matches Section 7/Text photos.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 2.90). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3.5/3.5/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: South paired windows and east door now read; north brackets are dots, pipe arches weak and roof too light vs asphalt shingles
footprintProblem: one-of-several
