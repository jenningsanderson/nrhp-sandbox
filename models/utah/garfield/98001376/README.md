---
nrhp_ref: 98001376
name: Panguith Social Hall
state: utah
county: garfield
city: Panguitch
address: 50 E. Center St.
gers_id: 05d03d75-1b47-4995-a557-332df28a189a
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.434772675
lat: 37.823151100000004
eave_height_m: 7.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001376.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001376.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001376
anchor:
  lon: -112.434772675
  lat: 37.823151100000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002ada6674d11b5cc01c237e6a61e94240815b77f3d41b5cc057b1f84d61e94240a5be2cedd41b5cc0b130444e5fe942400a117008d51b5cc01d716d4d5fe942406902a0e5d41b5cc022c9079854e94240ace694dbd11b5cc0933c32b154e942408fb6e0fbd11b5cc04738d2be5ee942408ffe976bd11b5cc02ff603c35ee942402ada6674d11b5cc01c237e6a61e94240
  bbox:
  - -112.4348775
  - 37.8228941
  - -112.434657
  - 37.8232854
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001376 — Panguith Social Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Panguitch Social Hall (c.1908, remodelled c.1920 after fire), 50 E Center St: two-story vernacular brick, Prairie School stuccoed facade, arched Romanesque side windows, long rectangular plan, central recessed main entrance, 20-ft front extension c.1920, stage north end, SOCIAL HALL sign panel (lettering not modelled), Carnegie Library next door east (Section 7; Photos pp.1-2 viewed, south facade + north/east elevations).

## Match decision

REASSIGNED: nearest a87d8d99 (238 m2 thin 6.9x36.8 m strip at NRHP point) rejected — not the two-story hall; named 'Panguitch Social Hall' 05d03d75 (723 m2, name-sim 0.98, 139 m from point) chosen by name + address order (50 E west of library 75 E) + Section 7 'library next door to the east' convergence. Identity held for point offset, anchor unverified.
Anchor = footprint ring vertex-mean (-112.434772675, 37.823151100000004), never the NRHP
point [-112.43350588499999, 37.822450256000025]. Footprint 722.9 m2, dist 139.3 m,
score 24.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Panguitch Social Hall'.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 7.2 m, total 9.4 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

subdivided merged trace to two-story hall only (long plan centred in trace, not barn filling it); stuccoed 20-ft front extension with recessed central entry, picture windows, blank sign panel (no lettering), full-size arched side windows in regular 6-bay x 2-floor rhythm.

## Judge reviews

# Judge — 98001376 (UT-7, garfield)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2.5/2.5/2/3/2 = 2.40
Verdict: HELD
footprintProblem: too-big

Largest discrepancy: 723 m2 / 43 m trace renders as a long gabled barn, not the two-story Prairie/Romanesque hall; stucco front, recessed entry, front extension and sign panel missing.

Fix instructions: Check named trace for merged extent and subdivide to hall only, model two-story long plan with stuccoed south facade, recessed central entry, arched side windows at full size, 20-ft front extension and sign panel (no lettering).

## Re-judge (stage 5)

Re-judge scores: 2.5/3.5/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 723 m2 merged trace 139 m from point subdivided to a still over-long gabled barn; two-story Prairie/Romanesque hall, stucco front and sign panel do not read.
footprintProblem: merged
Regression check: Arched side windows regular at full size; front extension grounded; gable roof dominates (hall should read flatter/two-story); sign-panel silhouette absent in render.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Arched rhythm and front extension/recessed entry added, but massing and merged footprint fit <3, so HELD.
