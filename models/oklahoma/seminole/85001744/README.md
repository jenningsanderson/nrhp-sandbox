---
nrhp_ref: '85001744'
name: Johnson, J. Coody, Building
state: oklahoma
county: seminole
city: Wewoka
address: 124 N. Wewoka St.
gers_id: 57bacac5-bf3d-41f1-b309-36878af027f6
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; identity_held: rejected nearest 50m2/1.3m-high fragment at
  8.8m; chose 195m2 at 21.7m matching 2-story commercial size; awaiting judge'
lon: -96.4909644
lat: 35.159639
eave_height_m: 7.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001744.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001744.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001744
sculpt: sculpt.py
anchor:
  lon: -96.4909644
  lat: 35.159639
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007ab82e466e1f58c09db6eb4a709441409e32ed516e1f58c0da9255116e9441408e07b6a5691f58c0ec7310cf6d9441406b8df799691f58c0af97a608709441407ab82e466e1f58c09db6eb4a70944140
  bbox:
  - -96.491108
  - 35.159601
  - -96.49082
  - 35.159677
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality
    noted, iteration continues; identity_held: rejected nearest 50m2/1.3m-high fragment
    at 8.8m; chose 195m2 at 21.7m matching 2-story commercial size; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001744 — Johnson, J. Coody, Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Two-story dark brick commercial building; photo: corner storefront with awning and white tile piers, regular upper windows on front and long side, flat parapet. Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `57bacac5-bf3d-41f1-b309-36878af027f6` v4, score 18.3, dist 21.7 m,
area 195.0 m², sources Microsoft ML Buildings, evidence ['dist 21.7m'].
identity_held: rejected nearest 50m2/1.3m-high fragment at 8.8m; chose 195m2 at 21.7m matching 2-story commercial size; awaiting judge. Anchor = footprint ring vertex-mean (-96.49096440, 35.15963900), never the NRHP point [-96.49122149899995, 35.15943570500008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.0×7.5 m block on footprint PCA axes (u at -1.9°,
   bbox scaled to footprint area), flat roof, 2 storey(s).
2. Openings: 3 front bays, 7 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 7.4 m / total 8.2 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): corner awning was at v=W2 (detached ~9m off the 7.5m-deep block); moved onto front with supports; white tile piers + corner entry added; dark brick deepened. Identity_held unchanged. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 85001744 Johnson, J. Coody, Building
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/2/2 = 2.4
Verdict: HELD
Largest discrepancy: identity_held size-chosen at 21.7m after rejecting nearest fragment; corner awning/white tile piers render detached, dark brick pale
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story commercial block with regular upper windows and flat parapet present in form. Identity risk dominates.
Regression/detail check: Upper windows regular, awning present detached, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: identity_held size-chosen at 21.7m after rejecting nearest fragment; corner awning/white tile piers render detached, dark brick pale
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (corner awning was at v=W2 (detached ~9m off the 7.5m-deep block); moved onto front with supports; white tile piers + corner entry added; dark brick deepened). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
