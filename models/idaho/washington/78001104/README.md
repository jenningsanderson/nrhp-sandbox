---
nrhp_ref: '78001104'
name: Drake, Col. C. F., House
state: idaho
county: washington
city: Weiser
address: 516 E. Main St.
gers_id: 7f6aeaa8-910c-40ff-827d-11bd36cbc433
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.9604222375
lat: 44.246623712499996
eave_height_m: 6.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001104.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001104.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001104
sculpt: sculpt.py
anchor:
  lon: -116.9604222375
  lat: 44.246623712499996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000017612fb9763d5dc0bdf039668f1f464082a158b8763d5dc0aa7f10c9901f4640b741edb7763d5dc0c7365fdb911f4640ede181b7763d5dc097f441e0921f4640b79a75c6773d5dc02cb418e1921f464081fae0c6773d5dc05cf635dc911f46407b7c8c03793d5dc0f1b50cdd911f4640da9bce04793d5dc0e66fe7678f1f464017612fb9763d5dc0bdf039668f1f4640
  bbox:
  - -116.9605114
  - 44.2465637
  - -116.9603709
  - 44.2466699
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001104 — Drake, Col. C. F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1899-1900 two-story Shingle Style, large centered octagonal tower, curving wrap porch right enclosed, centered bay beveled transom, left Queen Anne window + inset sleeping porch jerkinhead, east/west gable spindle ornaments, oak door, clapboard first story shingles above two patterns, rear addition. Photo front south: conical tower roof ball finial, porch/bay right, sleeping porch left.

## Match decision

Nearest 7f6aeaa8 13.9m <=25m matching-road (E Main) assumptive flagged; 11.2x11.7m.
Candidate score 26.1, dist 13.9m, area 110.3m2, evidence ['dist 13.9m'].
Anchor = footprint ring vertex-mean (-116.9604222375, 44.246623712499996), never the NRHP point [-116.96029419999996, 44.24678275000008].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 6.4 m / total 11.2 m from nomination stories/dimensions and photo proportion.
Wall [0.72, 0.68, 0.6, 1], roof [0.45, 0.4, 0.36, 1], accent [0.86, 0.84, 0.78, 1], texture wood — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), enlarged centred octagonal tower with sash each level, curving wrap porch with columns/balustrade/conical cap, Queen Anne picture sash, jerkinhead sleeping porch, rear/side rhythm. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

# Independent judge — stage-3 — 78001104 Drake, Col. C. F., House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 2.5
- openings/bays: 2
- features: 2.5
- materials/color: 3
- footprint fit: 3
- mean: 2.60

## Verdict
HELD

## Largest discrepancy
Centered octagonal tower displaced/undersized, curving wrap porch and inset sleeping porch/jerkinhead missing (small boxes), bay/Queen Anne windows sparse X sash vs south photo.

## footprintProblem
assumptive — nearest 13.9 m matching-road, 11.2x11.7 m; capped at 3

Conical tower roof/ball finial and shingle/clapboard palette present.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 2.60). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3/3/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Centered tower cone squat, curving wrap porch reads as boxes, beige wall and invented rear grid
footprintProblem: unsure-match
