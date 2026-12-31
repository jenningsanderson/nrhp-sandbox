---
nrhp_ref: '84001102'
name: Underwood Hotel
state: idaho
county: bonneville
city: Idaho Falls
address: 343-349 W. C Street
gers_id: d1558540-6d12-408a-834f-34e836ae792b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0390024
lat: 43.4938565
eave_height_m: 8.4
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001102.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001102.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001102
sculpt: sculpt.py
anchor:
  lon: -112.0390024
  lat: 43.4938565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000015e2917879025cc05a2a6f4738bf4540055e770481025cc069215c5c3ebf454015191d9084025cc06840bd1935bf4540fc1d8a027d025cc0ee08a7052fbf454015e2917879025cc05a2a6f4738bf4540
  bbox:
  - -112.039341
  - 43.4936225
  - -112.038664
  - 43.4940906
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001102 — Underwood Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate on stage-3 geometry).
Status held: independent judge stage-3 3/3/3/3/2 = 2.80 HELD, footprintProblem: too-big; stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1918 two-story light-dark burnt-red brick Underwood/Ross Hotel, stepped attic concrete cap, legend 19 Ward 18 (not modelled) metal scrolls, denticulated metal cornice egg/dart, second story four bays sash pairs/threes, vertical brick band, altered storefront, brick columns pressed-iron capitals shields. Photo from north, narrow front.

## Match decision

Point-in-footprint score90 but 1520m2 42.6x35.9m footprint merged with Rogers block; historic four-bay front block inset at north face by NRHP point, merged extents demoted not modelled overscaled. Rejected Rogers/Hotel Rogers neighbours.
Candidate score 90.0, dist 0.0m, area 1520.4m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-112.0390024, 43.4938565), never the NRHP point [-112.03895719599996, 43.49370782900007].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 18.0x19.9 m on footprint axes (u at 151deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star/diamond muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers as documented;
   lettering not modelled.

Heights eave 8.4 m / total 9.5 m from nomination stories/dimensions and photo proportion.
Wall [0.46,0.24,0.18,1], roof [0.27, 0.25, 0.23, 1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture brick — documented material colours, plain write_model, wall texture coloured from WALL (no beige stage texture).
Gaps: Block depth/position within merged footprint approximate; scrolls/legend omitted. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge largest discrepancy)

Paired plain sash in four bays with dropped sill pieces, vertical brick band, stepped attic cap with concrete coping, legend panel and stepped metal scrolls (plain), storefront columns with trim capitals/shields, darker burnt-red brick. Historic front inset kept; cap stands.

## Judge reviews

# Independent judge — 84001102 Underwood Hotel

Independent critical judge (did not sculpt this model). Stage-3 candidate rendered
at 4 rotations (0/90/180/270) and compared against the nomination Section 7 text
and Photos sheet in cache-tranche2-9, plus sculpt.py geometry/materials (the
painter renderer's ordering hides some openings behind wall triangles, so opening
counts were verified from geometry calls). No sculpt.py/README edits.
Pass bar: mean>=3.5, no category<3, footprint>=3; too-big/unsure-match footprint capped at 2.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Four-bay historic front block is inset in the merged 1,520 m2 Rogers-block footprint with depth/position approximate, so footprint fit is capped at 2; metal scrolls, legend and pressed-iron capitals/shields are absent and brick is uniform rather than light-dark burnt red.
footprintProblem: too-big

Two-story block with four north second-story bays over an altered storefront, bracketed denticulated cornice band, stepped attic cap and brick storefront columns matches the narrow north front in the photo.

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Four-bay front block inset in merged 1,520 m2 Rogers-block footprint (cap 2); stepped attic/scrolls are token and side/rear walls blank, though paired sash, vertical band and storefront capitals/shields improved.
footprintProblem: too-big
