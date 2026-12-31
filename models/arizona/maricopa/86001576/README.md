---
nrhp_ref: '86001576'
name: Cactus Inn
state: arizona
county: maricopa
city: Wickenburg
address: 158 Yavapai
gers_id: def9ad95-de52-44fa-b845-0894f42bac0d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.73448299
lat: 33.96837577
eave_height_m: 3.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001576.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001576.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001576
sculpt: sculpt.py
anchor:
  lon: -112.73448299
  lat: 33.96837577
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000294b636a012f5cc08f41ddf6f3fb40404162bb7b002f5cc0946ea69df5fb4040883c9347012f5cc05850bddaf6fb4040e79ab80b032f5cc01ea0a0b9f3fb4040c368b16f022f5cc0ad1809c8f2fb4040280010c1022f5cc0ae60c037f2fb4040f390291f022f5cc0d89dee3cf1fb4040e2e3b8f8002f5cc0e359dd45f3fb4040294b636a012f5cc08f41ddf6f3fb4040
  bbox:
  - -112.7345609
  - 33.9682995
  - -112.7344045
  - 33.9684709
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001576 — Cactus Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence

c.1924 Cactus Inn (2 buildings): Bungalow style frame, clapboard/wood shingles, v-crimp metal gable roof, exposed rafters knee braces, enclosed porches, multiple entries, 4/1 and 1/1 wood double-hung windows, additions south side of south building. Form read; matched building modelled, second building not in footprint.

## Match decision

Chosen GERS `def9ad95-de52-44fa-b845-0894f42bac0d` v2, score 39.8, dist 0.2 m,
area 125.0 m², Overture height 4.208089828491211, name None.
score 39.8, 0.2m, main building footprint; second contributing building separate footprint not modelled. Anchor = footprint ring vertex-mean (-112.73448299, 33.96837577),
never the NRHP point [-112.73447907999997, 33.96831980400003].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 47°),
   modelled bbox within footprint; merged/oversize blocks shrunk to documented
   dimensions as noted above.
2. Openings/features: dense regular dark-glass strip-panels (sub-panels ≤1.1 m,
   trim backing) on modelled wall planes of each range only, storefronts,
   entries, porches/porticos/arcades as documented; no invented
   chimneys/dormers/signage (blank pale sign panels where documented).
3. Refinement: parapets/cornices/bands/pilasters; flat roofs pale inset behind
   parapets; accent near-black is dark glass only.

Heights eave 3.4 m / total 5.2 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.78, 0.72, 0.62, 1] ROOF [0.55, 0.52, 0.5, 1] TEXTURE clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): only matched building modelled, second contributing building separate footprint flagged; enclosed porch posts/screens, exposed rafter tails, stepped knee braces, clapboard shadow courses vs shingle gable courses. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Judge reviews

# Judge — 86001576 Cactus Inn (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: only one of the two contributing buildings is modelled; enclosed porches, exposed rafters/knee braces and clapboard/shingle distinction are weakly expressed
footprintProblem: complex

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: Frame bungalow gable roof, porch range with shed roof, double-hung rhythm and multiple entries are present for the matched building. Identity cap: 2-building property, matched building only.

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

Final scores: 3/3.5/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: only one of two contributing buildings modelled; second building on separate footprint
footprintProblem: complex

Critique: Enclosed porch posts/screens, exposed rafter tails, stepped knee braces and clapboard-vs-shingle courses added, though porch/courses weakly legible at render scale. Regression/detail: double-hung rhythm regular, rafters/braces are documented silhouette detail, no invented chimney/statue.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.78, 0.72, 0.62, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.
