---
nrhp_ref: '94000279'
name: Kingfisher Armory
state: oklahoma
county: kingfisher
city: Kingfisher
address: 301 N. 6th St.
gers_id: 7fc0c683-3822-40b0-855e-844ba9fbb040
overture_version: 4
status: finished
held_reason: null
lon: -97.9309687
lat: 35.86341195
eave_height_m: 7.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000279
sculpt: sculpt.py
anchor:
  lon: -97.9309687
  lat: 35.86341195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000db5db1d0987b58c02b018cc289ee4140b8e3f2c4987b58c078c36cb87eee4140e5aeca2a917b58c095383cce7eee414009298936917b58c048765bd889ee4140db5db1d0987b58c02b018cc289ee4140
  bbox:
  - -97.9312021
  - 35.8632422
  - -97.9307353
  - 35.8635817
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000279 — Kingfisher Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): raised barrel roof in finer arc strips with parapets concealing springing (SE gap closed) and east barrel end wall, corner/pilaster caps and trim band shrunk, denser tall south drill-hall windows, compound segmental-arch entry; addressing judge largest discrepancy (flat barrel, parapet gap, oversized caps).
Status held: awaiting independent judge; stage-5 fix candidate awaiting re-judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1936 WPA armory, red brick cast-concrete detailing, 138x125ft, main entrance west, east barrel-roof drill hall + flat-roof two-story west offices/garage, stepped/castellated parapets all sides, corner/pilasters with stepped concrete caps, narrow vertical steel multiple-light windows, west 3 bays (central compound segmental-arch recessed entry + 3 strip windows above, flanking bays 2 vehicle doors + triplet windows), south admin triplets + drill-hall first-floor windows/central overhead door, east sealed double doors + paired windows, north drill small windows + office triplets. Photo 1 (west/south) viewed.

## Match decision

Chosen GERS `7fc0c683-3822-40b0-855e-844ba9fbb040` v4, score 90.0, dist 0.0 m,
area 1559.0 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint, dist 0.0m, area 1559.0m2, margin 65.5 over 1369.2m2 neighbour 15.5m east; footprint 41.9x37.2m vs nomination 138x125ft (42.1x38.1m) - excellent fit.
Anchor = footprint ring vertex-mean (-97.93096870, 35.86341195), never the NRHP point
(-97.93085004499994, 35.86330235300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.9×37.2 m block on footprint axes
   (u at 0°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, parapets, steps and
   documented features; lettering not modelled.

Eave 7.6m/total 9.4m barrel crown from two-story photo proportion; Overture height 5.11m is ML mean, not used. Palette WALL [0.48, 0.22, 0.18, 1], ROOF [0.3, 0.29, 0.3, 1],
texture brick. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 94000279 Kingfisher Armory
Independent judge (separate from sculptor, tranche ok1-4). Evidence: cache-ok1-4 nomination Text Section 7 + photo-1 (west/south); candidate.gltf rendered with pipeline/render_gltf_png.py.
Scores: 3/3/3/3/5 = 3.4
Verdict: HELD
Largest discrepancy: east barrel roof reads nearly flat in render with a white gap at the south-east parapet, while corner/pilaster caps are oversized blocks — the fortress stepped-parapet silhouette and concealed barrel arc of the photo are not achieved.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Footprint fit excellent (41.9x37.2 m vs documented 138x125 ft). West flat-roof section vs east drill hall, central arched entry, four vehicle doors, upper triplets/strip windows, south/east/north openings, pilasters and castellations are all coded, but south drill-hall fenestration in render is sparse vs photo's tall narrow windows and large overhead doors, entrance is a flat arch not compound segmental-arch recess, and trim band/caps are too wide/light vs cast-concrete detailing on red brick (wall palette itself is correct red brick; render texture does not show it). Raise/close barrel arc, shrink caps, densify south windows.
Regression/detail check: window triplets regular, no irregular overlap; silhouette caps/castellations present but exaggerated, no spurious dormers/chimneys; National Guard signage not modelled (minor).

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/3.5/3/5 = 3.60
Verdict: PASS
Largest discrepancy: east barrel roof still shallow in render and west/east section split weakly differentiated; stepped-parapet fortress silhouette only partly achieved
footprintProblem: none
Re-judge (separate): stage-5 render vs cached NPS photo/Section 7 (cache-ok1-4). Barrel arc closed/raised, caps shrunk, south fenestration densified; footprint excellent vs 138x125 ft. Regression vs stage-3: triplets regular, caps/castellations no longer exaggerated, no invented dormers/chimneys.
