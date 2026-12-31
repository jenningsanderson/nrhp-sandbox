---
nrhp_ref: '85002894'
name: Valley Plumbing & Sheet Metal
state: arizona
county: maricopa
city: Phoenix
address: 530 W. Adams
gers_id: 5fac9d02-d79e-43e0-bf04-6b8ffce73c2e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.08065919
lat: 33.44947421
eave_height_m: 6.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002894.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002894.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002894
sculpt: sculpt.py
anchor:
  lon: -112.08065919
  lat: 33.44947421
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008dbd721827055cc06ee81cf285b940408dbd721827055cc0ebef5b6386b940408e53196b24055cc0686d646886b94040ffaf3a7224055cc0d9b5bddd92b94040ac753d2c2f055cc038bef6cc92b940403b191c252f055cc050fd834886b940407e5935632c055cc038bbb54c86b94040b4f9c9622c055cc021efb0e485b94040b4f9c9622c055cc08cd3b59b85b94040c25d071827055cc05c4f19a485b940408dbd721827055cc06ee81cf285b94040
  bbox:
  - -112.0810042
  - 33.4493899
  - -112.0803478
  - 33.4497945
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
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

# 85002894 — Valley Plumbing & Sheet Metal

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence

Valley Plumbing & Sheet Metal: 1-story 50x100ft, brick with concrete/stucco Moderne-Art Deco facade, wood-truss roof asphalt sheeting behind parapet, plate-glass aluminum storefront (boarded at survey), 2 entry bays single-light panel doors, Moderne pilaster motifs. Text+photo viewed: tall sign parapet panel, dark storefront.

## Match decision

Chosen GERS `5fac9d02-d79e-43e0-bf04-6b8ffce73c2e` v1, score 90.0, dist 0.0 m,
area 2634.9 m², Overture height 6.7, name None.
point-in merged 61x45m footprint; shrunk to documented 15.2x30.5m range offset toward NRHP point within footprint, identity_held merged. Anchor = footprint ring vertex-mean (-112.08065919, 33.44947421),
never the NRHP point [-112.08076780999994, 33.449460137000074].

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

Heights eave 6.2 m / total 7.0 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.8, 0.74, 0.66, 1] ROOF [0.74, 0.7, 0.64, 1] TEXTURE stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): merged footprint: documented 50x100ft range shrunk/offset toward NRHP point, placement within parcel unverified and flagged; stepped sign parapet, Moderne pilasters with caps, transom band, generic side windows reduced. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Judge reviews

# Judge — 85002894 Valley Plumbing & Sheet Metal (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: documented 50x100ft range is placed within a much larger merged footprint, so placement within the parcel is unverified
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: Tall sign parapet with blank panel, plate-glass storefront, two entry bays and Moderne pilasters match photo; side windows are generic. Identity cap: merged footprint.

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

Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: documented 50x100ft range within much larger merged footprint; parcel placement unverified
footprintProblem: merged

Critique: Stepped sign parapet, Moderne pilasters with caps, transom band and plate-glass storefront strengthened; generic side windows reduced. Regression/detail: storefront bays regular, blank sign panel without invented lettering, no unevidenced ornament.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.8, 0.74, 0.66, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.
