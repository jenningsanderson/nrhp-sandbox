---
nrhp_ref: '85002891'
name: Durand Grocery
state: arizona
county: maricopa
city: Phoenix
address: 901 Grand Ave.
gers_id: b9ea4b48-7411-45f1-a5c5-3b84f6ae592b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.08541691
lat: 33.45353073
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002891.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002891.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002891
sculpt: sculpt.py
anchor:
  lon: -112.08541691
  lat: 33.45353073
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000005ae861f77055cc0cb23c9bd0aba40400586ac6e75055cc0c3b645990dba40406914371378055cc0030af5f411ba404063adeb6179055cc0bc6367c00fba404052ec0d6377055cc0060830760cba404022db9ec577055cc0e8da17d00bba404005ae861f77055cc0cb23c9bd0aba4040
  bbox:
  - -112.0855336
  - 33.4534528
  - -112.0852925
  - 33.453673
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

# 85002891 — Durand Grocery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence

c.1915 Durand Grocery: 1-story brick (painted) 20x60ft, Mission Revival influence, flat roof parapet, curved parapets, segmental arch with bond cornice, sign recesses, corner entry late wood doors, remodeled wood display storefront, 2/2 double-hung windows. Inventory form read.

## Match decision

Chosen GERS `b9ea4b48-7411-45f1-a5c5-3b84f6ae592b` v2, score 90.0, dist 0.0 m,
area 236.4 m², Overture height 3.6848530769348145, name None.
point-in merged diagonal footprint 236m2 vs documented 111m2; shrunk to 6.2x18.1m eastern range within footprint, identity_held merged. Anchor = footprint ring vertex-mean (-112.08541691, 33.45353073),
never the NRHP point [-112.08539048599994, 33.45347836900004].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 44°),
   modelled bbox within footprint; merged/oversize blocks shrunk to documented
   dimensions as noted above.
2. Openings/features: dense regular dark-glass strip-panels (sub-panels ≤1.1 m,
   trim backing) on modelled wall planes of each range only, storefronts,
   entries, porches/porticos/arcades as documented; no invented
   chimneys/dormers/signage (blank pale sign panels where documented).
3. Refinement: parapets/cornices/bands/pilasters; flat roofs pale inset behind
   parapets; accent near-black is dark glass only.

Heights eave 4.6 m / total 5.4 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.72, 0.58, 0.46, 1] ROOF [0.74, 0.7, 0.64, 1] TEXTURE brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): merged footprint shrunk to documented 20x60ft range flagged; six invented side windows per side removed (2 small rear only), curved parapet as stepped arc, segmental-arch storefront. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Judge reviews

# Judge — 85002891 Durand Grocery (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: merged diagonal footprint shrunk to documented range, with six invented side windows each side and curved parapet reduced to stepped boxes
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: Narrow 20x60ft grocery, corner entry, display storefront, blank sign recess and bond cornice are present. Identity cap: merged footprint.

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
Largest discrepancy: merged diagonal footprint shrunk to documented 20x60ft range; placement unverified
footprintProblem: merged

Critique: Six invented side windows per side removed (2 small rear only), curved parapet as stepped arc and segmental-arch storefront added; corner entry/display/sign recess retained. Regression/detail: openings now sparse/regular per evidence, blank sign recess without lettering, no added complexity.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.72, 0.58, 0.46, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.
