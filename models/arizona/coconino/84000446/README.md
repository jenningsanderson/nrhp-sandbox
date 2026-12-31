---
nrhp_ref: '84000446'
name: Clark, J. M., House
state: arizona
county: coconino
city: Flagstaff
address: 503 N. Humphreys St.
gers_id: a4c85ba8-c06d-43fb-999f-1aa861ac9b58
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.64934146
lat: 35.203128400000004
eave_height_m: 4.6
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000446.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000446.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000446
sculpt: sculpt.py
anchor:
  lon: -111.64934146
  lat: 35.203128400000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f3f22a218ee95bc06da8bd2dfd994140ff16ae588de95bc0dc3d8a84009a4140fffc080d8ee95bc05945c9f5009a41401dd198a48de95bc010a738b3029a414022437d818fe95bc05d1036e1039a4140578451ff8fe95bc02fda88cc019a414045eb4db18fe95bc07672e19b019a41406962708390e95bc0cbf27519fe994140abcdffab8ee95bc0d287d3eefc994140bddccc8d8ee95bc05bc70270fd994140f3f22a218ee95bc06da8bd2dfd994140
  bbox:
  - -111.6494454
  - 35.2030314
  - -111.6492521
  - 35.2032434
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000446 — Clark, J. M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `rounds/stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent re-judge after stage-5 fix; stage-3 judge mean 3.20 (see JUDGE.md).

## Evidence

Section 7 + Photos viewed: 1911 1.5-story Craftsman Bungalow, ca.50x60 ft, malpais rock first floor, stucco half-timbered gable ends, cross-gabled asphalt roof (main N-S gable intersected by broad east porch gable; NOT collapsed to single gable), low pitch, overhanging eaves/exposed rafters/knee braces, central three-bay east porch on four battered malpais columns, large round-arched multi-light transom in east gable, massive battered malpais chimney on south elevation, rear gabled dormer with triple 9/1 window and small stone chimney, diamond-transom complex window units flanking entry.

## Match decision

Chosen GERS `a4c85ba8-c06d-43fb-999f-1aa861ac9b58` v2, score 29.0, dist 11.0 m,
area 254.9 m², margin 2.0 over next candidate, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.64934146, 35.203128400000004), never the NRHP point (-111.64951364099994, 35.202984669000045).
Identity/held flags: awaiting independent judge; identity_held: nearest candidate 11.0m vs 13.0m rival, chosen as corner-lot house north of Elm/east-facing Humphreys with 255m2 vs documented ca.279m2; garage/utility additions simplified

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.0×14.5 m modelled block centred
   (OU,OV)=(2.0,0.0) in footprint frame, front (+v) azimuth 105°,
   roof form per evidence (cross-gable kept legible where documented).
2. Openings/features: bay rhythm, doors/windows on modelled walls only
   (never bbox), porches attached to modelled front wall.
3. Refinement: documented bands/brackets/chimneys/dormers/signage only;
   no unevidenced chimneys/dormers; lettering not modelled.

5. Fix round (az6-1, stage-5 = candidate): low-pitch Craftsman roof: total 8.2->6.9m, porch cross-gable 7.6->6.3m with round-arch transom resized, dormer/chimneys lowered to suit; stucco half-timbered gables differentiated (light stucco gable triangles, dark half-timber beams) from malpais stone walls; diamond-transom lights added flanking entry. Dark-glass accent, regular panes, panelized walls/gable roofs vs painter shards, attached porches, no detached/black bands or unevidenced chimneys/dormers/signage. Regression vs stage-3: opening regularity/bay rhythm retained or regularised, silhouette features checked against evidence; render-checked stage-3 vs stage-5. Awaiting independent re-judge.

Heights eave 4.6 m / total 8.2 m from documented stories/form
and photo proportion. Wall/roof/accent palette and stone texture from
evidence materials (not generic tan). Gaps/inference flagged in held_reason;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 84000446 (az6-1, separate critical judge, never sculptor)

Scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: roof is far too steep/tall (eave 4.6 m to total 8.2 m) for the documented low-pitch Craftsman bungalow, and identity is held (score 29.0, 11.0 m vs 13.0 m rival, margin 2.0) so footprint fit is capped
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py. Renderer is tan/texture-blind; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Cross-gable east porch gable with round-arched transom, four battered porch columns, massive south chimney, rear dormer, brackets and half-timber beams are all attempted — features are the strength. But malpais stone texture covers all walls (stucco half-timbered gables not differentiated in palette) and the intersecting porch roof overwhelms the low bungalow massing in render.

Regression/detail check: Openings regular; diamond-transom units simplified to plain rects (detail loss, not regression). Silhouette: chimney/dormer correct in kind, no invented dormers/signage.

## Re-judge after stage-5 fix (az6-1, separate critical judge, never sculptor/fixer)

Final scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: identity remains held (score 29.0, 11.0 m vs 13.0 m rival, margin 2.0) and the lowered cross-gable roof planes still intersect messily with gaps in render, overwhelming the low Craftsman massing
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf and rounds/stage-3.gltf renders via pipeline/render_gltf_png.py. Renderer is texture-blind/painter-sharded; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Roof lowered total 8.2->6.9 m and porch gable 7.6->6.3 m, stucco half-timbered gables differentiated from malpais stone walls, diamond-transom lights added; four battered porch columns, round-arch transom, massive south chimney, rear dormer retained. Features/materials improved, massing legibility and identity cap hold it below bar.

Regression/detail check: No opening-regularity regression vs stage-3; diamond lights are documented detail, not complexity for its own sake. Silhouette dormer/chimneys correct in kind, no invented signage; roof-plane intersections are the detail defect.
