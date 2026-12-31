---
nrhp_ref: '85002075'
name: Sun Mercantile Building
state: arizona
county: maricopa
city: Phoenix
address: 232 S. 3rd St.
gers_id: 59baa82d-2533-4af4-805b-dac9d18d8bcd
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0688615
lat: 33.43659324
eave_height_m: 6.6
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002075
sculpt: sculpt.py
anchor:
  lon: -112.0688615
  lat: 33.43659324
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000940909626a045cc0f0243328e4b74040ff4932616a045cc00b79a97ddfb7404032fa1bfe64045cc023bb7779dfb74040c6b9f2fe64045cc0f0243328e4b74040940909626a045cc0f0243328e4b74040
  bbox:
  - -112.0689931
  - 33.4365074
  - -112.0686641
  - 33.4366503
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002075 — Sun Mercantile Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence

1929 produce warehouse, 1 story+basement, 100x140ft documented (footprint is its 30.5m-wide northern portion), exposed brick, pitched-truss roof behind pedimented parapet, clerestory metal awnings, 2 loading-dock bays east and 2 south, no storefront. Photo viewed.

## Match decision

Chosen GERS `59baa82d-2533-4af4-805b-dac9d18d8bcd` v1, score 90.0, dist 0.0 m,
area 481.6 m², Overture height 7.7, name None.
point-in-footprint; documented depth extends into adjacent southern footprint, modelled portion only, identity_held partial footprint. Anchor = footprint ring vertex-mean (-112.0688615, 33.43659324),
never the NRHP point [-112.06882854299994, 33.436576030000026].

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

Heights eave 6.6 m / total 7.7 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.55, 0.36, 0.28, 1] ROOF [0.72, 0.68, 0.62, 1] TEXTURE brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): partial footprint (northern portion of 100x140ft warehouse) flagged, not extended; invented lower windows removed (blank faces), 2+2 wide dock doors, stepped pedimented parapet, clerestory awning. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Judge reviews

# Judge — 85002075 Sun Mercantile Building (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 2.5/3/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: only the northern portion of the documented 100x140ft warehouse is modelled (30x15m range), so depth/dock arrangement cannot read as the whole building
footprintProblem: too-small

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: Brick warehouse massing, pitched roof behind parapet and clerestory rhythm are present, but lower windows are invented on faces the photo shows largely blank, dock bays are narrow slits, and the pediment is a plain east box. Identity cap: partial footprint per held_reason.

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

Final scores: 3/3.5/3/4/2 = 3.10
Verdict: HELD
Largest discrepancy: only northern portion of documented 100x140ft warehouse modelled; partial footprint unfixable in geometry
footprintProblem: too-small

Critique: Stage-5 blank lower faces, 2+2 wide dock doors, stepped pedimented parapet and clerestory awning now match photo better; pediment still weakly legible. Regression/detail: invented lower windows removed, remaining clerestory rhythm regular, no invented signage/chimneys; no complexity-without-evidence vs stage-3.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.55, 0.36, 0.28, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.
