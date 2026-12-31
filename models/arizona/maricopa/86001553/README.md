---
nrhp_ref: '86001553'
name: Yaun Ah Gim Groceries
state: arizona
county: maricopa
city: Phoenix
address: 1002 S. Fourth Ave.
gers_id: 6b52af2a-8242-4fbf-815b-70b5408ed3bc
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0795842
lat: 33.43799763
eave_height_m: 4.4
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001553.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001553.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001553
sculpt: sculpt.py
anchor:
  lon: -112.0795842
  lat: 33.43799763
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000007d5bb05417055cc0aac42bff10b840408845b18119055cc00f00660811b840407608d27b19055cc0ab6e3f2a0fb84040b35a05d616055cc0b1732e200fb84040360b0ff516055cc05d41898510b840407d5bb05417055cc0aac42bff10b84040
  bbox:
  - -112.0796818
  - 33.4379616
  - -112.0795188
  - 33.4380198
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

# 86001553 — Yaun Ah Gim Groceries

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence

1919 Yaun Ah Gim Groceries: 1-story brick market 50ft long x40ft wide, single-bay corner entry, segmental brick arch lintels, north facade small door, east facade 3 small windows + 1 large display window, openings boarded c.1975. Text read, photo thumbnail viewed.

## Match decision

Chosen GERS `6b52af2a-8242-4fbf-815b-70b5408ed3bc` v1, score 36.1, dist 3.9 m,
area 90.5 m², Overture height 4.3, name None.
score 36.4, 3.9m; footprint 15.1x6.4m is northern portion of documented 15.2x12.2m building, modelled within footprint, identity_held partial. Anchor = footprint ring vertex-mean (-112.0795842, 33.43799763),
never the NRHP point [-112.07954895399996, 33.437926222000044].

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

Heights eave 4.4 m / total 5.0 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.56, 0.36, 0.29, 1] ROOF [0.74, 0.7, 0.64, 1] TEXTURE brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): partial footprint (~half documented depth) flagged, not extended; east facade corrected to 1 large display + 3 small arched windows with lintels, north small door + corner entry, other faces near-blank, stepped parapet. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Judge reviews

# Judge — 86001553 Yaun Ah Gim Groceries (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 2.5/3/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: footprint is only the northern portion (15.1x6.4m) of the documented 50x40ft market, so plan depth is about half
footprintProblem: too-small

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: Brick 1-storey range, east display/small windows, north door, corner entry and lintel band follow text, but partial footprint prevents a whole-building read. Identity cap: partial footprint.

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
Largest discrepancy: footprint only northern portion (~half documented depth) of 50x40ft market
footprintProblem: too-small

Critique: East facade corrected to large display + 3 small arched windows with lintels, north/corner entries, near-blank other faces and stepped parapet. Regression/detail: invented side openings removed, remaining openings regular, no invented signage; partial-footprint cap unfixable.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.56, 0.36, 0.29, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.
