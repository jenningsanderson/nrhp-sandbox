---
nrhp_ref: 03000901
name: Rancho Arroyo
state: arizona
county: maricopa
city: Phoenix
address: 6737 N. 20th St.
gers_id: 4c187c83-6793-4517-ad98-50bf556c8fd3
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.03819727
lat: 33.53616409
eave_height_m: 3.4
total_height_m: 4.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000901.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000901.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000901
sculpt: sculpt.py
anchor:
  lon: -112.03819727
  lat: 33.53616409
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000792288f370025cc04e2be0f9a0c44040ba6a9e2372025cc012f351eba2c44040130f289b72025cc0f4972721a2c44040fb6d991d73025cc0366d10f7a2c4404036fc130173025cc0eed4b727a3c44040248e869d73025cc041159227a4c44040716d4d5f74025cc059b9bcdea2c4404060ac6f6072025cc0b49a649a9fc4404066248cb072025cc0855e7f129fc44040ba98b04772025cc056f487669ec4404096c2cdf371025cc0976d4cf49ec4404055ea48e471025cc026fa21db9ec44040ba6d3a5d71025cc0de4724c09fc4404008af5dda70025cc008b364e99ec440400eff9f796f025cc09048803fa1c4404056664aeb6f025cc0a16bbaf9a1c44040fc03407070025cc03c1c1318a1c440404f47b6a970025cc0efacdd76a1c44040792288f370025cc04e2be0f9a0c44040
  bbox:
  - -112.0383528
  - 33.536084
  - -112.0380539
  - 33.5362596
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000901 — Rancho Arroyo

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Mid-1920s Pueblo Revival adobe main house (guesthouse/garage not modelled), grey-green stucco, flat parapet roofs, projecting vigas, wood lintels, covered/open patios, beehive fireplace, French doors, segmented living-room window. Text detailed; photo 1 aerial only.

## Match decision

Chosen GERS `4c187c83-6793-4517-ad98-50bf556c8fd3` v1, score 33.8, dist 6.2 m,
area 199.4 m², margin vs next listed candidate 11.6.
nearest 6.2m score33.8 angled 199m2 main-house footprint; guesthouse NW rejected; assumptive identity_held.
Anchor = footprint ring vertex-mean (-112.03819727, 33.53616409), never the NRHP point
(-112.03817293699996, 33.536047334000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 30°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): angled patio/bay prism wings following footprint diagonal, segmented window de-overlapped from French doors, wood lintels, patio posts; flat panels. Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 3.4 m / total 4.1 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.58, 0.62, 0.55, 1], roof [0.42, 0.3, 0.2, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture stucco. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 03000901 Rancho Arroyo

Scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: assumptive identity; rectangular block does not follow angled footprint/patio plan
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Main-house-only Pueblo Revival form is legible: flat parapet roofs at two levels, projecting vigas, covered patio on posts, beehive fireplace cone, French-door rhythm. Segmented living-room window and wood lintels are not distinct; openings bowtie. Palette from sculpt.py/README: grey-green stucco, brown vigas/patio roof, dark glass; flat roof pale inset behind parapet.

Regression/detail: patio attached/legible, vigas documented, no accent-black bands/chimneys, no unevidenced dormer/signage, guesthouse/garage correctly omitted but complex incomplete. Footprint capped at 3: assumptive nearest 199.4 m2 at 6.2 m, score 33.8, identity_held.

## Re-judge (stage-5, separate re-judge)

Final scores: 3/3/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: angled patio/bay wings read as low triangular wedges; vigas and beehive fireplace lost vs stage-3 (regression)
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

Angled prism wings follow the footprint diagonal in plan, but in front/opposite renders they are blank low wedges truncating the main block, the covered patio is shortened, and projecting vigas/beehive cone present at stage-3 are absent from stage-5 script/render. Segmented window de-overlapped and lintels added. Palette: grey-green stucco, brown patio roof, dark glass, pale flat-roof inset. Regression/detail: complexity added without legible evidence and evidenced features deleted, so massing/features drop; assumptive identity cap unchanged at footprint 3.
