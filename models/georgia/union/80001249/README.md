---
nrhp_ref: '80001249'
name: Old Union County Courthouse
state: georgia
county: union
city: Blairsville
address: Courthouse Sq.
gers_id: f92bafa7-3428-4b12-8280-f9e8a821d583
overture_version: 4
status: finished
held_reason: null
lon: -83.95845206666667
lat: 34.8760879
eave_height_m: 8.2
total_height_m: 17.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001249.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001249.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001249
  mapillary: image 1459774845010807 by SugarFreePro, CC BY-SA 4.0 (local package only)
sculpt: sculpt.py
anchor:
  lon: -83.95845206666667
  lat: 34.8760879
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000af18bf3a58fd54c0698b6b7c267041406d9626005afd54c0bdbd10172570414014234be658fd54c0b9de36532170414074e904d957fd54c0d134722722704140928f824c57fd54c0d8e3744820704140c2eb449355fd54c08ab6bea321704140f843222356fd54c0d00028902370414099f9693755fd54c0e223624a24704140d40e7f4d56fd54c09809d00028704140af18bf3a58fd54c0698b6b7c26704140
  bbox:
  - -83.9586182
  - 34.8759852
  - -83.9583262
  - 34.8762208
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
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

# 80001249 — Old Union County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no file).
Status held: stage-5 fix applied, awaiting independent re-judge. Stage-3 judge: 3/4/3/4/4 = 3.60 PASS.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1899 Romanesque (Richardsonian) courthouse, Golucke & Stewart, brick with stone trim, cross plan, round-arch motif inside and out; nomination (1980, poor condition) says original clock tower removed and some decorative turrets missing, main entrance projecting stoop under Richardsonian stone-trimmed arch (tower was extension of this), matching two-story pavilions framing entry with triple blind arcades and pilasters on second story, stone stringcourse encircling, hipped roof with intersecting gables. NPS Photos PDF is a 1-page not-digitized placeholder; Mapillary image 1459774845010807 by SugarFreePro (CC BY-SA 4.0, 2025) viewed: red brick, white stringcourse, arched windows, corner pinnacle, chimneys, and a restored white clock cupola with arched belfry now present.

## Match decision

Chosen GERS `f92bafa7-3428-4b12-8280-f9e8a821d583` v4, score 79.9, dist 0.1 m,
area 395.7 m², sources OpenStreetMap, Microsoft ML Buildings. score 79.9, dist 0.1m, exact name, margin 77.0; outline = main block 22.9x14.1m + front entrance arm 10.6x7.0m, matching cross/pavilion plan. Identity certain.
Anchor = footprint ring vertex-mean (-83.95845206666667, 34.8760879), never the NRHP point
(-83.95849001599998, 34.87618357100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 25.6°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, cupola/tower details as documented; lettering not modelled.

4. Judge gate (stage-4, no geometry change): 3/4/3/4/4 = 3.60 PASS. Largest discrepancy: restored clock tower contradicts 1980 text (removed); cupola fragmented open columns.
5. Fix (stage-5, = candidate): cupola rebuilt as solid white arched-belfry stage with arch openings on four sides under clock box; restored-tower vs nomination-text conflict NOT resolved here -- remains flagged for coordinator (2025 Mapillary current state vs 1980 text). Regression check vs stage-3: no complexity added beyond the judge's largest discrepancy/evidence; window regularity/silhouette preserved.

Heights eave 8.2 m / total 17.2 m from nomination form and photo
proportion (see sculpt.py SPEC note). Palette WALL [0.58, 0.26, 0.2, 1], ROOF [0.22, 0.24, 0.26, 1],
texture brick. Gaps/inference: Tower modelled as restored (Mapillary 2025), contradicting 1980 nomination text which records it removed — flagged, not smoothed. Bay counts on side/rear elevations inferred from Mapillary + round-arch rhythm; NPS photos not digitized.
Unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — georgia/union/80001249

Independent judge (Georgia j-ga13/14, separate from sculptor, LOCAL ONLY).
Method: read nomination Section 7/description and photos from cache-ga14 (text-only where Photos PDF is a not-digitized placeholder, noted below), viewed candidate render vs evidence, checked README match decision. Wall texture renders beige/pale in the PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: clock tower is modelled as restored (2025 Mapillary) contradicting the 1980 nomination text recording it removed, and the cupola renders fragmented — open columns under a clock box rather than the white arched-belfry cupola in the Mapillary crop
footprintProblem: none

Section 7 read; NPS Photos PDF not-digitized placeholder, judged also against Mapillary image 1459774845010807 by SugarFreePro (CC BY-SA 4.0, local crop viewed). Romanesque red-brick cross plan, front entrance arm with Richardsonian arch, flanking pavilions with triple blind arcades, round-arch windows regular on all elevations, encircling stone stringcourse, hipped roof with intersecting gables, corner pinnacles and chimneys match text/Mapillary. The restored-tower decision is flagged in README, not smoothed, but remains a text-vs-current-state conflict the coordinator should confirm. Red brick/white trim/dark roof palette correct. Footprint score 79.9, 0.1 m, exact name, main block plus entrance arm matches cross/pavilion plan.
Regression/detail check: arched windows regular per floor, pinnacles at corners, tower is a cupola not a spire/statue, no signage invented.

## Re-judge (rj-ga13/14, separate agent, LOCAL ONLY)
Method: re-read cache-ga14 Section 7 (NPS Photos PDF not-digitized placeholder) and Mapillary crop (image 1459774845010807 by SugarFreePro, CC BY-SA 4.0), rendered candidate.gltf (= stage-5, hash differs from stage-3) and compared vs evidence/README match. No sculpt.py edits.
Final scores: 3/4/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: clock tower is modelled as restored (2025 Mapillary current state) contradicting the 1980 nomination text recording it removed — flagged in README, coordinator to confirm which state to publish
footprintProblem: none

Stage-5 fix verified: cupola rebuilt as a solid white arched-belfry stage with arch openings on four sides under the clock box, matching the Mapillary crop instead of fragmented open columns. Romanesque red-brick cross plan, Richardsonian entrance arch, flanking pavilions with triple blind arcades, regular round-arch windows, encircling stone stringcourse, hipped roof with intersecting gables, corner pinnacles and chimneys match text/Mapillary. Red brick/white trim/dark roof palette correct. Footprint score 79.9, 0.1 m, exact name, main block plus entrance arm matches plan.
Regression/detail check: arched windows regular per floor, pinnacles at corners, tower is a cupola not a spire/statue, no signage invented; no regression vs stage-3.
