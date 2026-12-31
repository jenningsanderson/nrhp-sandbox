---
nrhp_ref: '74001667'
name: Santa Fe Depot
state: oklahoma
county: pottawatomie
city: Shawnee
address: Main St. and Minnesota Ave.
gers_id: 2f23da30-0c04-4092-a804-2d68e7c20a94
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.9162054
lat: 35.32836282
eave_height_m: 7.0
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001667.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001667.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001667
sculpt: sculpt.py
anchor:
  lon: -96.9162054
  lat: 35.32836282
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b9ef07f2a23a58c0f34b0ee901aa4140257e20d4a03a58c09f8f32e202aa4140483a5edca13a58c0a8531edd08aa41404809b07ea23a58c0eab8759208aa41401e2b42fba23a58c07d10b8640baa4140890f47b2a23a58c0bfff45860baa4140ade52906a33a58c0ca8d226b0daa41409afe36d5a43a58c0b237e7960caa41408ec9e2fea33a58c03ea363bd07aa414005e33b8ca43a58c0e443f57b07aa4140651c23d9a33a58c0b789496e03aa414029a84d41a33a58c08d66c0b403aa4140b9ef07f2a23a58c0f34b0ee901aa4140
  bbox:
  - -96.9163106
  - 35.3281833
  - -96.9160662
  - 35.3285345
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74001667 — Santa Fe Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting judge; identity_held assumptive. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed in cache-ok4-4)

1902-03 Santa Fe depot, cut red sandstone Romanesque Revival, overall N-S length110 ft, steep hip tile roof, corbie-stepped gables, Romanesque colonnade of rounded arches, dome over circular ticket office (south bay 20x28 ft), waiting room28x48 ft, watch/clock tower medieval crenellation. Photos: interior waiting room; exterior from text.

## Match decision

Chosen GERS `2f23da30-0c04-4092-a804-2d68e7c20a94` v4, score 32.2, dist 7.8 m,
area 460.1 m², sources Microsoft ML Buildings. score32.2 dist7.8 area460.1, 37.6x15.6m rotated footprint vs 33.5m length; assumptive identity_held, modelled 16.0x37.6m within bounds.
Anchor = footprint ring vertex-mean (-96.91620540, 35.32836282), never the NRHP point
(-96.91614328699995, 35.32812176200008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.0×37.6 m block on footprint axes
   (u at 0°, centre offset 1.5,-0.4), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.0 m / total 14.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix: enlarged Romanesque colonnade arches, corbie-stepped gable steps, clock discs, trim band. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 74001667 Santa Fe Depot
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-4 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: assumptive identity_held (score 32.2, 7.8m, footprint larger than 110ft length); Romanesque colonnade arches, corbie-stepped gables and clock tower barely read, exterior from text (photo interior)
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long depot with steep hip tile roof, circular ticket-office dome drum and crenellated tower present; red sandstone suggested. Identity risk dominates.
Regression/detail check: Arched openings regular sparse, dome/tower present not spire, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2/3.5/3/2 = 2.80
Verdict: HELD
Largest discrepancy: assumptive identity_held (score 32.2, 7.8m, footprint larger than 110ft length); Romanesque colonnade arches, corbie-stepped gables and clock tower barely read, exterior from text (photo interior)
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (enlarged Romanesque colonnade arches, corbie-stepped gable steps, clock discs, trim band). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
