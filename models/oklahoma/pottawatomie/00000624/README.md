---
nrhp_ref: '00000624'
name: Barnard Elementary School
state: oklahoma
county: pottawatomie
city: Tecumseh
address: 315 E. Locust St.
gers_id: 17491754-3939-4468-94a0-5ee2316b86a0
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.93360698
lat: 35.25503862
eave_height_m: 9.5
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000624.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000624.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000624
sculpt: sculpt.py
anchor:
  lon: -96.93360698
  lat: 35.25503862
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010600000002000000010300000001000000120000008af6c2aeb73b58c0688297cfa8a0414029f922ebba3b58c01b892bc2a8a0414071bf8ddeba3b58c0e3bca4d6a0a0414000636cd7ba3b58c04a044fc69da041403024cc59c43b58c0a90c88b59da041407e1d3867c43b58c05915e126a3a04140295888b3c73b58c05915e126a3a04140ffd8dab1c73b58c0a45588a29ba04140763aebaec73b58c07da0cb8a97a041409c8136dec23b58c04d1c2f9397a041403d62f4dcc23b58c0fbc7e7ba95a04140142e9a84c13b58c0b9066cbd95a04140734ddc85c13b58c04dee1c6f97a0414017a53ad3ba3b58c07168db7a97a0414017a53ad3ba3b58c0b3fb445497a04140553f259db73b58c09bb9765897a04140d2bc2da2b73b58c031b610e4a0a041408af6c2aeb73b58c0688297cfa8a04140010300000001000000050000008b750536c23b58c0d7f445e7a1a041401cfadd2abe3b58c0a16bbaf9a1a0414075143136be3b58c0f784364aa8a041402b6dcc46c23b58c09249fc40a8a041408b750536c23b58c0d7f445e7a1a04140
  bbox:
  - -96.9337327
  - 35.2549409
  - -96.9334819
  - 35.2551358
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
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

# 00000624 — Barnard Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting judge; identity_held merged multipolygon, original part modelled. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed in cache-ok4-4)

1909 two-story red-brick Romanesque Revival school, raised basement, symmetrical identical N/S and E/W facades, combination hipped/cross-gabled asphalt roof (steep hip, four centred lower cross-gables, small E-W ridge), centred pavilion gables each facade, buff-brick corbelled belt courses, segmental-arched windows buff lintels/stone sills, N/S 9 second-level windows (3/bay), round-arched recessed entries N/S, E/W 8 windows/floor, round-arched louvered gable vents N/S, '19 BARNARD 09' buff brick lettering (band modelled, lettering not), single offset chimney. Photo viewed.

## Match decision

Chosen GERS `17491754-3939-4468-94a0-5ee2316b86a0` v3, score 41.4, dist 23.6 m,
area 3417.0 m², sources OpenStreetMap, Microsoft ML Buildings. named 'Barnard Elementary School' score41.4 dist23.6 area3417 MERGED multipolygon campus; modelled second part 22.8x21.5m area481 (original school), main 94x60m part is later additions; identity_held merged/complex.
Anchor = footprint ring vertex-mean (-96.93360698, 35.25503862), never the NRHP point
(-96.93378237499996, 35.254356478000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.8×21.5 m block on footprint axes
   (u at 0°, centre offset 0,0), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 9.5 m / total 13.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix: saturated red brick, BARNARD letter band, thicker belt courses, gable vents enlarged. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 00000624 Barnard Elementary School
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-4 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/3/2/2 = 2.6
Verdict: HELD
Largest discrepancy: merged multipolygon identity_held original part modelled; red brick renders pale, BARNARD lettering band blank, belt courses/vents simplified
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story Romanesque school with steep hip/cross-gables, pavilion gables, segmental windows, round-arch entries and chimney present in form. Merged footprint dominates.
Regression/detail check: Windows regular 3/bay, chimney present, gable vents weak, no spurious dormers.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: merged multipolygon identity_held original part modelled; red brick renders pale, BARNARD lettering band blank, belt courses/vents simplified
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (saturated red brick, BARNARD letter band, thicker belt courses, gable vents enlarged). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
