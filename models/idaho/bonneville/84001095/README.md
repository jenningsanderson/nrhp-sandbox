---
nrhp_ref: '84001095'
name: Kress Building
state: idaho
county: bonneville
city: Idaho Falls
address: 451 N. Park Ave.
gers_id: ab2a45e7-1658-414e-9efa-81ca1e844f56
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0405975
lat: 43.4933016
eave_height_m: 8.8
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001095
sculpt: sculpt.py
anchor:
  lon: -112.0405975
  lat: 43.4933016
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002ad6ba1e96025cc0111ec8d523bf4540a7c98cb795025cc0dbd6bbe424bf4540eb43cd469d025cc01a5245f12abf454043e21e4b9f025cc06a77fea325bf4540350873bb97025cc02bfc74971fbf45401e8425c396025cc07d36172422bf45402ad6ba1e96025cc0111ec8d523bf4540
  bbox:
  - -112.0409725
  - 43.4931516
  - -112.040388
  - 43.493498
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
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

# 84001095 — Kress Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate on stage-3 geometry).
Status held: independent judge stage-3 3/3/3/3/2 = 2.80 HELD, footprintProblem: too-big; stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1930-32 two-story brick, terra-cotta facade, front six second-story bays pilasters egg/dart+garland capitals, double 6/6 sash each bay (plain dark), molding bands, cornice scroll dentils, attic parapet Kress legend (not modelled) heraldic terra-cotta, storefront curved glass/mezzanine. Photo from south.

## Match decision

Exact-name Kress score58.5 dist6.5m; nearer MarCellar's 0.6m rejected wrong building. Duplicate GERS note: same footprint was top candidate for demolished Douglas-Farr 84001035 (score20.1) - rejected there, claimed only here. Footprint depth 42.5m rear extent demoted to 30m block.
Candidate score 58.5, dist 6.5m, area 869.3m2, evidence ['dist 6.5m', "name-sim 1.00 'Kress Building'"].
Anchor = footprint ring vertex-mean (-112.0405975, 43.4933016), never the NRHP point [-112.04067917299994, 43.49315191800008].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 30.2x20.6 m on footprint axes (u at 151deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star/diamond muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers as documented;
   lettering not modelled.

Heights eave 8.8 m / total 9.7 m from nomination stories/dimensions and photo proportion.
Wall [0.52,0.34,0.24,1], roof [0.28, 0.26, 0.24, 1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture brick — documented material colours, plain write_model, wall texture coloured from WALL (no beige stage texture).
Gaps: Terra-cotta facade represented by accent bands/pilasters, wall readable warm brick; lettering omitted. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge largest discrepancy)

Light terra-cotta front plane in trim differentiated from darker warm-brick sides, double plain sash in six bays, pilasters with capitals, dentil brackets, attic parapet with stepped centre, heraldic shields and legend panel (plain). Demoted depth kept; cap stands.

## Judge reviews

# Independent judge — 84001095 Kress Building

Independent critical judge (did not sculpt this model). Stage-3 candidate rendered
at 4 rotations (0/90/180/270) and compared against the nomination Section 7 text
and Photos sheet in cache-tranche2-9, plus sculpt.py geometry/materials (the
painter renderer's ordering hides some openings behind wall triangles, so opening
counts were verified from geometry calls). No sculpt.py/README edits.
Pass bar: mean>=3.5, no category<3, footprint>=3; too-big/unsure-match footprint capped at 2.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 869 m2 footprint's 42.5 m rear depth is demoted to a 30.2x20.6 m block (footprint capped at 2), and the light terra-cotta front is not differentiated from the warm-brown brick side walls; attic parapet/heraldic devices absent.
footprintProblem: too-big

Six second-story front bays between pilasters, storefront row, molding/cornice bands and four side windows reproduce the south photo's bay rhythm, though front windows are single wide panels rather than double six-over-six sash.

Final scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: 42.5 m rear depth demoted to a 30.2x20.6 m block (cap 2); attic parapet/heraldic devices remain token, though light terra-cotta front now differentiates from brick sides with six double-sash bays.
footprintProblem: too-big
