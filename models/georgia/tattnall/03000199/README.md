---
nrhp_ref: 03000199
name: Glennwanis Hotel
state: georgia
county: tattnall
city: Glennville
address: 209-215 E. Barnard St.
gers_id: 340e942b-fe16-4eb8-a9fe-7454eaf47a90
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.92598085
lat: 31.93533824
eave_height_m: 6.9
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000199.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000199.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000199
sculpt: sculpt.py
anchor:
  lon: -81.92598085
  lat: 31.93533824
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000fcff3861427b54c024fe17be74ef3f40ae765e74437b54c0d5c7e8256bef3f402682829c417b54c0be77e5c468ef3f4027439fd93f7b54c03f1fc07d78ef3f40a1c50897447b54c01e92109b7eef3f406b4d4e48467b54c0979d8f7c6fef3f402431f77f447b54c07543ae2f6def3f40a8716f7e437b54c0f345312f76ef3f40fcff3861427b54c024fe17be74ef3f40
  bbox:
  - -81.9261647
  - 31.9351924
  - -81.9257721
  - 31.9355256
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 849eb630-3028-4036-9f0e-87c7120f58c4
  judge_agent: 8e7fc25d-0fe5-4061-ab78-e54f798aa0f0
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000199 — Glennwanis Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1926 two-story brick U-shaped hotel, front facade bottom of U, gable-on-hip roof wide eaves, running-bond brick, stringcourse between floors, two interior chimneys, single+paired double-hung windows, symmetrical nine-bay front, three-part arched loggia (arched open window either side of open entry; center three bays enclosed arched multi-light flanking recessed entrance), rear courtyard inside U. Photo 1 viewed (9 arches).

## Match decision

Chosen GERS `340e942b-fe16-4eb8-a9fe-7454eaf47a90` v4, score 90.0, dist 0.0 m,
area 698.4 m², margin 68.0 over next candidate, evidence ['point-in-footprint', 'dist 0.0m'],
candidate name None. Anchor = footprint ring vertex-mean (-81.92598085, 31.93533824),
never the NRHP point [-81.92598892199999, 31.935231207000072].

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.8×26.1 m frame (u at -20.9°, front +v, scaled to footprint area), blocks/roof per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos as in sculpt.py.
3. Refinement: bands/porch/tower/chimneys/brackets as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): U blocks scaled to outline extents (deeper front block, wider wings, narrower courtyard, ~650 m2 vs 698 m2 footprint), centre three loggia bays enclosed vs open side loggias, paired upper windows alternating with single, entry awning added; nine-arch rhythm retained. Regression-checked vs stage-3; no added complexity without evidence.

Heights eave 6.9 m / total 9.4 m. Gaps/inference: U courtyard open at rear as documented; loggia arches modelled as arched openings on front plane.
Mapillary not used — NPS text/photos (or text-only where noted) were the evidence.

## Judge reviews

# Judge review - 03000199 Glennwanis Hotel (tattnall County, Georgia)

Separate independent judge (j-ga6), not the sculptor. Local only; sculpt.py not edited.
Evidence: Section 7 + Photo 1 viewed; render viewed (rear/courtyard side).
Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: U-shaped blocks underfill the 698 m2 U footprint by roughly a quarter because the frame was scaled to footprint area, not outline extents.
footprintProblem: too-small

## Critique

Massing/roof: two-story U with front facade at the bottom of the U and rear courtyard is the right plan; gable-on-hip roof with wide eaves is approximated by three hip roofs. Openings/bays: nine-bay front with nine arches matches Photo 1 rhythm, but the center three bays should be enclosed arched multi-light windows flanking a recessed entrance (model overlays a door on the center arch, all arches identical), the open loggia sections have no depth, and upper windows are single where the photo shows single/paired mix. Features: stringcourse, eave band, two chimneys and steps present; loggia arches are flat applique, entry awning in Photo 1 missing. Materials/color: brick palette and dark roof correct; running bond not differentiated. Footprint fit: point-in, 8-vertex U outline, but modelled block area (~520 m2) is well under the 698 m2 footprint - too small in plan.

## Regression / detail check

Regression/detail: stages present, candidate = stage-3. Arch/window regularity is a strength and matches the photo; do not complicate it. Fix first: scale U blocks to outline extents, differentiate enclosed center loggia from open side loggias, pair upper windows as photographed.

## Re-judge (rj-ga6, independent, stage-5)

Separate re-judge agent, not sculptor/fixer. Evidence: nomination Section 7 text + photos from cache-ga6 (text-only where Photos not digitized); candidate.gltf rendered via pipeline/render_gltf_png.py and verified identical to rounds/stage-5.gltf (md5), compared vs stage-3 render. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Loggia arches are flat applique on the front plane with the entry door overlaid on the centre arch; gable-on-hip roof approximated by three hips.
footprintProblem: none

Critique: U blocks now scaled to outline extents (~650 m2 vs 698 m2 footprint, narrower courtyard), centre three loggia bays enclosed vs open side loggias, paired upper windows alternating with single, entry awning, stringcourse and two chimneys present. Nine-arch front rhythm matches Photo 1; brick palette correct, running bond not differentiated, side/rear openings sparse.

Regression/detail check: Regression vs stage-3: underfilled U and identical arches fixed, no unsupported complexity; awning/paired windows are photo-documented. Window regularity good on front; roof valleys between hips are a simplification of gable-on-hip.
