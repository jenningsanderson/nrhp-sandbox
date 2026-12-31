---
nrhp_ref: '00000775'
name: Putnam County Courthouse
state: west-virginia
county: putnam
city: Winfield
address: 3389 Winfield Rd.
gers_id: 82115da3-5971-46d7-b660-7425562aed87
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.89204151470588
lat: 38.533569402941175
eave_height_m: 8.6
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000775.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000775.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000775
anchor:
  lon: -81.89204151470588
  lat: 38.533569402941175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000023000000b4a5587f157954c05d9088844a4443406ec0e787117954c0603b18b14f444340fd1eab4a117954c0bab42b3e4f444340bd1e4c8a0f7954c0f450db86514443402cfccf50127954c0c877cebb564443406dfc2e11147954c08ddb1e7354444340ccd655dc137954c05ecd4b0f54444340598231c7177954c0fb1983f34e444340b2e19f08187954c0c0e72c584f444340f32c5272187954c096687f564f4443401d0824bc187954c031a30ee14e44434088484dbb187954c0a835cd3b4e4443402f00e88b187954c0141ad2f24d44434070a422041a7954c0f74e16084c444340e76157491a7954c0cd599f724c44434028ad09b31a7954c0a3daf1704c4443405188dbfc1a7954c03e1581fb4b444340bdc804fc1a7954c0b6a73f564b44434034cef0b01a7954c07a617ce24a444340f3823e471a7954c00f2153e34a444340db125e271a7954c086c77e164b444340717c4853187954c0cf3d35a847444340e2067c7e187954c0b89f4264474443404d47a57d187954c02f3201bf46444340faec2532187954c0f4eb3d4b46444340b8a173c8177954c01e6beb4c464443408fc6a17e177954c082305cc2464443402486787f177954c00b9e9d674744434089efc4ac177954c04cbb3dad4744434089230f44167954c07590d783494443402abfb10c167954c0bdfa1d2f49444340e973ffa2157954c052baf42f49444340f538c258157954c04b3f3ca6494443408af89859157954c03feda64a4a444340b4a5587f157954c05d9088844a444340
  bbox:
  - -81.8922722
  - 38.5333952
  - -81.8915735
  - 38.5338969
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 00000775 — Putnam County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, pending re-judge; stage 4 was the judge gate).

## Evidence

Romanesque Revival brick courthouse 1900: 2-story rectangular block, hip roof, 4 octagonal corner towers with 8-sided conical roofs (west clock tower higher), segmental-arch windows, stringcourses, flat portico 4 square brick columns, semicircular-arch entry + paired window, triangular wall gable, 1900 panel; 3 two-story NE additions 1953/63/74 matching materials doubling size. Photo: corner tower, portico, arched paired window, wall gable.

## Match decision

Name-sim 1.00 dist 1.8 m score 63.2, 1210 m2 merged original + 3 additions (flagged merged complex); original block and additions modelled as distinct volumes.
Anchor = footprint ring vertex-mean (-81.89204151470588, 38.533569402941175),
never the NRHP point [-81.89194871399997, 38.53376181400006]. Footprint 1209.9 m2,
dist 1.8 m, score 63.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Putnam County Courthouse. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 15.0 m from nomination
description + photo proportion; Overture height 7.465011119842529 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix

Stage 5 (judge fix, HELD 3.30): one segmental-arch opening per corner tower per floor (front towers fire-door + steps first floor, offset sash second), clock disc on higher west tower replacing misplaced arch, paired upper window under the semicircular arch, 1900 + commissioners panels (lettering not modelled); SW side mirrors front with paired windows, triangular wall gable and surviving chimney (mate removed per Section 7) plus rear chimney, corbelled cornice brackets, dog-tooth strips, alternating stringcourses, portico bell. `rounds/stage-5.gltf` = `candidate.gltf`, render `rounds/stage-5.png`; pending independent re-judge, status remains held.

## Judge reviews

# JUDGE — 00000775 Putnam County Courthouse

Independent judge (did not sculpt). Evidence: cache-wv4 Section 7 (Romanesque Revival brick 1900, 2-story rectangular block, hip roof, 4 octagonal corner towers with 8-sided conical roofs, west clock tower higher, segmental-arch windows, stringcourses, flat portico 4 square brick columns, semicircular-arch entry + paired window, triangular wall gable, 1900 panel; 3 two-story NE additions 1953/63/74 matching materials doubling size) and Photo (corner tower, portico, arched paired window, wall gable); candidate render (judge-rendered, no cache render) and sculpt.py inspected, geometry not edited.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | 1900 hip-roof block with 4 conical corner towers (west higher) plus 3 stepped hip-roof additions read correctly; additions dominate as a long uniform bar and tower cones are plain/short vs photo. |
| Openings/bays | 3.0 | Addition arched bays regular both floors, front entry + upper arch present; corner towers have no windows/fire-doors (documented 1 opening/floor/tower), paired upper window modelled as single arch, side elevation invented 3-bay rhythm vs documented mirror-front. |
| Features | 3.5 | Square-column flat portico, triangular wall gable, stringcourse bands, towers present; 1900/commissioners panels, clock face, corbelled/dog-tooth brickwork, chimneys and portico bell absent, clock opening is a misplaced arch. |
| Materials/color | 3.5 | Red brick, pale stone foundation/stringcourses, dark asphalt roofs match photo/text; additions indistinguishable (documented matching, acceptable), brick texture flat. |
| Footprint fit | 3.0 | Name-sim 1.00 at 1.8 m, 1209.9 m2 merged original + 3 additions (flagged merged complex); original and additions modelled as distinct volumes with converging total area, rectangular bars approximate merged trace. |

Final scores: 3.5/3.0/3.5/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: Corner towers are blank — no tower windows/fire-doors or clock — and the paired semicircular-arch front window is a single arch, losing the Romanesque front identity in the photo.

Specific fix instructions:
- Add one segmental-arch opening per tower per floor (fire-door + stairs at first floor front towers), clock face on west tower, paired window under semicircular arch, 1900 panel.
- Correct southwest side to mirror-front with paired windows/chimneys, add chimneys and corbelled stringcourse detail; keep addition bays regular.
- Regression/detail pass: addition rhythm regular, silhouette towers/cones correct, no spire/statue-type error. No prior judged round.

footprintProblem: merged

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv1/cache-wv4 nomination Section 7/photos, stage-5 render. Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (1900 hip block, 4 conical towers west higher, stepped additions); Openings/bays 3.5 (one segmental opening/tower/floor, front fire-doors+steps, paired upper window, SW mirror-front); Features 3.5 (clock disc on west tower, 1900/commissioners panels, corbel/dog-tooth/stringcourses, chimneys, portico bell; lettering not modelled); Materials/color 3.5 (red brick/pale stone/dark roofs, additions matching as documented, stripe bands heavy); Footprint fit 3.0 (name-sim 1.00 at 1.8 m, merged original+additions, distinct volumes). Regression: towers no longer blank, no misplaced arch.

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Three additions still dominate as a long uniform bar and the Romanesque front (portico, paired arch, clock) is not readable in the stage-5 render; tower openings are token pale slits.
footprintProblem: merged
