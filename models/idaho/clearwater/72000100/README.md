---
nrhp_ref: '72000100'
name: Pierce Courthouse
state: idaho
county: clearwater
city: Pierce
address: ID 11
gers_id: 78166f51-9fa6-486a-b5d2-151e7fabbc4a
overture_version: 4
status: finished
held_reason: null
lon: -115.798099025
lat: 46.49021035
eave_height_m: 4.9
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000100.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000100.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000100
sculpt: sculpt.py
anchor:
  lon: -115.798099025
  lat: 46.49021035
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a8fa3a1515f35cc00f5df525c03e47408a9c741115f35cc0da4f6b3fbe3e47408b016d0613f35cc0160cf846be3e474073bf9e0a13f35cc04a19822dc03e4740a8fa3a1515f35cc00f5df525c03e4740
  bbox:
  - -115.7981618
  - 46.4901809
  - -115.7980362
  - 46.4902398
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000100 — Pierce Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; exact-name match 33.2m from point, orientation from historic photo. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1862 two-story hewn-log courthouse 36x20ft, 16ft posts, square/half-pitch shake roof (3ft shakes), plank-sided cells with small light holes, later addition and interior remodel, outside retaining much original appearance except addition; historic photo shows steep gable end with vertical board siding, two upper windows, full-width shed porch on posts across gable front, side elevation plain. Photos viewed.

## Match decision

Chosen named 'Pierce Courthouse' 78166f51 61.3m2 9.5x6.4m true dist 33.2m west - exact-name identity and 36x20ft size convergence outweigh distance; REJECTED nearest 3351267d 61.5m2 12.4m north (unnamed, 6.2x14.8m elongated, wrong proportions for 36x20) and 511d0d6e 265m2 community-center-scale west. True distances recomputed; original score/distM not trusted (offset bug).
Chosen GERS `78166f51-9fa6-486a-b5d2-151e7fabbc4a` v4, true dist 33.2 m, area 61.3 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-115.798099025, 46.49021035), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.6×6.5 m u/v bounds (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 4.9 m / total 7.8 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.48, 0.38, 0.28, 1], roof [0.4, 0.34, 0.27, 1], accent [0.3, 0.24, 0.18, 1], texture board.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

Stage-5 fix (2026-12-30): full-width open shed porch on five posts across gable front (was enclosed box), two upper gable windows, regular side openings, undocumented chimney removed. Exact-name match 33.2 m from point - identity cap noted honestly. `rounds/stage-5.gltf` = candidate; sculpt.py verified run. Awaiting re-judge; no scores claimed.

Stage-6 fix (2026-12-30): porch roof one single shed plane + thin fascia (not gabled/segmented slabs); hewn-log course bands + notched corners; upper gable sash lit plain (not boarded); main eave thinned. Exact-name 33.2 m identity cap remains. `rounds/stage-6.gltf` = candidate; sculpt.py verified run; render-checked for window regularity/silhouette/orientation. Awaiting re-judge; no scores claimed.

## Judge reviews

# Judge — 72000100 Pierce Courthouse (clearwater, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 4/2/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Openings are very sparse and full-width shed porch on posts across the gable front is weak; exact-name match is 33.2 m from point
footprintProblem: unsure-match

Photo: steep-gabled 36x20 ft hewn-log courthouse, vertical-board gable, two upper windows, shed porch. Model size (61.3 m2) and steep gable converge with the exact-name candidate, outweighing distance, but porch/openings need strengthening.

## Independent re-judge (stage-5, 2026-12-30)

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: steep gable and full-width open post porch now match photo (enclosed stage-3 box and undocumented chimney gone), but porch roof is gabled slabs not a shed roof, upper gable windows are weak/boarded-looking and walls read board siding not hewn log
footprintProblem: unsure-match — exact-name 61.3 m2 outline at 33.2 m with 36x20 ft size convergence; distance keeps fit at 3, not higher

## Independent re-judge (stage-6, 2026-12-30)

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: steep gable front with two upper windows, full-width single-plane shed porch on posts, regular side openings and hewn-log course bands match photo/text with no regression; largest gap is brown board palette vs weathered hewn log
footprintProblem: unsure-match — exact-name 61.3 m2 outline at 33.2 m with 36x20 ft size convergence; distance keeps fit at 3, not higher
