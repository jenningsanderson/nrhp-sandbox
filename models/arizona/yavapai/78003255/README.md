---
nrhp_ref: '78003255'
name: Sloan House
state: arizona
county: yavapai
city: Prescott
address: 128 N. Mt. Vernon
gers_id: 574065a1-6924-4b1f-ae9a-ef8e5dc6c5e2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.4635072
lat: 34.5421642
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003255.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003255.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003255
sculpt: sculpt.py
anchor:
  lon: -112.4635072
  lat: 34.5421642
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007444be4ba91d5cc0ea92718c644541407444be4ba91d5cc078b7b244674541400283a44fab1d5cc078b7b244674541400283a44fab1d5cc0ea92718c644541407444be4ba91d5cc0ea92718c64454140
  bbox:
  - -112.463581
  - 34.542131
  - -112.463458
  - 34.542214
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003255 — Sloan House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: awaiting re-judge after stage-5 fix; footprint 103.5m2 too-small vs 40ft-square plan; neighbour-identity risk at 25.8m.

## Evidence (Section 7 read; Photos PDF viewed)

1900-01 Neo-Classical/Georgian Revival 2.5-story frame, 40ft square, symmetrical, truncated hipped roof with railed deck, central porticos on three facades, dormer over front portico, horizontal siding, corner pilasters. Front photo viewed. NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `574065a1-6924-4b1f-ae9a-ef8e5dc6c5e2` v2, score 14.2, dist 25.8 m,
area 103.5 m², sources OpenStreetMap, Microsoft ML Buildings. nearest de47dd4c 838m2/17.1m rejected as merged complex vs 40ft-square plan; chosen 103.5m2 11.3x9.2m at 25.8m by size/address convergence, score14.2.
Identity: identity_held: merged 838m2 nearest rejected; size-fit candidate at 25.8m chosen, neighbour risk flagged.
Anchor = footprint ring vertex-mean (-112.4635072, 34.5421642), never the NRHP point [-112.46328543599998, 34.542398287000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at 0°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.93, 0.91, 0.86, 1] / roof [0.4, 0.38, 0.36, 1] / accent [0.25, 0.3, 0.34, 1], texture clapboard, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 6.4 m / total 8.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
5. Stage-5 fix (judge largest discrepancy): explicit wide front dormer proud of hip slope with paired lights/pediment; portico entablatures and thicker pilasters/columns within existing footprint.

## Judge reviews

# Independent judge — 78003255 Sloan House

Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: chosen 103.5 m2 footprint at 25.8 m is well under the documented 40 ft-square (149 m2) plan and carries neighbour-identity risk
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: Truncated hipped roof with railed deck, three central porticos, corner pilasters and symmetrical regular openings match the nomination/photo well. Porticos are small/flat-roofed and the dormer over the front portico barely reads in render (small roof-slope triangle), weakening the front silhouette. Horizontal siding/pale palette plausible.

Regression/detail check: Stage1->3 adds regular openings, pilasters, rails; no window regression. Dormer is the silhouette detail to enlarge/clarify; no invented chimney/signage.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: 103.5 m2 footprint at 25.8 m is too small for the documented 40 ft-square plan, with neighbour-identity risk
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: Truncated hip with railed deck, symmetrical mass, three porticos with entablatures/thicker pilasters and a now-legible wide front dormer with paired lights/pediment match Section 7/front photo well. Openings are regular and symmetrical. Horizontal-siding pale palette plausible from README (render tan/texture-blind).

Regression/detail check: Improvement over stage-3 dormer triangle/porticos with no window irregularity or invented chimney/signage. Dormer/portico silhouette now evidence-led; footprint alone holds it.
