---
nrhp_ref: '85002168'
name: Industrial Arts Building
state: arizona
county: maricopa
city: Tempe
address: ASU Campus (Bldg. 4)
gers_id: 2d0a2190-db95-4f1a-bc8d-9cdba15c4d17
overture_version: 2
status: held
held_reason: 'identity_held: score<34, identity by current-name convergence'
lon: -111.93553469
lat: 33.42057718
eave_height_m: 9.8
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002168.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002168.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002168
sculpt: sculpt.py
anchor:
  lon: -111.93553469
  lat: 33.42057718
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000056d9d2fee2fb5bc029475c5bd3b540402d5a25fde2fb5bc0baf94674cfb540404ed60341dbfb5bc048b42e7fcfb5404042b51c43dbfb5bc0f9f0d187d3b54040b821c66bdefb5bc01133a083d3b54040ac00df6ddefb5bc01bcfb1cdd7b54040e9b1d249dbfb5bc06ecd0cd1d7b540401331804bdbfb5bc030478fdfdbb54040d356db03e3fb5bc0cb0b55d6dbb54040aad72d02e3fb5bc050864fdfd7b54040151bf33ae2fb5bc0e54526e0d7b54040213cda38e2fb5bc0be06335cd3b5404056d9d2fee2fb5bc029475c5bd3b54040
  bbox:
  - -111.9357309
  - 33.4203935
  - -111.9352572
  - 33.4207725
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: score<34, identity by current-name convergence'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002168 — Industrial Arts Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence

1914 Industrial Arts (now School of Human Evolution & Social Change): H-shaped 2-story reinforced concrete faced tan brick, Neo-Classical Revival, central entry recessed 55ft facing east mall, watertable, brick band courses, decorative cornice, windows single and paired (sun-screened). Text+photo viewed.

## Match decision

Chosen GERS `2d0a2190-db95-4f1a-bc8d-9cdba15c4d17` v2, score 30.4, dist 9.6 m,
area 1504.6 m², Overture height 10.921090126037598, name Sch. Human Ev. Soc. Chg.
candidate named Sch. Human Ev. Soc. Chg = this building renamed, 9.6m, H outline; score 30 assumptive by name convergence. Anchor = footprint ring vertex-mean (-111.93553469, 33.42057718),
never the NRHP point [-111.93515491699998, 33.420519601000024].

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

Heights eave 9.8 m / total 10.9 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.76, 0.64, 0.48, 1] ROOF [0.72, 0.68, 0.62, 1] TEXTURE brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): true symmetrical H plan rebuilt from footprint outline: projecting north/south wings, connector entry recessed 17.9m (~55ft) west of wing tips with 4 Doric columns + pediment, west wing full width (not sliver), paired windows on wing/court faces. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Judge reviews

# Judge — 85002168 Industrial Arts Building (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 2.5/3/2.5/3.5/3 = 2.90
Verdict: HELD
Largest discrepancy: central entry/portico is placed protruding from the east wing face instead of recessed 55ft between projecting north/south wings; west wing is a 4m sliver, breaking the symmetrical H plan
footprintProblem: complex

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: Tan brick, 2-storey paired-window rhythm, watertable/band courses/cornice present. Identity by current-name convergence (Sch. Human Ev. Soc. Chg) caps footprint at 3, but plan execution is the main defect.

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

Final scores: 4/3.5/3.5/4/3 = 3.60
Verdict: PASS
Largest discrepancy: recessed portico/pediment still weakly legible in court; identity cap footprint=3
footprintProblem: none

Critique: True symmetrical H plan rebuilt: projecting north/south wings, full-width west wing, connector entry recessed ~55ft with columns/pediment, paired windows on wing/court faces. Regression/detail: paired-window rhythm regular, no invented towers/chimneys; H-plan correction removes stage-3 sliver/protruding-entry defect.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.76, 0.64, 0.48, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.
