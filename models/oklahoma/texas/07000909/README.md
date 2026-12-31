---
nrhp_ref: 07000909
name: Franklin Hall
state: oklahoma
county: texas
city: Goodwell
address: 201 N. College Ave.
gers_id: 76b7979a-c550-466c-a3ab-beae3329cae4
overture_version: 2
status: finished
held_reason: null
lon: -101.63582387
lat: 36.59421665
eave_height_m: 7.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000909.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000909.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000909
sculpt: sculpt.py
anchor:
  lon: -101.63582387
  lat: 36.59421665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a4a3c112b46859c076ff58880e4c4240e07c8f9fb26859c01803907f0b4c4240957b26a0ae6859c03f428303104c4240ff870508b06859c067b5c01e134c4240a4a3c112b46859c076ff58880e4c4240
  bbox:
  - -101.6359908
  - 36.5941009
  - -101.6356583
  - 36.5943335
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000909 — Franklin Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed in cache-ok4-4)

1910 two-story rectangular rock-faced concrete-block dormitory 37x80 ft, concrete foundation, moderately pitched asphalt hipped roof, broad boxed eaves, smooth concrete-block belt course, three inset round-arched entry porches (east/south/west) plus flush SE entry, flat lug concrete headers/sills; photos: long NW elevation 5 upper/4 lower windows + central arch, short ends 3 upper/2 lower + arch.

## Match decision

Chosen GERS `76b7979a-c550-466c-a3ab-beae3329cae4` v2, score 46.1, dist 11.4 m,
area 346.7 m², sources OpenStreetMap, Microsoft ML Buildings. named 'Franklin Hall Apartments' score46.1 dist11.4 area346.7, margin10.5 over 1010m2 neighbour; 27.2x13.0m at 35deg vs nomination 24.4x11.3m (porches/eaves in footprint).
Anchor = footprint ring vertex-mean (-101.63582387, 36.59421665), never the NRHP point
(-101.63553054099998, 36.59424456900007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.2×13.0 m block on footprint axes
   (u at 35°, centre offset 0,0), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.0 m / total 8.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix: deepened rock-faced block, thicker belt course/foundation band, enlarged windows and round-arched porch entries. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 07000909 Franklin Hall
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-4 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/4/3/3 = 3.4
Verdict: HELD
Largest discrepancy: footprint 27.2x13.0m incl porches/eaves vs 37x80ft; rock-faced block/belt course flat pale and long-elevation window rhythm sparse in render
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story dormitory with hipped roof, broad boxed eaves, inset round-arched entry porches and lug headers/sills matches photos; named Franklin Hall score 46.1.
Regression/detail check: Windows regular, arched entries present, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: stage-5 fix improves but does not fully resolve: footprint 27.2x13.0m incl porches/eaves vs 37x80ft; rock-faced block/belt course flat pale and long-elevation window rhythm sparse in render
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (deepened rock-faced block, thicker belt course/foundation band, enlarged windows and round-arched porch entries). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
