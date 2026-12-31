---
nrhp_ref: '85002079'
name: Whitney, J. T., Funeral Home
state: arizona
county: maricopa
city: Phoenix
address: 330 N. 2nd Ave.
gers_id: 8eb71ede-68eb-4ee5-b2f3-37562eb14386
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07682462
lat: 33.45233737
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002079
sculpt: sculpt.py
anchor:
  lon: -112.07682462
  lat: 33.45233737
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000cf7ddef9ea045cc0269419cae4b94040db9ec5f7ea045cc09044d4e9e5b94040fa7b293ce8045cc0ae8b91dbe5b940407db90501e8045cc019ccbadae5b94040b94780e4e7045cc0840ce4d9e5b94040c56867e2e7045cc0c53df1f7e6b94040f4a44c6ae8045cc0847c75fae6b94040ee885462e8045cc03abe07f9eab9404010392284ec045cc05833d70eebb9404063c1b3f3ec045cc0d5ca845feab94040da22c4f0ec045cc03da29d2ee6b940406f6f6d97ec045cc06d40df71e5b9404099ee1a99ec045cc0856e4095e4b94040f80d5d9aec045cc0f1c80ee0e3b94040c26dc89aec045cc08055e4c6e3b94040f9fc8bfbea045cc0afd980bee3b940409add49faea045cc09d82fc6ce4b94040cf7ddef9ea045cc0269419cae4b94040
  bbox:
  - -112.0769624
  - 33.4522627
  - -112.0766531
  - 33.4524859
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002079 — Whitney, J. T., Funeral Home

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence

1926 Pueblo Revival funeral home, 1-2 stories+basement, 60ft wide (rear 100ft) x125ft, brick/stucco, flat rolled roof, scalloped parapet, multi-light casements, glass-block rear, tile-floor veranda with vines, central round-arch entrance, 5 concrete steps, rear auto-garage extension. Inventory form read.

## Match decision

Chosen GERS `8eb71ede-68eb-4ee5-b2f3-37562eb14386` v1, score 31.1, dist 8.9 m,
area 520.8 m², Overture height 8.6, name None.
nearest defensible footprint (521m2, 8.9m); sliver candidate rejected; score 31 assumptive, identity_held. Anchor = footprint ring vertex-mean (-112.07682462, 33.45233737),
never the NRHP point [-112.07666392799996, 33.45256236200004].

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

Heights eave 6.4 m / total 8.6 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.84, 0.76, 0.64, 1] ROOF [0.72, 0.66, 0.58, 1] TEXTURE stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): assumptive score-31.1/too-small footprint flagged, not extended; rear garage with wide door and glass-block rear panel/grid made legible, scalloped parapet arcs, 5 entry steps, stouter veranda columns. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Judge reviews

# Judge — 85002079 Whitney, J. T., Funeral Home (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3/3/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: assumptive score-31.1 footprint is smaller than the documented 60-100x125ft complex and the rear garage/glass-block arrangement is not legible
footprintProblem: too-small

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: Pueblo Revival stucco, scalloped parapet steps, round-arch entry, veranda colonnade/steps and casement rhythm are good identity cues, but massing is a generic front range plus set-back block. Identity cap: score<34 assumptive match.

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

Final scores: 3.5/3.5/4/4/2.5 = 3.50
Verdict: HELD
Largest discrepancy: assumptive score-31.1 footprint smaller than documented 60-100x125ft complex
footprintProblem: too-small

Critique: Rear garage with wide door, glass-block rear panel/grid, scalloped parapet arcs, 5 entry steps and stouter veranda columns are now legible; Pueblo stucco/round-arch identity good. Regression/detail: casement rhythm regular, scallops are documented silhouette, no invented signage; footprint cap unfixable.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.84, 0.76, 0.64, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.
