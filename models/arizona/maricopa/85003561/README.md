---
nrhp_ref: '85003561'
name: Luhrs Building
state: arizona
county: maricopa
city: Phoenix
address: 11 W. Jefferson
gers_id: f3c30160-691b-47c4-b2b9-fb502ae22dd5
overture_version: 1
status: held
held_reason: 'identity_held: NRHP point erroneous, reassigned to named footprint'
lon: -112.07414542
lat: 33.44685544
eave_height_m: 39.5
total_height_m: 41.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003561.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003561.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003561
sculpt: sculpt.py
anchor:
  lon: -112.07414542
  lat: 33.44685544
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000009e730179c0045cc0d2a8c0c936b9404009b42a78c0045cc0c60b337e2bb94040abff18dfbc045cc05bcb097f2bb94040e19faddebc045cc0795a7ee02ab940407c98bd6cbb045cc0795a7ee02ab94040a6176b6ebb045cc07ea42d5338b94040f7bb66a8c0045cc05425805138b94040f7bb66a8c0045cc072e206d737b94040f7bb66a8c0045cc0d2a8c0c936b940409e730179c0045cc0d2a8c0c936b94040
  bbox:
  - -112.0742589
  - 33.446621
  - -112.0739395
  - 33.4470314
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: NRHP point erroneous, reassigned to named footprint'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003561 — Luhrs Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence

Luhrs Building (NPS text/photos not digitized - placeholder PDFs): 1924 10-story Beaux-Arts/Second Renaissance Revival, L-shaped, brown brick, marble ornament uppermost 2 floors, heavy cornice, granite pilaster base, arched top-floor windows. Corroborated SAH Archipedia/Wikipedia search results.

## Match decision

Chosen GERS `f3c30160-691b-47c4-b2b9-fb502ae22dd5` v1, score 25.0, dist 169.0 m,
area 1259.7 m², Overture height None, name Luhrs Building.
REJECTED point-in 42x42m h8.2 candidate (NRHP point ~190m south of building); chosen named Luhrs Building footprint 29.7x45.4m at 11 W Jefferson, identity by name/address convergence. Anchor = footprint ring vertex-mean (-112.07414542, 33.44685544),
never the NRHP point [-112.07321485999995, 33.445218297000054].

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

Heights eave 39.5 m / total 41.5 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.52, 0.36, 0.29, 1] ROOF [0.72, 0.68, 0.62, 1] TEXTURE brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): NPS text/photos not digitized, secondary corroboration only, flagged; rusticated granite base piers, marble bands + arched windows on upper 2 floors, dentilled heavy cornice, arched entry with steps; reassigned match unchanged. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Judge reviews

# Judge — 85003561 Luhrs Building (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: NPS text/photos not digitized and match reassigned 169m from erroneous NRHP point to named footprint, so bay/ornament detail rests on secondary corroboration only
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: 10-storey L-shaped brown-brick tower, arched upper windows, marble-ornament bands, heavy cornice and granite base are plausible for Beaux-Arts/Second Renaissance Revival form. Identity cap: reassigned/named footprint caps footprint at 3.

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

Final scores: 3.5/3.5/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: NPS text/photos not digitized; detail rests on secondary corroboration, reassigned match caps footprint at 3
footprintProblem: none

Critique: Rusticated granite base piers, marble bands, arched upper windows, dentilled heavy cornice and arched entry/steps strengthen Beaux-Arts/Second Renaissance read of L-shaped brown-brick tower. Regression/detail: bay rhythm regular, cornice/bands evidenced by secondary sources, no invented signage.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.52, 0.36, 0.29, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.
