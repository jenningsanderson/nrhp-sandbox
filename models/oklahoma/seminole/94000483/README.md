---
nrhp_ref: '94000483'
name: Konawa Armory
state: oklahoma
county: seminole
city: Konawa
address: 625 N. State St.
gers_id: f43a98f3-9fcc-416d-a1c4-29193d1f6f74
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 10.8m score 29.2; awaiting judge'
lon: -96.75175255
lat: 34.96407908
eave_height_m: 7.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000483.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000483.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000483
sculpt: sculpt.py
anchor:
  lon: -96.75175255
  lat: 34.96407908
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000093910e6a1a3058c0ecd56c8a6c7b4140855e7f121f3058c04bdea5796c7b41400ee665031f3058c051ac0958617b41401c19f55a1a3058c08763a769617b414093910e6a1a3058c0ecd56c8a6c7b4140
  bbox:
  - -96.751897
  - 34.963908
  - -96.751609
  - 34.96425
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 10.8m score 29.2; awaiting
    judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000483 — Konawa Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

WPA-era armory, light brick/stone, flat roof with raised central block, buttressed bays, central entry with medallion, regular tall windows (photo; armory MPS text). Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `f43a98f3-9fcc-416d-a1c4-29193d1f6f74` v4, score 29.2, dist 10.8 m,
area 973.8 m², sources Microsoft ML Buildings, evidence ['dist 10.8m'].
identity_held: nearest 10.8m score 29.2; awaiting judge. Anchor = footprint ring vertex-mean (-96.75175255, 34.96407908), never the NRHP point [-96.75149139499996, 34.96405388900007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.5×25.9 m block on footprint PCA axes (u at -89.5°,
   bbox scaled to footprint area), flat roof, 2 storey(s).
2. Openings: 9 front bays, 5 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 7.8 m / total 9.4 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): buttressed bays widened, raised central block stepped up, central medallion enlarged + arched entry made readable; light brick deepened. Identity_held unchanged. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 94000483 Konawa Armory
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: identity_held nearest (score 29.2, 10.8m); buttressed bays, central medallion entry and raised central block barely read
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): WPA armory flat-roof mass with tall regular windows and light brick/stone palette present in form. Identity risk dominates.
Regression/detail check: Tall windows regular, central block present, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: identity_held nearest (score 29.2, 10.8m); buttressed bays, central medallion entry and raised central block barely read
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (buttressed bays widened, raised central block stepped up, central medallion enlarged + arched entry made readable; light brick deepened). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
