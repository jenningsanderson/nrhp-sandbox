---
nrhp_ref: 80000415
name: Merrimack County Bank
state: new-hampshire
county: merrimack
city: Concord
address: 214 N. Main St.
gers_id: df18ad07-81b2-49a5-ac1c-a5cefcd57271
overture_version: 2
status: finished
lon: -71.53842358333334
lat: 43.21174641666667
eave_height_m: 10.0
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000415.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000415.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000415
sculpt: sculpt.py
anchor:
  lon: -71.53842358333334
  lat: 43.21174641666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000009485afaf75e251c0e36e10ad159b4540793c2d3f70e251c088bb7a15199b4540734bab2171e251c0693a3b191c9b45402460747973e251c0c976be9f1a9b45402a0307b474e251c026e318c91e9b45407638ba4a77e251c074b4aa251d9b4540581f0f7d77e251c0bb6070cd1d9b4540ce1b278579e251c0fd8348861c9b4540103fff3d78e251c05f28603b189b45406abe4a3e76e251c04c89247a199b45402fa699ee75e251c0118b1876189b454064e76d6c76e251c0be30992a189b45409485afaf75e251c0e36e10ad159b4540
  bbox:
  - -71.538667
  - 43.211599
  - -71.538101
  - 43.211877
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: c2fc7c91-0eed-4a44-ac20-2f3e8b979c73
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000415 — Merrimack County Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1826 three-storey brick Federal commercial building, 50ft wide x 32ft deep, five bays marked by attenuated blind arches, four-step gables at each end culminating in chimneys, 1921 Ionic portico (paired columns+pilasters, dentilled/modillioned cornice, iron railing), recessed panelled door with leaded ovoid fanlight, heavy white wood cornice front/rear, 6/6 sash with stone lintels/sills on front, granite ashlar foundation, low slate roof, flat-roof rear ell, X tie-rod anchor plates. Photo 1 (front+south end) viewed.

## Match decision

confident: score 90.0, point-in-footprint, dist 0.0m. Footprint 700m2 is merged complex incl rear ell/Rumford plant; bank modelled as documented 15.2x9.8m block at front (SW, +v) segment u -1.8..14.0 of outline, flat rear ell behind within footprint, rest of merged outline not modelled. Chosen GERS `df18ad07-81b2-49a5-ac1c-a5cefcd57271` v2, score 90.0,
dist 0.0 m, area 700 m². Anchor = footprint ring
vertex-mean (-71.53842358333334, 43.21174641666667), never the NRHP point [-71.53838664399996, 43.21161357900007].
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination.
2. Openings/features: bay rhythm, doors, windows, dormers/towers/bays per Section 7/photos.
3. Refinement: cornices/bands, porches, chimneys, steps, documented ornament.

Eave 10.0m/total 12.4m: three tall storeys + low roof/stepped gables from Photo 1; Overture height 8.95m corroborates scale. Unseen elevations follow the documented rhythm; inferences are
flagged in the match decision / height note above.

## Judge reviews

# Judge review — 80000415 Merrimack County Bank
Judge agent: faf2562c-5b61-4729-bcad-e346b41dab20 (separate judge)
Scores: M/O/F/Mat/FP = 4/4/4/4/3 = 3.80
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Reduce end-wall windows to photo bay count and give blind-arch bay strips arched tops; merged-outline remainder remains unmodelled.
footprintProblem: merged
Documented 50x32 ft (15.2x9.8 m) 3-storey brick block modelled at exact dimensions, 5 bays with blind-arch strips, four-step gables culminating in chimneys at both ends: signature silhouette correct.
Ionic portico with paired columns/pilasters, entablature and iron railing, heavy white cornice, granite base and X anchor plates all present.
End walls have 3 windows per floor vs ~2 in photo; blind arches are rectangular strips without arch heads.
Point-in-footprint confident, but 700 m2 outline is merged with rear ell/Rumford plant; bank+flat ell occupy only part of it.
