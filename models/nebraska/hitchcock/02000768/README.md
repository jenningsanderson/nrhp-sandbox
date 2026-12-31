---
nrhp_ref: 02000768
name: Weyl Service Station
state: nebraska
county: hitchcock
city: Trenton
address: 124 E. D St.
gers_id: e96556ec-7a79-46da-b440-dce536b0f97e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; low-margin/reassigned match, see README
lon: -101.0118902
lat: 40.17584168
eave_height_m: 3.2
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000768.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000768.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000768
sculpt: sculpt.py
anchor:
  lon: -101.0118902
  lat: 40.17584168
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bb9d7de5c14059c0f9a985ed821644407e37ddb2c34059c046a3f1fa821644409074bcb8c34059c0595cd20781164440ccda5cebc14059c0a0223dfb80164440bb9d7de5c14059c0f9a985ed82164440
  bbox:
  - -101.0119459
  - 40.1758112
  - -101.0118345
  - 40.1758722
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; low-margin/reassigned match, see README
  sculptor_agent: a4c4f479-d114-4831-94ff-11531fc3cd57
  judge_agent: 83dfc71f-0236-4fa3-b4ce-aeb8d8f1d7e1
  fix_agent: c897f948-edaa-41f5-9711-25568de17a12
  rejudge_agent: 40be9ec9-1ef6-4ac0-89da-0276ee954ed3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000768 — Weyl Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: judge HELD (see JUDGE.md); stage-5 fix applied, awaiting re-judge.

5. Fix round: Judge HELD 3/3/4/3/2=3.0, largest discrepancy: footprint identity/diagonal siting unverified (identity_held stands; model remains rooted in axis-aligned ML footprint). Stage-5 geometry fixes: windows/door now dark glass (accent was red), pumps dark, rear addition remodelled as a narrower flat-roof wing (gable roof now over main block+canopy only), sign board given supports, ridge chimney retained.

## Evidence (Section 7 read; Photos PDF viewed)

1921 house-with-canopy filling station, sited diagonally (footprint ML axis-aligned), stucco main block, gable roof exposed rafters/overhanging eaves asphalt shingles, brick chimney on ridgeline, canopy on pillars with pumps beneath, centred front door flanked by double-hung windows, three-bay windows on secondary facades, rear flat-roof stucco addition, corrugated-tin shed addition NW (separate footprint west). Photo 1 viewed: gable canopy front, sign above, two pumps.

## Match decision

Rejected b82a52ad 342.4m2 long commercial block SW and 59a486a6 230m2 west block (too large for small station). Chosen e96556ec score20.0 dist20.0m area61.9 9.5x6.7m north; adjacent f87afae6 43.7m2 west read as shed addition, not sculpted. identity_held.
Chosen GERS `e96556ec-7a79-46da-b440-dce536b0f97e` v4, score 20.0, dist 20.0 m,
area 61.9 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-101.01189020, 40.17584168), never the NRHP point
(-101.01177581499996, 40.17563727900006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.5×6.7 m frame (u east, v north), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, dormers/chimneys/porch/signage as documented; lettering not modelled.

Heights eave 3.2 m / total 5.0 m from nomination form, story count and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.9, 0.87, 0.8, 1], ROOF [0.32, 0.3, 0.29, 1],
ACCENT [0.16, 0.2, 0.24, 1] (dark glass, stage-5), texture stucco, from evidence/photo tones.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, for 09000904, photos embedded in the Text PDF; Photos PDF not digitized).

## Judge reviews

# Judge — 02000768 Weyl Service Station (independent judge ne1-1, did not sculpt)

Scores: 3/3/4/3/2 = 3.0
Verdict: HELD
Largest discrepancy: footprint identity and siting are unverified — the chosen axis-aligned 9.5x6.7 m footprint scored 20.0 at 20.0 m, while the station is documented as sited diagonally, so orientation on the map is wrong even if the building is right.
footprintProblem: unsure-match

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Evidence compared: nomination Section 7 (house-with-canopy filling station, stucco, gable roof with overhanging eaves, brick chimney on the ridgeline, pumps under the canopy, centred front door flanked by windows, three-bay secondary facades, rear flat-roof addition, diagonal siting) and Photos PDF Photo 1 (main facade looking southwest) from cache-ne1-1, against a fresh render of candidate.gltf. Materials scored from palette/texture (pale stucco, dark asphalt shingle); render wall tint is a texture-default artifact, but the red accent genuinely colours windows and pumps.

Critique: The type reads clearly: gable roof carried over main block and canopy, canopy pillars and beam, two pumps, blank gable sign board, centred door flanked by windows, three-bay sides, ridge chimney, rafter-tail brackets. Deductions: windows and pumps are red accent blocks (windows should be dark glass; the X-braced render look is wrong), the rear addition is a solid block filling the west end rather than a flat-roofed rear wing, the canopy arch/opening in the photo is squared off, and the sign lettering is absent (acceptable, but the board floats). Identity_held: larger commercial blocks were plausibly rejected and the west shed footprint excluded, but score/distance and the lost diagonal siting keep footprint fit below the bar.

Regression/detail check: bay rhythm regular; pumps/sign/chimney are correct documented silhouette details, none invented; red window colour is a materials regression to fix, not added complexity.
Fix direction: dark glass windows, verify identity/orientation, model the rear addition as a flat-roof wing.

## Re-judge (independent, did not sculpt/fix; stage-5)

Final scores: 3/3/4/4/2 = 3.2
Verdict: HELD
Largest discrepancy: footprint identity/siting still unverified — axis-aligned footprint scored 20.0 at 20.0 m while the station is documented sited diagonally, so map orientation is wrong even if building is right; canopy arch remains squared off vs Photo 1.
footprintProblem: unsure-match

Regression/detail check vs stage-3: windows/door/pumps now dark (red-accent regression fixed), rear addition is a narrower flat-roof wing, sign board supported, ridge chimney/pumps retained as documented silhouette details; bay rhythm regular, lettering not invented. No added unevidenced complexity; footprint/orientation keeps it HELD.
