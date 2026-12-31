---
nrhp_ref: '73000491'
name: Tharp House
state: delaware
county: kent
city: Farmington
address: E of Farmington on U.S. 13
gers_id: 0570f985-0e34-4a89-b881-c38ed415d65a
overture_version: 4
status: held
lon: -75.57591485
lat: 38.8715075
eave_height_m: 6.6
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000491.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000491.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000491
anchor:
  lon: -75.57591485
  lat: 38.8715075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f4812e2bdee452c0ad7d4b4a8b6f434061d4ff83d9e452c07d9d8a0a8b6f4340fc81bc68d9e452c0513a47d38f6f43408e2feb0fdee452c0811a0813906f4340f4812e2bdee452c0ad7d4b4a8b6f4340
  bbox:
  - -75.5760601
  - 38.8714307
  - -75.5757696
  - 38.8715843
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: f90b8faf-38c8-410f-81cb-2cd05c0abb90
  judge_agent: 8d79aab9-92a9-4181-bad0-7c905fbc29dd
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000491 — Tharp House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos pp.1-8 viewed (SE side-front, west side, NE side-front, front-door detail). Sec.7: two-story-and-attic structure with east frontage, composite of three distinct parts; south three-bay back portion (east facade Flemish bond, south gable/west English-garden-wall bond, former center-bay doorway now window); north section frame sheathed in cedar shingle, four-bay facade, entry visually in center of house facade due to close fenestration in northern three bays; rear wing (kitchen outbuilding joined to main body) with added modern core. Photos: white-painted brick/shingle, dark shutters, pedimented columned entry portico, pale shingle roofs, glass sun porch at rear-wing junction, chimneys at gables.

MATCH: Top candidate point-in-footprint, score 90, dist 0, but area 397.4 m2 as a plain 24.6x16.1 m ML rectangle - clearly merged/oversize (main block + rear wing + porches + yard corners). Modelled as east main block (7 bays: south 3 + north 4) with entry portico reaching the east footprint edge, lower rear wing to the west, sun porch south of the junction; rectangle corners left unfilled. Identity confident, footprint fit poor. Anchor unverified.

Identity confidence: confident identity; footprint merged/oversize. Chosen GERS 0570f985-0e34-4a89-b881-c38ed415d65a v4,
score 90.0, dist 0.0 m, area 397.4 m2,
Overture height 4.194980621337891, sources ['Microsoft ML Buildings'], name None,
evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.57604570399997, 38.87149512700006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.57591485, 38.8715075), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.6 m, total 9.9 m. Main eave 6.6/ridge 9.9 m (two-story-and-attic, Photos SE/NE proportions), rear wing eave 5.0/ridge 7.4 m. Overture height 4.19 m is below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 (fix round)
Judge HELD 3.4, largest discrepancy: merged 397.4 m2 ML rectangle, corners unfilled, east main block/portico stretched to rectangle edge. Fix: massing pulled in to photo scale inside the rectangle — main block depth 9.4→7.7 m (u 2.6–10.3), facade 16.4→15.8 m with the regular 7-bay rhythm retained (south 3 brick + north 4 shingle), portico shortened to stop short of the east edge with stouter columns (r 0.15→0.19), rear kitchen wing narrowed/shortened. Related judge deductions addressed: sun porch rebuilt as white-framed glazing (trim base/posts/header around accent glass) instead of a near-black solid box; brick/shingle distinction marked by a junction seam strip plus regular shingle courses on the north section's east face only. Regression check: window regularity and silhouette preserved, no unevidenced complexity; footprint remains merged/oversize (identity confident, fit still limited by the ML rectangle). Render viewed vs Photos pp.1–8 (cache-K2); candidate == rounds/stage-5.gltf verified by cmp.

## Judge reviews

# Judge — 73000491 Tharp House (independent, did not sculpt)

Final scores: 3.5/4.0/3.5/3.5/2.5 = 3.4
Verdict: HELD
Largest discrepancy: 397.4 m2 plain ML rectangle is merged/oversize — model leaves its corners unfilled and stretches the east main block/portico to the rectangle edge, so footprint fit is below the pass bar despite a recognisable house.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: confident (point-in-footprint; 7-bay east frontage = south 3-bay brick + north 4-bay shingle section, entry visually central, lower rear kitchen wing west, sun porch at junction — all as Sec. 7/photos). Openings are the strength: regular 7-bay rhythm, tall sash, dark shutters on the east front, attic gable lights. Pedimented 2-column portico, chimneys and pale roofs read correctly in silhouette. Deductions: south brick vs. north cedar-shingle distinction is lost (single clapboard texture/white palette), sun porch renders as a near-black solid box rather than glazed framing, portico columns are thin, and main-block depth (9.4 m) plus unfilled rectangle corners make the plan read larger/simpler than the composite house photographed. Wall texture is not shown by the flat renderer; materials judged on sculpt.py palette/texture. No opening-regularity regression. Held on footprint fit (<3) and mean (<3.5), not identity.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/4.0/3.5/3.5/2.5 = 3.4
Verdict: HELD
Largest discrepancy: 397.4 m2 merged ML rectangle still does not root the house outline — model sits at photo scale inside it with corners left as yard, so footprint fit remains below the pass bar.
footprintProblem: merged
Justification: Stage-5 fix verified in fresh render + sculpt.py vs Photos pp.1-8: main block pulled in (depth 9.4->7.7 m, facade 15.8 m), portico shortened short of the east rectangle edge with stouter columns, rear kitchen wing narrowed — house proportions now read at photo scale rather than stretched to the rectangle. Sun porch rebuilt as white-framed glazing instead of a near-black solid box; brick/shingle distinction marked by junction seam + regular shingle courses on the north section's east face, though both sections still share a single white palette/texture so materials stay 3.5. Openings remain the strength: regular 7-bay east frontage (south 3 brick + north 4 shingle), entry visually central, dark shutters, attic gable lights, no regularity regression; pedimented portico and gable chimneys correct in silhouette. Identity confident (point-in-footprint, composite form as Sec.7/photos). HELD on footprint fit 2.5 (<3) and mean 3.4 (<3.5), not identity; candidate.gltf == rounds/stage-5.gltf.
