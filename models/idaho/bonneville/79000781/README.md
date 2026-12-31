---
nrhp_ref: '79000781'
name: Bonneville County Courthouse
state: idaho
county: bonneville
city: Idaho Falls
address: Capital Ave. and C St.
gers_id: 3959c54f-bb6d-4b2c-bef3-20243abc6251
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0413957
lat: 43.494889
eave_height_m: 9.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000781.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000781.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000781
sculpt: sculpt.py
anchor:
  lon: -112.0413957
  lat: 43.494889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000290000001e937b70ad025cc0594dd7135dbf4540add799e7ad025cc0a7a267695dbf45404782ba92ae025cc0adad8ed25bbf4540185dde1cae025cc0dda7f45d5bbf454065f4ed6eaf025cc0a9a0a2ea57bf454085ee9238ab025cc075c7629b54bf45403d563a69ab025cc0ed87331a54bf454072970ee7ab025cc07cd2890453bf45408b9af91faa025cc0b8c260a351bf45407fefdbb5a9025cc0dc7e9eab52bf4540cda32c8da9025cc0bec1172653bf4540fe052747a6025cc012842ba050bf454063416150a6025cc001eb275250bf45406096d123a1025cc0b58d9a0a4cbf454037be9b13a0025cc0672c9ace4ebf45407f59901c9f025cc0737e2f2a4ebf454008cd09359e025cc0f43c6eae50bf454002ae75f39e025cc05f63f26151bf4540269efd929e025cc0e2838da152bf45409c3b5519a1025cc06a8f728b54bf4540d251b3aca0025cc08774d3c155bf4540606523c6a1025cc0ce7cbdb156bf454012f6ed24a2025cc08774d3c155bf454075da649ea6025cc0e4ccc01259bf4540695d5958a6025cc0d2472a9d59bf4540f9201510a4025cc038ff65ad57bf45400cee62f5a2025cc00da25ae95abf45405a492bbea1025cc04ff344c659bf45408b1bb7989f025cc0c916ee015fbf4540011b6bdaa0025cc0db954c0460bf45407f28e2be9f025cc00f13680b63bf45401146a286a5025cc07e46d8a667bf4540c8efc8b3a6025cc0de8893a064bf4540ce925beea7025cc04f102b9265bf454008bcdddca9025cc0f894528660bf45404bc8ac83a8025cc0b7bf69b05fbf45400ed8d5e4a9025cc00c9c22765cbf45409ef7b5e4a7025cc00d7448c55abf4540fd5b131ca8025cc0d83274475abf4540842d76fbac025cc0dc114e0b5ebf45401e937b70ad025cc0594dd7135dbf4540
  bbox:
  - -112.0419576
  - 43.4945081
  - -112.0409062
  - 43.4953507
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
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

# 79000781 — Bonneville County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate on stage-3 geometry).
Status held: independent judge stage-3 3/3/3/3/2 = 2.80 HELD, footprintProblem: too-big; stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story reinforced-concrete courthouse, Denver turkey-brick veneer second story, stuccoed ground story, outset central entry bay, Corinthian pilasters/entablature, round arch over doors, five bays wide/deep, triple double-hung sash per bay, shield plaques at corners/center, denticulated cornice+parapet, shallow dome-like central skylight. Photo front from southeast.

## Match decision

Exact-name point-in-footprint 3959c54f score115, but 3867m2 footprint is merged courthouse complex (89x77m); historic 5x5-bay block inset/demoted inside it around NRHP point, annex extents not modelled overscaled. Rejected county annex/elections/treasurer name-similar blocks.
Candidate score 115.0, dist 0.0m, area 3867.5m2, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Bonneville County Courthouse'"].
Anchor = footprint ring vertex-mean (-112.0413957, 43.4948890), never the NRHP point [-112.04120628899994, 43.49503799900003].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 30.0x28.0 m on footprint axes (u at 151deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star/diamond muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers as documented;
   lettering not modelled.

Heights eave 9.2 m / total 10.0 m from nomination stories/dimensions and photo proportion.
Wall [0.48, 0.3, 0.22, 1], roof [0.25, 0.23, 0.22, 1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture brick — documented material colours, plain write_model, wall texture coloured from WALL (no beige stage texture).
Gaps: Historic block position within merged complex approximate from NRHP point/photo; skylight as low cyl disc, not a dome tower. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge largest discrepancy)

Entry centred in historic block (u=-5), regular 5x5 bay rhythm on all elevations, stucco ground story differentiated in trim below turkey-brick upper story, pilasters/dentil brackets, dark plain sash. Historic inset kept; footprint cap stands.

## Judge reviews

# Independent judge — 79000781 Bonneville County Courthouse

Independent critical judge (did not sculpt this model). Stage-3 candidate rendered
at 4 rotations (0/90/180/270) and compared against the nomination Section 7 text
and Photos sheet in cache-tranche2-9, plus sculpt.py geometry/materials (the
painter renderer's ordering hides some openings behind wall triangles, so opening
counts were verified from geometry calls). No sculpt.py/README edits.
Pass bar: mean>=3.5, no category<3, footprint>=3; too-big/unsure-match footprint capped at 2.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Merged 3,867 m2 courthouse-complex footprint with the historic block inset by the NRHP point (footprint capped at 2); entry bay is off-centre in the 30 m block and south bays are irregularly spaced, and the light stuccoed ground story is not differentiated from the turkey-brick upper story.
footprintProblem: too-big

Two-story flat-roofed block, outset entry with columns/steps, cornice bands, corner shield boxes and a low central skylight disc are present, and side elevations carry two levels of sash, but only three side bays against the documented five-by-five bay rhythm.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged 3,867 m2 courthouse-complex footprint with historic block inset (cap 2); flat roof/skylight disc and blank rear elevation understate the stepped parapet and outset entry pavilion, though stucco ground story now reads against turkey-brick upper story.
footprintProblem: too-big
