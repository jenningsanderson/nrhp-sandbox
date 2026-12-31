---
nrhp_ref: '86001369'
name: Steinegger Lodging House
state: arizona
county: maricopa
city: Phoenix
address: 27 East Monroe St.
gers_id: 1507b5fa-b7d9-485b-9b76-accdd78bb995
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07286171
lat: 33.4499555
eave_height_m: 8.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001369.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001369.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001369
sculpt: sculpt.py
anchor:
  lon: -112.07286171
  lat: 33.4499555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000060cac001ad045cc0434cd3b194b94040966a5501ad045cc09708afb893b94040bce24e8ea7045cc0fc43e9c193b9404004368c27a7045cc0fc43e9c193b94040f8a177cfa6045cc09103c0c293b940409f9e2dd6a6045cc0d206bbbc94b94040b1db0cdca6045cc0a7cccd37a2b9404004368c27a7045cc0bf0e9c33a2b9404066e6b809ad045cc083520f2ca2b94040364b1300ad045cc054f943d895b9404060cac001ad045cc0434cd3b194b94040
  bbox:
  - -112.0730614
  - 33.4498206
  - -112.0726813
  - 33.450263
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001369 — Steinegger Lodging House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence

1889 Steinegger Lodging House: 2-story brick 40x140ft, symmetrical 3-bay facade central entry, 1911 rear extension, c.1935 Moderne facade stucco upper, black Carrara glass entry/lobby surrounds, ceramic tile bar front, projecting brick piers, heavy cornice, 1/1 sash projecting lintels, flat roof parapets, neon sign (lettering not modelled). Text+photo viewed.

## Match decision

Chosen GERS `1507b5fa-b7d9-485b-9b76-accdd78bb995` v1, score 90.0, dist 0.0 m,
area 1704.8 m², Overture height 23.2, name None.
point-in merged 35x49m footprint incl Professional Building; shrunk to documented 12.2m-wide x42.7m range at east side toward NRHP point, identity_held merged. Anchor = footprint ring vertex-mean (-112.07286171, 33.4499555),
never the NRHP point [-112.07302934099994, 33.45011360600006].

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

Heights eave 8.0 m / total 8.8 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.76, 0.66, 0.55, 1] ROOF [0.74, 0.7, 0.64, 1] TEXTURE stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): merged footprint shrunk to documented 40x140ft range flagged; blank sign panel across upper facade removed, black Carrara glass entry surrounds with mullions, ceramic-tile bar front, Moderne band, projecting blank neon-sign blade (lettering omitted), side lower windows removed. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Judge reviews

# Judge — 86001369 Steinegger Lodging House (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: merged footprint including Professional Building, shrunk to documented 40x140ft range; Moderne stucco upper/black Carrara glass/neon sign identity is largely absent and a blank sign panel crosses the upper facade
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: 2-storey 3-bay facade, central entry, storefronts, projecting piers, heavy cornice and regular sash rhythm present. Note listing status Removed in matches. Identity cap: merged footprint.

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

Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: merged footprint including Professional Building, shrunk to documented 40x140ft range
footprintProblem: merged

Critique: Blank upper sign panel removed; black Carrara glass entry surrounds/mullions, ceramic-tile bar front, Moderne band, projecting blank neon blade and removed side lower windows restore Moderne identity. Regression/detail: 3-bay/sash rhythm regular, blade has no invented lettering, stucco-upper vs Carrara distinction present but muted.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.76, 0.66, 0.55, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.
