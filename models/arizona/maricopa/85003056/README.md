---
nrhp_ref: '85003056'
name: Union Station
state: arizona
county: maricopa
city: Phoenix
address: Fourth Ave. and Southern Pacific RR tracks
gers_id: af9aa6de-8009-47b8-b7b8-7129d97d1c91
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07911839
lat: 33.44424456
eave_height_m: 8.2
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003056.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003056.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003056
sculpt: sculpt.py
anchor:
  lon: -112.07911839
  lat: 33.44424456
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000027000000bc1ef1d01c055cc0f4e0eeacddb840403fa1e8cb1c055cc02d9cffb2d6b840404c7d0f4d0f055cc033cf00cdd6b840404c7d0f4d0f055cc00fcb0b55d6b84040e7a6cd380d055cc0f8883d59d6b84040714e91e80a055cc07506465ed6b840403caefce80a055cc02d9cffb2d6b84040ed9fa70103055cc039d4efc2d6b84040763e970403055cc060b7befedab8404031f20de008055cc03d3d00f3dab8404025d126e208055cc04d405deeddb84040a7f1c1210a055cc08e01d9ebddb840403cb198220a055cc0762f9c10dfb8404071d8c7540b055cc0b8f0170edfb840403c3833550b055cc0408c6bd7dfb84040c5a810340b055cc0d54b42d8dfb840408f087c340b055cc0bdefce90e0b840407661b5430d055cc0d5319d8ce0b84040b74a0bf20e055cc081334289e0b84040228b34f10e055cc0d54b42d8dfb8404099d53bdc0e055cc0d54b42d8dfb84040cf75d0db0e055cc0cf32e609dfb840407555455d10055cc07c348b06dfb840407555455d10055cc076d377c8deb8404021e120c610055cc0e113a1c7deb840405781b5c510055cc05fd9603cdeb84040c7951f5d11055cc0355ab33adeb84040c7951f5d11055cc03be9d89cdeb840404fcc7a3114055cc029acf996deb84040856c0f3114055cc04d9c8136deb84040dd83c60215055cc0231dd434deb84040dd83c60215055cc0be8575e3ddb84040e917db5a15055cc0be8575e3ddb840401fb86f5a15055cc03b4b3558ddb84040180c097316055cc07d0cb155ddb84040713d659016055cc07d0cb155ddb840403c9dd09016055cc0175badb8ddb84040b1a71dfe1a055cc047df49b0ddb84040bc1ef1d01c055cc0f4e0eeacddb84040
  bbox:
  - -112.0798838
  - 33.4440409
  - -112.0783085
  - 33.4443532
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003056 — Union Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence

Union Station depot: 2-story Mission Revival, 350x100ft, stucco, gable roof Spanish tile, parapet gables/fire walls, arcades with herringbone glazed brick, wood/glass arched windows, central entry with portico, decorative rafter tails. Text+photo viewed: long arcade front, raised central parapet gable.

## Match decision

Chosen GERS `af9aa6de-8009-47b8-b7b8-7129d97d1c91` v3, score 115.0, dist 0.0 m,
area 3493.1 m², Overture height 8.52575397491455, name Union Station.
named candidate score 115; footprint 146m long merged with platforms/wings, modelled documented 107m central range within footprint, identity_held merged-long. Anchor = footprint ring vertex-mean (-112.07911839, 33.44424456),
never the NRHP point [-112.07892684599994, 33.444154866000076].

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

Heights eave 8.2 m / total 11.5 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.84, 0.78, 0.68, 1] ROOF [0.62, 0.36, 0.28, 1] TEXTURE stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): merged 146m footprint flagged, documented 107m range within it; north arcade rebuilt open (recessed back wall, piers, arched spandrel beam, herringbone band) instead of arches on wall plane, rafter tails. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Judge reviews

# Judge — 85003056 Union Station (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: 146m merged footprint (platforms/wings) modelled as 107m documented range; arcade is arched windows on a wall plane rather than an open arcade
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: Long Mission Revival depot, Spanish-tile gable, raised central parapet gable, arched openings, portico colonnade and stucco palette read well. Identity cap: merged-long footprint.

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

Final scores: 3.5/4/4/4/2.5 = 3.60
Verdict: HELD
Largest discrepancy: 146m merged footprint (platforms/wings) with documented 107m range modelled within it
footprintProblem: merged

Critique: North arcade rebuilt open (recessed back wall, piers, arched spandrel beam, herringbone band) instead of arches on wall plane; Spanish-tile gable, central parapet gable, portico and rafter tails read. Regression/detail: arcade bay rhythm regular, rafter tails documented, no invented signage/statues.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.84, 0.78, 0.68, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.
