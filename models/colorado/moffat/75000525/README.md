---
nrhp_ref: 75000525
name: Old Ladore School
state: colorado
county: moffat
city: Brown's Park
address: By Green River on SR 318
gers_id: f5a4eae2-b42a-4773-9f40-7c0fed18f3ce
overture_version: 1
status: finished
held_reason: null
lon: -108.89287165
lat: 40.7800635
eave_height_m: 3.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000525.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000525.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000525
sculpt: sculpt.py
anchor:
  lon: -108.89287165
  lat: 40.7800635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008335cea623395bc090c59162db634440a5619dcf25395bc0a230838cdb634440c3ed75f725395bc0158843dbd6634440a0c1a6ce23395bc0031d52b1d66344408335cea623395bc090c59162db634440
  bbox:
  - -108.8929423
  - 40.7799894
  - -108.892801
  - 40.7801376
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 75000525 — Old Ladore School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Single-story horizontal-planking school medium gable shingle roof, hipped cupola bell tower fore, brick chimney behind, boxed plain eaves pedimented cornice semicircular vent, flat plain doors/windows double-hung formerly shutters, entry transom double side stairs post railing, many windows. 50x30ft per history. Photo 1 viewed: dark weathered siding, front gable door+window, side four windows, louvered cupola hip cap, chimney.

## Match decision

Chosen GERS `f5a4eae2-b42a-4773-9f40-7c0fed18f3ce` v1, score 57.8, dist 2.2 m,
area 178 m², sources OpenStreetMap. score57.8 name-sim0.80 Lodore School dist2.2m sole; footprint 15.9x11.1m vs text 15.2x9.1m close.
Anchor = footprint ring vertex-mean (-108.89287165, 40.7800635), never the NRHP point
(-108.89296471699998, 40.78004132900003).

## Model / stages / palette / heights

1 gable school block ridge along u; 2 front door/window, side windows; 3 cupola+hip cap, chimney, steps/rail, semicircular vent disc. Palette dark weathered wood.

Heights eave 3.4 m / total 6.0 m: Eave 3.4/total 6.0m, cupola to 8.4m photo proportion.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 75000525 Old Ladore School (moffat, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 4/3/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Side window count is three rather than four in photo and chimney is not legible, but gable massing, cupola with hip cap, front door/window, vent disc and steps match.
footprintProblem: none

Footprint named, 15.9x11.1 vs text 15.2x9.1m close. Dark weathered wood palette correct. Passes bar.
