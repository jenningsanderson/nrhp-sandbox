---
nrhp_ref: '84003424'
name: Pottawatomie County Courthouse
state: oklahoma
county: pottawatomie
city: Shawnee
address: 300 N. Broadway
gers_id: 0e0f1bf4-6120-4829-ae93-232c542dc0bf
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.92311288
lat: 35.33080824
eave_height_m: 12.0
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003424.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003424.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003424
sculpt: sculpt.py
anchor:
  lon: -96.92311288
  lat: 35.33080824
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005193cfe1103b58c0e2ba18b95daa414007a4b382153b58c0e2ba18b95daa4140e340fe88153b58c084be4fb05aaa4140fb3db14e153b58c0074147ab5aaa4140ba652c3f153b58c00a6d945055aa41409042a385153b58c093f47a4155aa41406cdfed8b153b58c065202ae851aa41408c0a41b3103b58c00646031d52aa41405193cfe1103b58c0e2ba18b95daa4140
  bbox:
  - -96.9231901
  - 35.3306246
  - -96.9228943
  - 35.3309852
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
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003424 — Pottawatomie County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting judge; identity_held assumptive. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed in cache-ok4-4)

1934 Art Deco Pottawatomie County Courthouse, faced stone blocks, elaborate west front clerestory ornate metal framing, three double doors fluted stone panels, carved grey granite panels, intricate metal tracery, plain frieze raised lettering (band modelled), partial attic/jail story, broad granite stairs to raised doorways, three medallions (Indian head/scales/pioneer). Photo: west front tall central windows, stone piers.

## Match decision

Chosen GERS `0e0f1bf4-6120-4829-ae93-232c542dc0bf` v3, score 27.8, dist 12.2 m,
area 1012.4 m², sources OpenStreetMap, Microsoft ML Buildings. score27.8 dist12.2 area1012.4, 26.9x39.9m, Overture height8.29 not used; assumptive identity_held.
Anchor = footprint ring vertex-mean (-96.92311288, 35.33080824), never the NRHP point
(-96.92276988899994, 35.33095831700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.9×39.9 m block on footprint axes
   (u at 0°, centre offset 6.45,-0.35), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 12.0 m / total 14.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix: clerestory metal tracery mullions, granite panels, medallions, lettering band, broad stairs enlarged. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 84003424 Pottawatomie County Courthouse
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-4 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: assumptive identity_held (score 27.8, 12.2m); elaborate west clerestory metal tracery, granite panels/medallions, lettering and broad stairs on far front not readable
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Art Deco stone courthouse mass with partial attic/jail setback and tall windows present, faced stone palette close. Identity risk dominates.
Regression/detail check: Windows regular tall, attic setback present, no spurious dormers/chimney; lettering band blank.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: assumptive identity_held (score 27.8, 12.2m); elaborate west clerestory metal tracery, granite panels/medallions, lettering and broad stairs on far front not readable
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (clerestory metal tracery mullions, granite panels, medallions, lettering band, broad stairs enlarged). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
