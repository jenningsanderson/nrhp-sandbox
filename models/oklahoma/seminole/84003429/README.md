---
nrhp_ref: '84003429'
name: Seminole County Courthouse
state: oklahoma
county: seminole
city: Wewoka
address: S. Wewoka St.
gers_id: eeab38fb-47fe-420e-98ee-2216dfd8f172
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.4910419
lat: 35.15806199
eave_height_m: 8.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003429.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003429.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003429
sculpt: sculpt.py
anchor:
  lon: -96.4910419
  lat: 35.15806199
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000dc5c46fb691f58c0c8c4f70f339441402f5ba1fe691f58c0fbb4e5b743944140625f57386e1f58c03d7661b543944140ce9f80376e1f58c07481261d409441408c3a29826e1f58c07481261d4094414062bb7b806e1f58c002ff4a9d369441406e803e366e1f58c097be219e36944140d9c067356e1f58c00a86730d33944140dc5c46fb691f58c0c8c4f70f33944140
  bbox:
  - -96.49112
  - 35.157808
  - -96.490844
  - 35.158317
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003429 — Seminole County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1927 two-story red brick courthouse, stone detailing, six Ionic columns alternating five central window bays supporting stone entablature/frieze inscription, frilled cornice, stone entrance frame, medallions, narrow crosshatched-stone side windows, 1939 WPA south addition, partial attic. Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `eeab38fb-47fe-420e-98ee-2216dfd8f172` v2, score 64.3, dist 0.2 m,
area 1370.8 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 0.2m', "name-sim 0.98 'Seminol County Courthouse'"].
awaiting judge; name-similarity match. Anchor = footprint ring vertex-mean (-96.49104190, 35.15806199), never the NRHP point [-96.49112179499997, 35.15803642800006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 55.4×24.7 m block on footprint PCA axes (u at -90.0°,
   bbox scaled to footprint area), flat roof, 2 storey(s).
2. Openings: 9 front bays, 5 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 8.8 m / total 10.0 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): six Ionic columns thickened, entablature/inscription band + frilled-cornice brackets + medallions + stone entrance frame made readable; red brick darkened. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 84003429 Seminole County Courthouse
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/2/3 = 2.6
Verdict: HELD
Largest discrepancy: six Ionic columns/entablature inscription, frilled cornice, medallions and stone entrance frame on far front barely read; red brick pale, south addition/attic merged into mass
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story courthouse with five central bays and side windows present; name-similarity match score 64.3 identity confident.
Regression/detail check: Windows regular, columns coded front, no spurious dormers/chimney; inscription blank.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3/3 = 2.90
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: six Ionic columns/entablature inscription, frilled cornice, medallions and stone entrance frame on far front barely read; red brick pale, south addition/attic merged into mass
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (six Ionic columns thickened, entablature/inscription band + frilled-cornice brackets + medallions + stone entrance frame made readable; red brick darkened). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
