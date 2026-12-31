---
nrhp_ref: '82000238'
name: Rossi, Mrs. A. F., House
state: idaho
county: ada
city: Boise
address: 1711 Boise Ave.
gers_id: 2de932d2-3af5-4766-a5f8-4ee0ffc5167d
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.20300475
lat: 43.59649
eave_height_m: 3.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000238.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000238.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000238
sculpt: sculpt.py
anchor:
  lon: -116.20300475
  lat: 43.59649
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000047c66af3ff0c5dc0f609a01859cc4540787e5182fe0c5dc0df15c1ff56cc45402672c119fc0c5dc0255af2785acc4540de770c8ffd0c5dc03c4ed1915ccc454047c66af3ff0c5dc0f609a01859cc4540
  bbox:
  - -116.203122
  - 43.596405
  - -116.202887
  - 43.596575
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000238 — Rossi, Mrs. A. F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical; no stage-4).
Status held: stage-5 fix built, awaiting independent re-judge. Stage-3 judge scores in JUDGE.md; no stage-5 score claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"single-story frame colonial style cottage" "roof is hipped in sections" main block front-to-back ridge, parlor "deeply outset in the center of the front elevation", open front porch left front on squared Doric columns, beveled dining bay left side. Photo view from northeast.

## Match decision

Point-in 2de932d2 v3 score90 dist0 area167m2 16.7x10.1m; 87dfeb7f/94544367 neighbours rejected.
Anchor = footprint ring vertex-mean (-116.20300475, 43.59649), never the NRHP point
(-116.20298488399999, 43.59645993400005).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 45° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 3.4 m / total 6.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.86, 0.82, 0.72, 1], roof [0.45, 0.42, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Rear inset porch simplified; hip sections approximated as stepped hips.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 3.40 HELD, footprint none): sectional hips separated by height and trim eave bands (main/parlor/porch); beveled dining bay deepened to 0.85 m with its own window by insetting the main block; squared Doric porch posts and entablature. Candidate = stage-5; awaiting independent re-judge, no new score claimed.

## Judge reviews

# Judge — 82000238 Rossi, Mrs. A. F., House (stage-3)
Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Roof hipped in sections over main block, outset parlor and porch reads as one merged hip; porch/bay detail is thin.
footprintProblem: none
Evidence: NPS/photo: single-story shiplap colonial cottage, main front-to-back hip ridge, parlor deeply outset centre-front under secondary hip, open porch left-front on squared Doric columns, beveled dining bay left. Render: long low clapboard mass, outset parlor pair, porch columns and footprint 167 m2 fit are credible, but sectional hips, gable lights and bay are barely legible. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/3/2/4/4 = 3.20
Verdict: HELD
Largest discrepancy: Deeply outset centre parlor, beveled dining bay and stepped hip roof sections merge into one long low hip
footprintProblem: none
Candidate verified byte-identical to rounds/stage-5.gltf and rendered z-buffered with wall texture (mean [0.80,0.77,0.67]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Single-story low cottage proportions, cream shiplap texture, regular sash rhythm and the open front porch on squared columns are readable. The porch is diminutive under the eave, gable lights and hip knobs are missing, and the elaborated-rectangle plan is not expressed, capping features at 2.

## Final re-judge (stage-6)
Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Cream outset parlor and dining bay are plain panels against the documented all-over corner-framed shiplap, and the porch remains diminutive under its sectional hip
footprintProblem: none
Candidate verified byte-identical to rounds/stage-6.gltf (sha256 39190fab...) and rendered z-buffered with wall texture (mean [0.80,0.77,0.67]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Stage-6 two-material split verified: deeply outset centre parlor and beveled dining bay now read as the cream secondary material (trim [0.88,0.83,0.72]) against the shiplap-textured main block, the porch is recessed behind the parlor plane on enlarged squared Doric posts with entablature, and the sectional hips step main > parlor > porch with token gable lights and metal hip knobs, expressing the elaborated-rectangle plan. The cream split is not a documented material change (siding is shiplap throughout), openings are plain dark slabs, and gable lights/knobs are token, capping openings, features and materials at 3. Mean below the 3.5 pass threshold; ships held with quality noted.
