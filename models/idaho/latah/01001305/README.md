---
nrhp_ref: '01001305'
name: Kenworthy Theatre
state: idaho
county: latah
city: Moscow
address: 508 S. Main St.
gers_id: 5382cc05-23b7-41ec-ad36-699de76de2ca
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.0009023
lat: 46.73073088333333
eave_height_m: 8.0
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001305.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001305.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001305
sculpt: sculpt.py
anchor:
  lon: -117.0009023
  lat: 46.73073088333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000001288d7f50b405dc0f443b63d8b5d474031e47dc113405dc0f443b63d8b5d474031e47dc113405dc044696ff0855d4740051c9d4e0d405dc044696ff0855d47401288d7f50b405dc0b0a998ef855d47401288d7f50b405dc0f443b63d8b5d4740
  bbox:
  - -117.0012058
  - 46.7306499
  - -117.00073
  - 46.7308118
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001305 — Kenworthy Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Judge scores in JUDGE.md (stage-3 gate).

## Evidence (Section 7 read; Photos PDF viewed)

Two-story Modern Movement theatre facing west between adjoining buildings, 1949 facade square terra-cotta tiles light green lower third and light upper two-thirds separated by double row narrow rounded tiles also on parapet above rounded roof, glass/metal lobby entrance double entry and two double exit doors with transoms, poster windows flanking, ticket booth south with concave tiles, triangular marquee white with deep-green trim bulb rows and large neon K on narrow column, rectangular neon sign above parapet, two windows each side of marquee center, rear red brick arched door loading door windows and large circular window. Photo 1 of 8.

## Match decision

top candidate score49.5 dist15.5m area649.3m2 named Kenworthy Theatre; outline includes adjoining depth, facade width verified by name. Chosen 5382cc05-23b7-41ec-ad36-699de76de2ca v1 score 49.5, dist 15.5 m,
area 649.3 m2. Anchor = footprint ring vertex-mean (-117.0009023, 46.73073088333333),
never the NRHP point (-117.00126016499996, 46.73094671400003).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 8.0 m / total 9.6 m from nomination form, documented dimensions
and photo proportion. Wall [0.84, 0.84, 0.8, 1], roof [0.22, 0.42, 0.34, 1], accent [0.10, 0.14, 0.18, 1], texture stucco.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge defects)

Historic theatre block inset at west/front of 649.3m2 merged outline with rear remainder demoted to low slab (facade no longer dwarfed), flat roof roof-coloured behind parapet, green terra-cotta band on front facade only (no wrap), enlarged triangular marquee with K column/sign and rectangular sign above parapet. Plain sash dark glazing [0.10, 0.14, 0.18]; wall material carries baseColorFactor (wall colour) over light pattern texture so rendered colour matches documented colour without texture x baseColor double-darkening. FOOTPRINTS/anchor (ring vertex-mean) unchanged; footprintProblem: too-big. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

Scores: 2.5/2.5/2.5/3/2 = 2.50
Verdict: HELD
Largest discrepancy: 649.3m2 merged slab dwarfs facade; marquee undersized, no K sign, green band wraps all sides
footprintProblem: too-big
Final scores: 2.5/2.5/2.5/3/2 = 2.50
Verdict: HELD
Largest discrepancy: Facade still dwarfed at the end of the 649.3m2 merged slab; marquee is a green slab not white triangular, K sign illegible, green band too dark/heavy
footprintProblem: too-big
