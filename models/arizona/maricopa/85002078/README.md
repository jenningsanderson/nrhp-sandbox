---
nrhp_ref: '85002078'
name: Western Wholesale Drug Co. Warehouse
state: arizona
county: maricopa
city: Phoenix
address: 101 E. Jackson
gers_id: 547f4f4f-44de-4b53-a932-dc173797c6e3
overture_version: 2
status: held
held_reason: 'identity_held: reassigned from merged point-in candidate by documented
  dimensions'
lon: -112.0719369
lat: 33.44477598
eave_height_m: 7.4
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002078
sculpt: sculpt.py
anchor:
  lon: -112.0719369
  lat: 33.44477598
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000002e8782be99045cc0ddb01298f3b84040f7393e5a9c045cc060330a93f3b8404021b9eb5b9c045cc096157948e7b840403aa869bc99045cc00156a247e7b840408ea6c4bf99045cc0d462f030edb840402e8782be99045cc0ddb01298f3b84040
  bbox:
  - -112.0720434
  - 33.4445581
  - -112.0718833
  - 33.4449339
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
  held_reason: 'identity_held: reassigned from merged point-in candidate by documented
    dimensions'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002078 — Western Wholesale Drug Co. Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence

1925 1-story+basement warehouse 50x140ft, reinforced concrete with brick infill, double-pitched truss roof, stepped parapet, wood double-hung 3-part openings, offset/central entry with toplights, no porch/storefront. Inventory form in Photos PDF read; photo thumbnail viewed.

## Match decision

Chosen GERS `547f4f4f-44de-4b53-a932-dc173797c6e3` v2, score 35.3, dist 4.7 m,
area 614.4 m², Overture height 8.9, name None.
REJECTED point-in Home2 Suites merged footprint; chosen 14.9x41.5m candidate = documented 50x140ft exactly, 4.7m from point. Anchor = footprint ring vertex-mean (-112.0719369, 33.44477598),
never the NRHP point [-112.07183371499997, 33.44475754300004].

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

Heights eave 7.4 m / total 8.9 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.52, 0.3, 0.24, 1] ROOF [0.7, 0.66, 0.6, 1] TEXTURE brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): stepped parapet on all faces (3-step N/S centres, side steps) and concrete frame strengthened (wide projecting piers, top/sill beams, corner piers) around brick infill; reassigned match unchanged. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Judge reviews

# Judge — 85002078 Western Wholesale Drug Co. Warehouse (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: stepped parapet and concrete-frame/brick-infill articulation are only weakly expressed (single north centre box, thin piers)
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: Reassignment from merged point-in candidate is well supported: chosen 14.9x41.5m footprint equals documented 50x140ft. Double-pitched roof, 3-part window groups, entry with toplight present. Identity cap: reassigned match caps footprint at 3.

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
Largest discrepancy: reassigned footprint identity cap remains (footprint=3); stepped parapet still simplified
footprintProblem: none

Critique: Stepped parapet on all faces and strengthened concrete frame (projecting piers, beams, corner piers) around brick infill now read against inventory photo; double-pitched roof and 3-part openings retained. Regression/detail: window groups regular, no invented porch/storefront/chimney; frame articulation is evidenced.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.52, 0.3, 0.24, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.
