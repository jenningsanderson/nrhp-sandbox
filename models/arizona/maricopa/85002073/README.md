---
nrhp_ref: '85002073'
name: Shell Oil Co.
state: arizona
county: maricopa
city: Phoenix
address: 425 S. 16th Ave.
gers_id: d0da396a-53bd-4b8c-b231-65c94dec1eaf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.09314175
lat: 33.44292765
eave_height_m: 4.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002073
sculpt: sculpt.py
anchor:
  lon: -112.09314175
  lat: 33.44292765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f17edc7ef9055cc0bedd921cb0b84040fbb5508df2055cc0b201c754b0b840403ca5deaef2055cc05d250e8fb3b840403f4a3668f9055cc033784e69b3b84040f17edc7ef9055cc0bedd921cb0b84040
  bbox:
  - -112.093353
  - 33.4428745
  - -112.0929292
  - 33.4429797
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002073 — Shell Oil Co.

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

1-story Period Revival/Spanish Mission glazed buff-brick office/warehouse 120x30ft, gable red mission-tile roof, 1/1 wood double-hung, eave extended into awning entry. Text+Photos read/viewed; photo long gable range, chimney at gable (fireplace evidence not in form - chimney modelled from photo only, flagged). Mapillary not used.

## Match decision

Chosen GERS `d0da396a-53bd-4b8c-b231-65c94dec1eaf` v2, score 16.6, dist 23.4 m,
area 426.6 m², height 3.3025615215301514, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
REASSIGNMENT: rejected nearest 56m2 6x9.5m station fragment 7.7m; chose 426m2 39.4x11.6m at 23.4m converging documented 36.6x9.1m; identity_held reassignment. Anchor = footprint ring vertex-mean (-112.09314175, 33.44292765),
never the NRHP point (-112.09268249599995, 33.44295209400008).

## Model / stages / palette / heights

1. Massing: explicit rects [(-19.5, 19.5, -4.2, 5.4, 4.6, 7.2, 'gable_u')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): Evidenced 1/1 double-hung rhythm (0.9m) S with entry gap, sparser N/ends, one N loading opening; eave-awning entry with posts/brackets, mission-tile ridge cap + eave trim, photo chimney retained flagged; storefront panel removed.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.8, 0.68, 0.5, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.8, 0.68, 0.5, 1] roof [0.62, 0.3, 0.2, 1] accent dark glass only, texture brick.
Heights eave 4.6 m / total 8.0 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002073 (Arizona az8-8, Maricopa)

Scores: 3.5/2.5/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Generic openings and reassigned footprint; 1/1 double-hung rhythm and eave-awning entry are only approximated
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
Long 1-story buff-brick gable mission-tile range with photo chimney at gable is a good silhouette match; entry awning present. Reassignment identity-held caps footprint.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Reassignment identity-held caps footprint; chimney is photo-only flagged
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: Long buff-brick gable mission-tile range, 1/1 double-hung S rhythm with entry gap, sparse N/ends, eave-awning entry/posts, ridge/eave trim and photo chimney read well. Windows X-triangulated. Regression: storefront panel removed, rhythm regular.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Reassignment identity-held caps footprint; chimney is photo-only flagged
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Buff-brick wall + red mission-tile roof now render; long gable range reads, chimney photo-only. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
