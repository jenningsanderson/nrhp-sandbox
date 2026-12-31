---
nrhp_ref: 02000820
name: 1938 Lincoln County Courthouse
state: nevada
county: Lincoln
city: Pioche
address: 1 Main St.
gers_id: df30aded-74d9-47a8-b951-ad0c1012ecff
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.45103781
lat: 37.93706765
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000820.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000820.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000820
sculpt: sculpt.py
anchor:
  lon: -114.45103781
  lat: 37.93706765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000000b20216fde9c5cc02af23515f3f74240ab6a381be19c5cc0a7cb6262f3f742408d3a843be19c5cc020ac10a0f0f74240f3c011eedf9c5cc0f6fe507af0f74240c9586dfedf9c5cc06273c410eff7424084341944da9c5cc04546ac6aeef74240d8ed5811da9c5cc0011764cbf2f74240efcdca51db9c5cc0014576eff2f74240b4113e4adb9c5cc07270e998f3f7424011251065de9c5cc0a783abf2f3f742400b20216fde9c5cc02af23515f3f74240
  bbox:
  - -114.4512471
  - 37.9369634
  - -114.4508098
  - 37.9371322
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 142ff414-a065-4cab-9206-e12418447d98
  judge_agent: 4bdb5fc5-7ae3-437c-8d40-57edfab80816
  fix_agent: d15f8d65-91e0-4461-9faf-9f93106bc7d1
  rejudge_agent: 4c070f52-d1c6-4065-aa40-a82b9e03dbfe
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000820 — 1938 Lincoln County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement; candidate, judged stage).
Status held awaiting independent judge; no quality score claimed.

## Evidence (Section 7 read; nomination photos viewed unless noted)

1938, 2-story concrete Art Deco, 102x48 ft (31.1x14.6 m), flat parapet roof, 1-story end wings (first floor extends beyond second at both ends), white with gray horizontal band, raised integral letters above 2nd-floor front windows, metal casements, spandrels, horizontal grooves. Photo 1: symmetric front, central door, paired windows, date spandrel over door.

Heights: Eave 7.6/parapet 8.4 m: 2-story concrete courthouse, Photo 1 proportions; no Overture height.

## Match decision

cand0 score 90 point-in-footprint, 556 m2; outline stepped (38x17 m uv) vs 31.1x14.6 nomination rectangle - model uses nomination plan centred on footprint axes, front south (-v).
Chosen candidate index 0: score 90.0, dist 0.0 m, area 556.2 m2,
name None, evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-114.45103781, 37.93706765), never the NRHP point [-114.45099427799994, 37.93701090400003].

## Stages

1. Massing: footprint-rooted volumes/roof forms per evidence.
2. Openings/features: doors/windows/bays per Section 7 + photos.
3. Refinement: bands/cornice/signage/steps/chimneys and palette; rendered
   check against nomination photo viewpoint where available.
5. Fix round (HELD 3.00, largest: sparse casements, weak letters/date/band, stepped footprint wider than plan): full casement rhythm (front 4-panel sets, second-floor 3-panel sets, rear/side sets), spandrels over first-floor windows, gray triple groove band, raised-letter band and 1938 date spandrel. Nomination 31.1x14.6 m rectangle kept centred in wider stepped outline (wings/ramp), documented not forced to outline. Regression: symmetric grouped rhythm, no irregular openings. Awaiting independent re-judge.

## Judge reviews

# Judge — 02000820 1938 Lincoln County Courthouse

Independent judge (did not sculpt), Nevada tranche 1-1, 2026-12-30. Evidence: README, Section 7, nomination photos, candidate renders from two opposite corners.

Scores (massing/openings/features/materials/footprint, 0-5): 3.5/2.5/2.5/3.5/3
Final scores: 3.5/2.5/2.5/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: Sparse paired casements; raised letters, date spandrel and gray triple band weak/absent; stepped footprint wider than 102x48 ft plan
footprintProblem: too-big

Regression/detail: No earlier judged round to regress against; stage-3 candidate checked for opening regularity/bay rhythm and silhouette details (belfry/cupola/pediment/marquee/signage/chimneys/dormers as applicable). X-muntin/X-braced panels where present are a detail defect, not evidence-based complexity. Detail findings are in Largest discrepancy and Fixes.

Fixes: Add full front/rear casement rhythm, integral lettering, date spandrel, gray grooved band and spandrels; reconcile stepped/merged outline with nomination rectangle.

## Re-Judge (independent, did not sculpt/judge/fix) — 2026-12-30
Evidence: Section 7, nomination photos, candidate (stage-5) renders from two opposite corners (z-buffer, texture-average wall colour), stage-3 renders for regression.
Re-Judge scores: 3.5/4/3/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Nomination 102x48 ft rectangle centred in wider stepped footprint; raised letters/date spandrel still tick-like, roof slab reads white
footprintProblem: too-big
Regression vs stage-3: full front/rear/side casement groups, spandrels and gray triple band improved; symmetric grouped rhythm retained, no irregular openings.
