---
nrhp_ref: '85002169'
name: Administration/Science Building
state: arizona
county: maricopa
city: Tempe
address: ASU Campus (Bldg. 11)
gers_id: 4675d99b-c60c-49e8-8049-a20c1277bc88
overture_version: 1
status: held
held_reason: 'identity_held: reassigned by name/dimensions'
lon: -111.93358262
lat: 33.42097809
eave_height_m: 8.2
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002169.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002169.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002169
sculpt: sculpt.py
anchor:
  lon: -111.93358262
  lat: 33.42097809
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a35e4b23c1fb5bc05db34b0ae2b5404026e1421ec1fb5bc08e2feb0fdeb540406e68ca4ebffb5bc0352ca116deb540402e235058bdfb5bc0dc28571ddeb54040bddd3763bdfb5bc013510251e6b54040c826f911bffb5bc00114234be6b5404026570cb2c0fb5bc0efd64345e6b54040eb3bbf28c1fb5bc0c6579643e6b54040a35e4b23c1fb5bc05db34b0ae2b54040
  bbox:
  - -111.9336645
  - 33.4208393
  - -111.9334317
  - 33.4210912
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: reassigned by name/dimensions'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002169 — Administration/Science Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence

1909 Administration/Science (now University Club): 2-story symmetrical brick 70x92ft on granite foundation, steeply pitched hipped roof copper shingles, parapet gables east facade, main facade west to quad, segmental-arch openings, double-hung windows, panel doors with transoms, boxed dentil eaves, arcaded entry, pedimented Palladian dormer. Inventory form in Photos PDF read.

## Match decision

Chosen GERS `4675d99b-c60c-49e8-8049-a20c1277bc88` v1, score 30.5, dist 9.5 m,
area 591.9 m², Overture height 14.2, name University Club.
REJECTED Student Health candidate; chosen University Club candidate 21.6x27.8m = documented 70x92ft, name convergence. Anchor = footprint ring vertex-mean (-111.93358262, 33.42097809),
never the NRHP point [-111.93333046499998, 33.42089412000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°),
   modelled bbox within footprint; merged/oversize blocks shrunk to documented
   dimensions as noted above.
2. Openings/features: dense regular dark-glass strip-panels (sub-panels ≤1.1 m,
   trim backing) on modelled wall planes of each range only, storefronts,
   entries, porches/porticos/arcades as documented; no invented
   chimneys/dormers/signage (blank pale sign panels where documented).
3. Refinement: parapets/cornices/bands/pilasters; flat roofs pale inset behind
   parapets; accent near-black is dark glass only.

Heights eave 8.2 m / total 14.2 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.56, 0.34, 0.27, 1] ROOF [0.45, 0.52, 0.48, 1] TEXTURE brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): closed steep hip roof via roof_hip + ridge cap (pale notch removed), enlarged pedimented Palladian dormer with centre arch/sidelights, 3-arch arcaded entry with porch/columns/steps, dentils. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Judge reviews

# Judge — 85002169 Administration/Science Building (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: steep hip roof reads with a large pale notch/hole in render and the Palladian dormer/arcaded entry are barely legible
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: Reassignment to University Club footprint matches documented 70x92ft; brick block, segmental-arch double-hung rhythm, granite watertable, dentil eaves and parapet gables present. Identity cap: reassigned by name/dimensions caps footprint at 3.

Palette/wall baseColorFactor check: wall baseColorFactor ABSENT in
candidate.gltf — wall colour is carried only by the embedded wall texture
(mean colour approx. the README WALL palette); roof/trim/accent
baseColorFactors are present as raw palette values. Sculptor brief predated
the encoding mandate, so absence is noted here and reflected in the
materials score, not treated as a separate geometry failure.

Regression/detail check: stage-3 candidate compared with rounds/stage-1/2
concept (massing -> openings -> materials); no complexity-without-evidence
regression found — windows remain regular in rhythm (no irregular overlapping
openings), and silhouette details (parapets, cornices, towers/caps, dormers,
sign panels without invented lettering, no invented chimneys/statues) were
checked against nomination text/photos. Renderer painter-sort triangulation
not counted as geometry.

Ship everything with quality noted; below-bar: fix round should address the largest discrepancy, then independent re-judge.

## Re-judge (stage-5)

Independent re-judge (did not sculpt), 2026-12-31. Stage-5 `rounds/stage-5.gltf`
(= candidate.gltf, verified byte-identical) rendered from two azimuths and
compared with stage-3 render, nomination text/photos in `cache-az8-9/`, and
prior judge largest discrepancy. Category order: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3,
footprint>=3; identity caps from README held_reason retained where footprint
is partial/merged/assumptive/reassigned/complex.

Final scores: 4/3.5/4/4/3 = 3.70
Verdict: PASS
Largest discrepancy: reassigned-by-name/dimensions identity cap remains (footprint=3)
footprintProblem: none

Critique: Closed steep hip roof removes pale notch; enlarged pedimented Palladian dormer, 3-arch arcaded entry with porch/columns/steps, dentils, parapet gables and segmental-arch rhythm read well. Regression/detail: dormer is documented silhouette (not spire/statue), windows regular, no invented chimneys.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.56, 0.34, 0.27, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.
