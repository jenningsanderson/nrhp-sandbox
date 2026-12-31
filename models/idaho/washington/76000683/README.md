---
nrhp_ref: '76000683'
name: Knights of Pythias Lodge Hall
state: idaho
county: washington
city: Weiser
address: 30 E. Idaho St.
gers_id: 70735665-9cfd-4707-9dc4-4a3a86fb1690
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.9692013
lat: 44.2464199
eave_height_m: 9.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000683.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000683.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000683
sculpt: sculpt.py
anchor:
  lon: -116.9692013
  lat: 44.2464199
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003288b432063e5dc021f5e857841f4640e624ef77033e5dc09ad8d7158e1f46409cd61297083e5dc045a0fa07911f4640e839d8510b3e5dc0cdbc0b4a871f46403288b432063e5dc021f5e857841f4640
  bbox:
  - -116.9694409
  - 44.2462263
  - -116.9689617
  - 44.2466135
publishable: false
footprint_problem: one-of-several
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

# 76000683 — Knights of Pythias Lodge Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1904 Pythian Castle, two-story 32x100 ft cut-stone, faces south, first-floor store plate glass + glass door east corner, 3 stone columns Romanesque arches, stone band, large centered stained-glass window corbelled Tudor arch flanked double-hung Tudor arches, 4 cylindrical pilasters, interior pair miniature towers flagstaffs, crenellated battlements, sculptured stone. Photo looking north.

## Match decision

Score37.7, 2.3m, but 951m2 merged Zions Bank block; historic 32x100ft inset v-4.9..4.9 u-17.8..12.7 from south front, bank demoted/not modelled.
Candidate score 37.7, dist 2.3m, area 951.2m2, evidence ['dist 2.3m'].
Anchor = footprint ring vertex-mean (-116.9692013, 44.2464199), never the NRHP point [-116.96906198299996, 44.24629028800007].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 68deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 9.2 m / total 11.4 m from nomination stories/dimensions and photo proportion.
Wall [0.62, 0.54, 0.44, 1], roof [0.32, 0.3, 0.28, 1], accent [0.78, 0.7, 0.58, 1], texture stone — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), roof-coloured flat roof, enlarged stained-glass Tudor window and flankers, plate-glass Romanesque storefront arches with stone columns, pilasters, crenellated battlements around parapet, invented long-side sash removed. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

# Independent judge — stage-3 — 76000683 Knights of Pythias Lodge Hall

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 3
- openings/bays: 2
- features: 3
- materials/color: 3.5
- footprint fit: 2.5
- mean: 2.80

## Verdict
HELD

## Largest discrepancy
Castle facade compressed to narrow end: large stained-glass Tudor window, Romanesque storefront arches/columns and crenellated battlements weak, long sides blank with invented X windows.

## footprintProblem
merged — 2.3 m but 951 m2 merged Zions Bank block, historic 32x100 ft inset from south front; capped at 2.5

Cut-stone block, cylindrical pilasters/turrets and flagstaffs match north photo.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 2.80). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Crenellations invented around all sides and long walls blank; castle facade compressed, height excessive for two stories
footprintProblem: one-of-several
