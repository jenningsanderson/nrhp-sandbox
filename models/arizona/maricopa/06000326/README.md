---
nrhp_ref: '06000326'
name: Glendale High School Auditorium
state: arizona
county: maricopa
city: Glendale
address: 6216 W. Myrtle Ave.
gers_id: e58823d5-dadc-4a3c-9e48-62caf4d5a007
overture_version: 2
status: finished
held_reason: null
lon: -112.19429679
lat: 33.53907731
eave_height_m: 7.0
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000326
sculpt: sculpt.py
anchor:
  lon: -112.19429679
  lat: 33.53907731
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000007f55890d710c5cc0ec9c0bc803c54040d858d306710c5cc0f73b1405fac4404043f8bc87700c5cc021bbc106fac44040e4d87a86700c5cc034d0c65bf8c44040ce154acb6d0c5cc0b14dcf60f8c440409875b5cb6d0c5cc0633abe07f9c44040271c30fe6c0c5cc0f8f99408f9c4404057b7d5076d0c5cc0a89bd54c08c540406e217eb46e0c5cc0c0dda34808c540402d6002b76e0c5cc04e8c1b6d0bc54040ba111615710c5cc03c4f3c670bc540407f55890d710c5cc0ec9c0bc803c54040
  bbox:
  - -112.194402
  - 33.5388293
  - -112.1941524
  - 33.5394112
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000326 — Glendale High School Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Glendale HS Auditorium, stucco over brick, original 145x68ft plus 78ft north rear addition, 35ft high, symmetrical south entry facade curvilinear cast-stone parapet, round arch entry, side piers with doors/windows, bowstring roof. Text only, Photos PDF not digitized.

## Match decision

Chosen GERS `e58823d5-dadc-4a3c-9e48-62caf4d5a007` v2, score 90.0, dist 0.0 m,
area 1342.3 m², margin vs next listed candidate 65.4.
score90 point-in 1342m2 N-S footprint fits documented length; confident.
Anchor = footprint ring vertex-mean (-112.19429679, 33.53907731), never the NRHP point
(-112.19434219199997, 33.53898648300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): bowstring curved roof profile (panelized arc quads + arched gable infill) replacing plain gable; curvilinear cast-stone parapet crest on south entry; flat arch/panel openings. Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 7.0 m / total 10.7 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.88, 0.82, 0.72, 1], roof [0.72, 0.68, 0.62, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture stucco. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 06000326 Glendale High School Auditorium

Scores: 3/3.5/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: text-only evidence: bowstring roof modelled as plain gable and curvilinear cast-stone parapet absent
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Photos not digitized, text-only judging. Long auditorium plus north rear addition, symmetrical south entry projection with arch/steps, side pier strips and regular tall openings match documented dimensions/plan. Defining bowstring profile and curvilinear parapet are not legible; rear range is a pale flat inset behind parapet. Palette from sculpt.py/README: pale stucco, pale roof, dark glass.

Regression/detail: no roofless range (rear flat cap inset present), piers attached, band trim not accent-black, no unevidenced chimney/dormer/signage, openings regular bowties. Footprint 4: confident point-in 1342.3 m2, score 90, margin 65.4.

## Re-judge (stage-5, separate re-judge)

Final scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: text-only evidence (photos not digitized); curvilinear parapet crest still small at entry
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

Text-only judging: bowstring curved roof profile (panelized arc with arched gable infill) now clearly replaces the plain gable, per Section 7 bowstring trusses; curvilinear cast-stone parapet crest present on south entry with round-headed arch, side pier strips and regular tall flat-panel openings. Palette: pale stucco/cast stone, pale composition roof, dark glass. Regression/detail: rear flat cap inset retained (no roofless range), piers attached, no unevidenced chimney/dormer/signage; confident footprint unchanged at 4.
