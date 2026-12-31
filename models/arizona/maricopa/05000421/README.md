---
nrhp_ref: '05000421'
name: Buckhorn Baths Motel
state: arizona
county: maricopa
city: Mesa
address: 5900 E. Main St.
gers_id: 059ecd0c-4c79-45fa-ae73-a8b316c1c7bc
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.70270098
lat: 33.41679472
eave_height_m: 3.6
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000421.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000421.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000421
sculpt: sculpt.py
anchor:
  lon: -111.70270098
  lat: 33.41679472
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000061cf80700ed5bc07fa5f3e159b54040ad01a5fcffec5bc0eb611ee857b54040b6d0df95eeec5bc0859675ff58b540400feb32a1eeec5bc0ae9921fa5ab54040061cf80700ed5bc07fa5f3e159b54040
  bbox:
  - -111.7031269
  - 33.4167452
  - -111.7020621
  - 33.4168389
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000421 — Buckhorn Baths Motel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Buckhorn Baths motel units row (complex; bathhouse/office/cottages not modelled), Pueblo Revival rough stucco, flat stepped parapets, false vigas, clay tile porch covers, wood headers/posts. Photo 1 viewed, sign lettering not modelled.

## Match decision

Chosen GERS `059ecd0c-4c79-45fa-ae73-a8b316c1c7bc` v4, score 21.5, dist 18.5 m,
area 659.3 m², margin vs next listed candidate 6.6.
nearest 18.5m score21.5, 99x10m north motel-unit row fits documented L plan; south complex rejected for this model; identity_held complex, one wing modelled.
Anchor = footprint ring vertex-mean (-111.70270098, 33.41679472), never the NRHP point
(-111.70193860399996, 33.41664733500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): sign slab blank pale trim panel (accent-black removed); flat panel openings along wing. Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 3.6 m / total 4.4 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.82, 0.72, 0.6, 1], roof [0.62, 0.34, 0.22, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture stucco. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 05000421 Buckhorn Baths Motel

Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: complex modelled as one 90 m motel-unit wing only, with accent-black sign slab at east end
footprintProblem: complex

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Long motel-unit row, stepped parapets, clay-tile porch shed on posts, false vigas and regular door/window rhythm match photo for this wing; bathhouse/office/cottages absent. Openings bowtie at scale. Palette from sculpt.py/README: rough tan stucco, clay-tile porch roof, dark glass; flat roof pale inset. East-end trim/accent slab reads as signage with dark panel, contrary to lettering-not-modelled.

Regression/detail: porch attached along front, vigas documented, no unevidenced chimney/dormer, but accent-black misuse for sign slab; no floating openings/roofless range. Footprint 2.5 (<3): complex identity_held, 659.3 m2 footprint at 18.5 m, one wing only.

## Re-judge (stage-5, separate re-judge)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: complex modelled as one motel-unit wing only; bathhouse/office/cottages absent
footprintProblem: complex

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

Sign slab is now a blank pale trim panel (accent-black removed) and flat panel openings give a regular door/window rhythm along the wing; stepped parapets, clay-tile porch shed on posts and false vigas match photo for this wing. Palette: rough tan stucco, clay-tile porch roof, dark glass, pale flat-roof inset. Regression/detail: porch attached, vigas documented, no unevidenced chimney/dormer, no lettering modelled; complex identity cap unchanged at footprint 2.5.
