---
nrhp_ref: '83004169'
name: Bank of Gage
state: oklahoma
county: ellis
city: Gage
address: 18 Main St.
gers_id: 3df0c924-07c4-4898-9491-344ae8374a50
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.75721725
lat: 36.320482925
eave_height_m: 7.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004169.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004169.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004169
sculpt: sculpt.py
anchor:
  lon: -99.75721725
  lat: 36.320482925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a198614873f058c0806a172e06294240c499ba8674f058c0efffe3840929424027c34c3679f058c0e002bffc0429424004c2f3f777f058c0052dc9a601294240a198614873f058c0806a172e06294240
  bbox:
  - -99.7573982
  - 36.3203629
  - -99.7570363
  - 36.320603
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004169 — Bank of Gage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix candidate awaiting independent re-judge.

## Evidence (Section 7 read; photos viewed)

Two-story brick bank+store, flat tar roof, 3 chimneys (1 projecting), machicolated beltcourse/cornice, recessed NE-corner bank entry on single square brick column with 3-pane toplight, east storefront recessed entry flanked by 6x6 display windows + clerestory, 6x8 bank window, upper double/single double-hung rhythm, metal awnings, corner pilasters. Photos viewed.

## Match decision

Chosen GERS `3df0c924-07c4-4898-9491-344ae8374a50` v1, score 90.0, dist 0.0 m,
area 392.8 m², sources OpenStreetMap. score 90.0 point-in-footprint, margin 58.9 over adjacent 460.6m2 row building; footprint 13.2x29.9m smaller than nomination 60x120ft (18.3x36.6m) - identity held, footprint may exclude addition/party-wall strip.
Anchor = footprint ring vertex-mean (-99.75721725, 36.320482925), never the NRHP point (-99.75726487999998, 36.32047587500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.2×29.9 m block on footprint axes (u at -59°), roof/portico/wing massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, awnings/signage forms as documented; lettering/emblems not modelled.

Heights eave 7.6 m / total 8.0 m from nomination form and photo proportion.
Palette WALL [0.42, 0.22, 0.18, 1], ROOF [0.25, 0.24, 0.24, 1], ACCENT [0.16, 0.18, 0.2, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient for form; identity caveats above remain.

Stage 5 fix (judge HELD 2.8, footprint too-small): ground floor rebuilt with genuinely recessed NE-corner bank entry (back wall, return, soffit, square brick corner column, door + 3-pane toplight) and recessed east storefront entry flanked by 6x6ft display windows + clerestory; 6x8ft bank window; east upper rhythm corrected to double/double/single/double/single (+2 inferred south singles); long black awning replaced by thin trim awning over storefront zone only; corner pilasters and machicolation brackets added; chimney heights lowered; walls panelled for render legibility. Footprint 13.2x29.9m vs nomination 60x120ft remains too-small/identity-held - not fixable by sculpting, needs rematch review. Awaiting independent re-judge.
Regression check vs stage-3: no added complexity without nomination/photo evidence; massing, footprint, anchor, heights unchanged.

## Judge reviews

# Judge — 83004169 Bank of Gage (independent, separate from sculptor)
Evidence: nomination Section 7 + photo in cache-ok1-3; candidate render viewed.
Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: footprint 13.2x29.9m/392.8m2 is well under nomination 60x120ft (18.3x36.6m), and the recessed NE-corner bank entry/storefront recess are not actually recessed in the solid block; long metal awning reads as an overlong black slab.
footprintProblem: too-small
Critique: Two-story flat-tar-roof brick massing, beltcourse/cornice bands, square corner column, awnings and 3 chimneys (one projecting) are present and silhouette is broadly right. Openings are regular but simplified: east upper rhythm is seven singles vs documented double/single pattern (two doubles, one single, one double, one single), 6x6 display + clerestory and 6x8 bank window/toplights are only approximated, corner pilasters/machicolation absent. Brick palette plausible. Regression/detail: windows regular (no irregular overlap), no spurious spire/statue/signage; awning extent and chimney heights are the detail errors. Identity/footprint held as flagged; fix needs footprint re-check/rematch before detailing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3.5/3/3/2 = 2.90
Verdict: HELD
Largest discrepancy: footprint 13.2x29.9 m well under nomination 60x120 ft; identity/footprint held, needs rematch review not more detailing
footprintProblem: too-small
Re-judge (separate): stage-5 render vs cached NPS photo/Section 7 (cache-ok1-3). Recessed NE bank entry/storefront, corrected east upper rhythm, thin awning, pilasters/machicolation now present. Regression vs stage-3: windows regular, long black awning removed, no spurious signage.
