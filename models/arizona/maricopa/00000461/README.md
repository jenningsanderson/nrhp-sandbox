---
nrhp_ref: '00000461'
name: Tempe Woman's Club
state: arizona
county: maricopa
city: Tempe
address: 1290 S. Mill Ave.
gers_id: d84d53c1-9791-4eb6-9d91-5be52ed2bb05
overture_version: 1
status: held
held_reason: identity_held assumptive nearest match
lon: -111.94023429
lat: 33.415072
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000461.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000461.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000461
sculpt: sculpt.py
anchor:
  lon: -111.94023429
  lat: 33.415072
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000067d5e76a2bfc5bc0679e5c5320b540404f93196f2bfc5bc0a034d42824b54040dc8310902ffc5bc0d0b8702024b54040f4c5de8b2ffc5bc01a355f251fb540407efd101b2cfc5bc01a355f251fb540407efd101b2cfc5bc0679e5c5320b5404067d5e76a2bfc5bc0679e5c5320b54040
  bbox:
  - -111.940403
  - 33.415013
  - -111.94015
  - 33.415166
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: identity_held assumptive nearest match
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000461 — Tempe Woman's Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1936 single-storey adobe/stucco, main hall approx 36x76ft medium gable, smaller south wing 16x57ft perpendicular centre gable, wood siding gable ends, entry offset into south wing on Mill Ave. Photo 1 east facade viewed.

## Match decision

Chosen GERS `d84d53c1-9791-4eb6-9d91-5be52ed2bb05` v1, score 30.1, dist 9.9 m,
area 379.4 m², margin vs next listed candidate 3.4.
nearest 9.9m score30.1 west of Mill Ave, 379m2/8.5m height fits hall+wing; NW house rejected; assumptive identity_held.
Anchor = footprint ring vertex-mean (-111.94023429, 33.415072), never the NRHP point
(-111.94004473899997, 33.41516122200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): flat wider hall windows; wood-siding gable ends in dark roof palette with horizontal siding strips on east gable. Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 4.2 m / total 6.8 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.88, 0.82, 0.72, 1], roof [0.3, 0.28, 0.27, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture stucco. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 00000461 Tempe Woman's Club

Scores: 4/3/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: mean below bar: bowtie openings and missing wood-siding gable ends on an otherwise legible hall-plus-wing
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Main hall and smaller perpendicular south wing with intersecting gables match documented massing; offset Mill Ave entry, steps and gable disc are legible. Windows are evenly spaced but bowtie-shaped in render and too sparse/undifferentiated; wood-siding gable ends are not distinguished. Palette from sculpt.py/README: pale adobe/stucco, dark roof, dark glass.

Regression/detail: cross-gable intact, no floating openings, no roofless range, no accent-black band/chimney misuse, no unevidenced chimney/dormer/signage; porch/entry attached. Footprint capped at 3: assumptive nearest match (30.1, 9.9 m), identity_held.

## Re-judge (stage-5, separate re-judge)

Final scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: assumptive identity caps footprint at 3; hall openings still sparse/undifferentiated
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

Flat wider hall windows are regular rectangles front and opposite, hall-plus-perpendicular-wing intersecting gables and offset entry/steps/disc match photo; wood-siding gable treatment present in roof palette with siding strips. Palette from sculpt.py/README: pale adobe/stucco, dark roof, dark glass. Regression/detail: cross-gable intact, no floating openings/roofless range, no unevidenced chimney/dormer/signage; assumptive identity_held cap unchanged at footprint 3, all other categories >=3.5.
