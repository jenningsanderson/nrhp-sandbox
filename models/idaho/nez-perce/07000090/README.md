---
nrhp_ref: 07000090
name: Children's Home Finding and Aid Society of North Idaho
state: idaho
county: nez-perce
city: Lewiston
address: 1805 19th Ave.
gers_id: 0cd656b9-ffbf-41d9-b8b5-7dc6d949fc92
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.00605011
lat: 46.401611009999996
eave_height_m: 8.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000090.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000090.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000090
sculpt: sculpt.py
anchor:
  lon: -117.00605011
  lat: 46.401611009999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000923cd7f761405dc060d1089167334740e094038761405dc00dd3ad8d673347400afda77661405dc0dbe044f46b334740799274cd64405dc022d5c10b6c334740146e43d664405dc08e07b6a569334740de5a817c64405dc0d0c831a36933474014121f8e64405dc0d8dfc8f2643347405cb0afd062405dc020a633e66433474009b254cd62405dc0d2ee46d5653347406fd921fe61405dc0c0b167cf65334740923cd7f761405dc060d1089167334740
  bbox:
  - -117.0061546
  - 46.4015167
  - -117.0059487
  - 46.4017348
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000090 — Children's Home Finding and Aid Society of North Idaho

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge. No judge scores claimed.
Match confidence: medium (nearest, complex of four).

## Evidence (Section 7 read; Photos PDF viewed)

Hurlbut Mansion (1906, Kirtland Cutter), Colonial Revival brick veneer on basalt foundation, 2.5 stories + partial basement, square massing incl porch, reduced rear wing, hipped roof with balustraded deck, two-story gabled wings west/south, Ionic entablature, Palladian dormers N/W/E, three large brick chimneys, north monumental two-story portico four fluted Ionic columns + inset balconied porch. Site has four buildings; only mansion modeled, rear wing demoted. Photo looking southwest at mansion; cottage/annex separate.

## Match decision

Chosen 0cd656b9 v4 (score 26.9, 13.1 m, 15.8x24.1 m) nearest; north square portion modeled as mansion, south rear wing demoted. Rejected 27559876 east block, dd8a7360 large south annex block, f848c613 west cottage-scale block. Assumptive (no candidate >=34), complex flagged.
Anchor = footprint ring vertex-mean (-117.00605011, 46.401611009999996), never the NRHP point
(-117.00632289299995, 46.401741515000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.8x15.0 m model on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 8.2 m / total 11.0 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.3, 0.22, 1], roof [0.32, 0.3, 0.28, 1], accent [0.9, 0.87, 0.8, 1], texture brick.
Gaps: Gabled west/south wings simplified; dormer sash removed in nomination, modeled as openings. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so documented wall colour reads without texture, floating elements seated, merged/complex/unsure models kept inset at documented scale; FOOTPRINTS/anchor unchanged. Complex cap honest: mansion only of four site buildings. South rear wing articulated with two-floor sash and south gabled projection, west gabled wing outset with sash both floors, Palladian arch dormers N/E/W seated in hip slopes, balustraded roof deck, inset balcony floor/rail seated behind portico columns, basalt foundation band, chimneys seated. Stage-5 = candidate, verified no-arg run; `rounds/stage-5.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Independent judge — 07000090

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Complex/assumptive: only the mansion is modelled of four site buildings on a nearest footprint with no candidate >=34; south rear wing is a blank demoted block.
footprintProblem: complex

Square 2.5-storey brick mass, hipped roof, four-column north portico, dormers and three chimneys read, but west/south gabled wings, Palladian dormers, balustraded roof deck and inset balconied porch are weak or missing.

## Final independent re-judge — stage-5

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-5.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus the
match record in README.md; regression-checked against the stage-3 scores
above. Painter ordering in the renderer clips some openings, so openings
were cross-checked against geometry calls and materials against sculpt.py
palette/material assignments. Pass bar: mean>=3.5, no category<3,
footprint>=3; merged/complex/unsure/identity footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3/3/4/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Complex and assumptive: only the mansion is modelled of four site buildings on a nearest footprint with no candidate >=34, so footprint fit is capped; south rear wing remains a demoted block.
footprintProblem: one-of-several

Regression check vs stage-3 (3.00): improved, no regression. West/south gabled wings, Palladian dormers, balustraded roof deck, inset balconied porch behind the four-column portico, basalt foundation and chimneys now read; dormer/portico detailing is crude.
