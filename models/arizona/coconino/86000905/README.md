---
nrhp_ref: '86000905'
name: Coconino County Hospital Complex
state: arizona
county: coconino
city: Flagstaff
address: Ft. Valley Rd.
gers_id: 5088b147-7c96-4ea4-8445-22df7059fa9f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.65531593125
lat: 35.2250239375
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000905.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000905.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000905
sculpt: sculpt.py
anchor:
  lon: -111.65531593125
  lat: 35.2250239375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000bd546cccebe95bc09e34c3fccb9c41408ed36b0eebe95bc02be33a21cf9c41408d74ab8cebe95bc0b8d969b5d19c41404cb32f8febe95bc0238a24d5d29c4140896d9c5ef3e95bc00b4856d9d29c41406bad799ff4e95bc0bf54223fd19c414094b65d0df5e95bc09bda6333d19c4140a0617b77f5e95bc0bf2c488ecf9c4140d14a1064f3e95bc074b515fbcb9c4140c5292966f3e95bc07ad4a93ccb9c4140e9eb9ee1f2e95bc027d64e39cb9c4140604dafdef2e95bc086200725cc9c41401ad533cef0e95bc038279b17cc9c4140de324c12f0e95bc0cf262c96c79c4140c752dad1eee95bc0292a768fc79c41400385306deee95bc0f1f09e03cb9c4140bd546cccebe95bc09e34c3fccb9c4140
  bbox:
  - -111.6556071
  - 35.2248401
  - -111.6549717
  - 35.2251846
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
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

# 86000905 — Coconino County Hospital Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `rounds/stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent re-judge after stage-5 fix; stage-3 judge mean 3.00 (see JUDGE.md).

## Evidence

Text+Photos not digitized. NPS asset: Colonial Revival, significant 1882/1908, six contributing buildings. Secondary (AHS/survey): 1908 Coconino County Hospital for the Indigent, large two-story rough-cut local tufa/malpais stone building, residential Greek Revival format, gable roof, hipped porch roof over midportion of first story on wooden posts with wooden railing, front entry two doors each flanked by paired windows with arched transoms, arched window openings generally, flat-headed second-story front/rear windows, wide veranda. Mapillary distant/trees, not determinative. Modelled: main hospital block only within merged complex footprint.

## Match decision

Chosen GERS `5088b147-7c96-4ea4-8445-22df7059fa9f` v2, score 39.2, dist 0.8 m,
area 1350.7 m², margin 39.2 over next candidate, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.65531593125, 35.2250239375), never the NRHP point (-111.65530367999997, 35.224891541000034).
Identity/held flags: awaiting independent judge; identity_held/complex: 1351m2 footprint merges complex (6 buildings), main block modelled only, footprint_problem merged; NPS text/photos not digitized

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.0×12.5 m main block centred
   (OU,OV)=(7.0,-2.0) in footprint frame, front (+v) azimuth 270°,
   roof form per evidence (cross-gable kept legible where documented).
2. Openings/features: bay rhythm, doors/windows on modelled walls only
   (never bbox), porches attached to modelled front wall.
3. Refinement: documented bands/brackets/chimneys/dormers/signage only;
   no unevidenced chimneys/dormers; lettering not modelled.

5. Fix round (az6-1, stage-5 = candidate): main stone block shrunk 26x13m -> 24x12.5m and centred on anchor within merged 1350.7m2 complex footprint; paired arched windows flanking paired entries with arched transoms, stone foundation, eave brackets; hipped veranda retained attached mid-front. Dark-glass accent, regular panes, panelized walls/gable roofs vs painter shards, attached porches, no detached/black bands or unevidenced chimneys/dormers/signage. Regression vs stage-3: opening regularity/bay rhythm retained or regularised, silhouette features checked against evidence; render-checked stage-3 vs stage-5. Awaiting independent re-judge.

Heights eave 6.8 m / total 10.2 m from documented stories/form
and photo proportion. Wall/roof/accent palette and stone texture from
evidence materials (not generic tan). Gaps/inference flagged in held_reason;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 86000905 (az6-1, separate critical judge, never sculptor)

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: 1350.7 m2 footprint merges the six-building hospital complex; only the main stone block is modelled within it, so footprint fit and placement of that block are unverified
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py. Renderer is tan/texture-blind; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Secondary evidence (NPS not digitized): 2-story tufa/malpais stone block, gable roof, hipped veranda over mid-front, paired arched-transom entries, arched first-story and flat second-story windows — all present in model with stone palette. But five contributing buildings are absent and the veranda/front orientation within the merged footprint cannot be confirmed from distant Mapillary.

Regression/detail check: Opening rhythm regular and matches described arch/flat-head split; no invented dormers/chimneys. Silhouette veranda correct in kind.

## Re-judge after stage-5 fix (az6-1, separate critical judge, never sculptor/fixer)

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: 1350.7 m2 footprint merges the six-building hospital complex; only main stone block modelled and its placement/orientation within merged footprint unverified
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf and rounds/stage-3.gltf renders via pipeline/render_gltf_png.py. Renderer is texture-blind/painter-sharded; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Main block shrunk 26x13->24x12.5 m centred on anchor, paired arched windows/transoms flanking paired entries, stone foundation, eave brackets, hipped mid-front veranda retained; tufa/malpais stone palette and arch/flat-head opening split match secondary evidence. Five contributing buildings absent and NPS evidence not digitized, capping footprint/features.

Regression/detail check: No regression vs stage-3: opening rhythm regular and documented in kind, no invented dormers/chimneys; veranda silhouette correct in kind (far side in fixed render view, verified in sculpt geometry).
