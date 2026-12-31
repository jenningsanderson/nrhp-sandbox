---
nrhp_ref: '85002170'
name: Grady Gammage Memorial Auditorium
state: arizona
county: maricopa
city: Tempe
address: NE Corner of Mill and Apache
gers_id: e1d615f9-9bf4-4616-a7db-81e3c5abffe2
overture_version: 1
status: finished
held_reason: null
lon: -111.93799425
lat: 33.41627796
eave_height_m: 16.8
total_height_m: 24.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002170.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002170.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002170
sculpt: sculpt.py
anchor:
  lon: -111.93799425
  lat: 33.41627796
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000028000000f911bf620dfc5bc007f64ebb4eb54040ab5ad2510efc5bc061ffd0274db5404016af68290ffc5bc080666bd84ab540404b0746b90ffc5bc0999a046f48b540409f33b3e00ffc5bc0dc95027745b540408db1b8a40ffc5bc0a227655243b540408d2782380ffc5bc04ace2e8441b5404058cfa4a80efc5bc0aa38c42e40b54040c9456bfb0dfc5bc0bca9edcb3eb54040467e58ca0dfc5bc0f8db43673eb54040b825cd7a0cfc5bc04ce0d6dd3cb54040b97020240bfc5bc0cf4e61003cb54040ef2df6a809fc5bc064b213b93bb54040f6381d1208fc5bc0355c89e53bb5404061ef0fa507fc5bc0f3f631303cb5404092d5085806fc5bc0ed05b0123db540409e584c1105fc5bc033c6e2923eb540403ff78a1304fc5bc068d36c7940b54040ab96749403fc5bc008c5fb1642b540402285573703fc5bc07832eebc43b54040877b760a03fc5bc01e85909845b540409fa63bf402fc5bc0f98ed08547b540400b77d3d201fc5bc0b723415d49b5404053ca106c01fc5bc0987a27b04ab540404d80064001fc5bc0d3026a204cb5404005a3923a01fc5bc0ccf742b74db5404059cfff6101fc5bc03d0911154fb54040cfa33db901fc5bc0c55cad6e50b54040f3be3b4302fc5bc04db049c851b54040bd0402f802fc5bc023a12de752b54040750de9a603fc5bc0a00491a053b54040216816b204fc5bc0f38c221054b540405c7d2bc805fc5bc0db4a541454b54040918d51e806fc5bc02387889b53b54040739f1c0508fc5bc00bd5287f52b54040ba62ebbe08fc5bc02a50300851b54040d15966110afc5bc0d14ce60e51b54040c5a810340bfc5bc06c87759950b540404196aa590cfc5bc00766e0db4fb54040f911bf620dfc5bc007f64ebb4eb54040
  bbox:
  - -111.9384691
  - 33.4158851
  - -111.937575
  - 33.4166284
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002170 — Grady Gammage Memorial Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence

Grady Gammage Memorial Auditorium (Frank Lloyd Wright): circular plan, 50 concrete columns each 55ft supporting outer roof, brick and marblecrete desert-rose walls, grand tier on 145ft steel beam, seats 3000. Text+photo viewed; footprint 83x82m named candidate.

## Match decision

Chosen GERS `e1d615f9-9bf4-4616-a7db-81e3c5abffe2` v1, score 145.0, dist 0.0 m,
area 4911.9 m², Overture height 24.8, name Grady Gammage Memorial Auditorium.
named candidate score 145 point-in-footprint. Anchor = footprint ring vertex-mean (-111.93799425, 33.41627796),
never the NRHP point [-111.93785350541891, 33.41635042478015].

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

Heights eave 16.8 m / total 24.8 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.72, 0.58, 0.48, 1] ROOF [0.78, 0.7, 0.62, 1] TEXTURE brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): documented 50 columns (55ft) as stout ring, wide arched openings between, single true cone roof (triple-disc steps removed), grand-tier entrance bay west with canopy/doors, exit-ramp slabs. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Judge reviews

# Judge — 85002170 Grady Gammage Memorial Auditorium (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3/3/3/3.5/4.5 = 3.40
Verdict: HELD
Largest discrepancy: 36 thin columns and narrow slit arches under a flat disc-like triple cone do not capture the documented 50 columns (55ft) supporting the outer roof or the grand-tier entrance
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: Circular plan on named footprint is correct in outline and desert-rose palette is apt, but colonnade count/spacing, opening width and roof profile are substantially simplified.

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

Final scores: 3.5/4/4/4/4.5 = 4.00
Verdict: PASS
Largest discrepancy: single cone still reads shallow/disc-like vs tiered roof profile in photo
footprintProblem: none

Critique: Documented 50 stout 55ft columns, wide arched openings between, grand-tier entrance bay/canopy and exit ramps now present; circular named footprint correct. Regression/detail: column ring regular and evidenced, triple-disc steps removed, no invented signage; cone simplification is remaining massing limit.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.72, 0.58, 0.48, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.
