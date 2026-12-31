---
nrhp_ref: 82001675
name: Dow Academy
state: new-hampshire
county: grafton
city: Franconia
address: Dow Ave.
gers_id: 935d9e30-553e-4852-8aed-3f2c2d31d4fa
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (grafton-2): assumptive nearest 8.0m score 32.0
  academy-scale footprint, no name/address in footprint; stepped domes squat/disc-like,
  louver slats cross clock faces, footprint fit 2 (JUDGE stage-6 re-judge)'
lon: -71.747383375
lat: 44.225663374999996
eave_height_m: 8.2
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001675.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001675.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001675
sculpt: sculpt.py
anchor:
  lon: -71.747383375
  lat: 44.225663374999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c43f6ce9d1ef51c0207bbdfbe31c4640c2b7fafbd6ef51c06cb07092e61c46409d09f258d8ef51c0576cdd17e11c4640d531f845d3ef51c076775380de1c4640c43f6ce9d1ef51c0207bbdfbe31c4640
  bbox:
  - -71.7475798
  - 44.2255402
  - -71.747187
  - 44.2257865
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (grafton-2): assumptive nearest 8.0m
    score 32.0 academy-scale footprint, no name/address in footprint; stepped domes
    squat/disc-like, louver slats cross clock faces, footprint fit 2 (JUDGE stage-6
    re-judge)'
  sculptor_agent: 495f6d67-e817-46f5-a782-c7e4816f3e9f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001675 — Dow Academy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

1903 two-story Georgian Revival wood academy on brick basement; symmetrical seven-bay facade, pedimented central bay, recessed arched entrance, Palladian window above, paired Scamozzi Ionic columns, 9/1 sash, corner pilasters, full entablature, side/back seven bays, domed bell towers over side center bays, central domed cupola with lantern, four clocks and columned louvers on octagonal drum. Photo 1 viewed.

## Match decision

Chosen 935d9e30 v2 score32.0 dist8.0m area519.2. Rejected 86e52581 255m2 26.6m behind (former Advent Church scale/position) and distant ML fragments.
Identity: assumptive identity_held: nearest 8.0m, score 32.0, 519m2 26.2x19.6m academy-scale; no name/address in footprint.
Anchor = footprint ring vertex-mean (-71.747383375, 44.225663374999996), never the NRHP point [-71.74764927899997, 44.225691905000076].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 160.6°).
2. Openings/features: bay rhythm, doors, windows, dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, crosses/clocks as documented; lettering not modelled.
5. Stage-5 fix (HELD judge round): side domed towers moved inboard to u=+-12.25 on trim plinths rooted through the eave/roof slope (no longer floating at u=+-13.1 above eave); central cupola given four regular clock discs and columned louver boxes on all four faces plus finials. Identity remains assumptive/held as recorded -- geometry fix only, footprint unchanged. Window bays kept regular (regression check).

6. Stage-6 fix (re-judge after stage 5): side towers and central cupola rebuilt with stepped domed profiles (16-seg tiers) instead of cones; bell-tower arched openings added; cupola clocks given hands and columned louvers given horizontal slats on all four faces. Identity/footprint remains assumptive/held as recorded -- geometry only. Bay rhythm unchanged (regression check).

Heights eave 8.2 m / total 13.8 m from nomination form and photo proportion.
Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 82001675 Dow Academy
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/4/2/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Side domed towers float at the eave edges and identity is assumptive; seat towers on roof and verify footprint.
footprintProblem: unsure-match
Symmetrical seven-bay academy, pedimented center, Palladian/arch entrance and central cupola are recognisable.
Side/back bay counts are regular; paired Ionic columns and pilasters are present.
Central cupola clock/louvers are token discs/boxes; side domed towers at u=+-13.1 start above the eave, floating.
Nearest academy-scale footprint has no name/address convergence; identity held.

## Re-judge after stage 5
Re-judge scores: 3/4/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Assumptive identity/footprint unverified; side towers are cones, not domes, and cupola clocks/louvers remain token.
footprintProblem: unsure-match
Stage-5 seats side towers on plinths through the roof slope and adds four regular clock discs/louver boxes; no floating-tower regression, bay rhythm stays regular.
Improvement over prior 2.8, but identity remains assumptive with no name/address convergence, so footprint fit still fails.

## Re-judge after stage 6
Re-judge scores: 3/4/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Assumptive identity/footprint unverified; louver slats cross the clock faces and stepped domes read squat/disc-like.
footprintProblem: unsure-match
Stage-6 stepped tiers replace cones and add bell openings/clock hands, a silhouette improvement with regular bays preserved.
But render shows horizontal slats striping across all four clocks — added complexity obscuring the feature — offsetting the gain; mean unchanged from prior 3.0, footprint fit still fails.
