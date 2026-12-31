---
nrhp_ref: 85003033
name: Hill--Lassonde House
state: new-hampshire
county: hillsborough
city: Manchester
address: 269 Hanover St.
gers_id: 67f8e696-cadd-4859-bd26-bca1d5a8adea
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (hillsborough-6): assumptive nearest defensible
  footprint dist 10.8m score 29.2 (McHugh Funeral Home candidate rejected), merged
  main+rear wing, footprint fit 3 (JUDGE stage-5 re-judge)'
lon: -71.455615875
lat: 42.990674799999994
eave_height_m: 7.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003033
sculpt: sculpt.py
anchor:
  lon: -71.455615875
  lat: 42.990674799999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006988cf4227dd51c0c1806fe4cb7e454087e6954627dd51c065f5b3fdd07e4540677c5f5c2add51c0e877abf8d07e45407fbe2d582add51c0440367dfcb7e45406988cf4227dd51c0c1806fe4cb7e4540
  bbox:
  - -71.4557105
  - 42.9905967
  - -71.4555213
  - 42.9907529
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (hillsborough-6): assumptive nearest
    defensible footprint dist 10.8m score 29.2 (McHugh Funeral Home candidate rejected),
    merged main+rear wing, footprint fit 3 (JUDGE stage-5 re-judge)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003033 — Hill--Lassonde House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held: assumptive match: nearest defensible footprint 10.8m, McHugh Funeral Home candidate rejected; identity_held. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1850 2.5-story vernacular Italianate wood-frame on cut granite; 3-bay facade, broad central double doorway under portico (2 square chamfered/fluted columns + antae, low concave Mansard portico roof, bracketed entablature), tall 2/2 windows with louvered blinds and cap mouldings; end elevations 2 windows/floor + rectangular attic window; deep bracketed eaves; asphalt gable roof, 2 chimneys near ridge behind central bay; rear shed extension intersected by 40ft gable wing, west 1-story porch with balustrade, 2-story bay c.1900. Photo 1 (north+west) viewed.

## Match decision

Chosen 67f8e696 260.6m2 dist10.8m score29.2, rectangular 15.3x17.2m merging main block+rear wing, nearest defensible <=25m. REJECTED 63607718 660.3m2 dist12.5m named McHugh Funeral Home (wrong identity/size); rejected 1bf0eb3d 433m2 29.1m. Assumptive, identity_held. Identity: assumptive. Score 29.2, dist 10.8 m,
area 260.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.455615875, 42.990674799999994), never the NRHP point
(-71.45545522299994, 42.99083764100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted volumes and roof/tower forms per nomination (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/dormers/steps as documented; lettering not modelled.

5. Stage-5 fix (judge 3.0, largest: main block too wide, missing 2-story bay, dark foundation/chimneys): main block narrowed 15.2->11.6 m to true 3-bay width inside merged footprint, c.1900 two-story west bay added, accent changed to cut granite for foundation/chimneys (windows dark), louvered blinds, stepped concave-Mansard portico tiers. Identity remains assumptive/held.

Heights eave 7.4 m / total 9.8 m. Eave 7.4m/total 9.8m (chimneys 10.6m) from 2.5-story form + photo proportion; no Overture height used.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85003033 Hill--Lassonde House
Judge agent: 9a88571b-4fcf-400b-b18a-a0aa1f555398
Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Narrow the 15.2 m main block to true 3-bay width and add the c.1900 two-story bay; use granite (not dark accent) for foundation and chimneys.
footprintProblem: unsure-match

Three-bay facade, central double door under columned portico, tall windows, bracketed eaves, rear gable wing and two ridge chimneys follow Section 7/photo.
Main block is too wide for a 3-bay house because the merged 260.6 m2 footprint was filled, stretching bay spacing; portico roof is a plain hip, not low concave Mansard.
Two-story bay and louvered blinds/cap mouldings missing; dark accent foundation/chimneys contradict cut granite and brick.
Identity assumptive (10.8 m, score 29.2, funeral-home candidate rejected), so footprint fit capped at 3.

## Re-judge after stage 5
Re-judge scores: 4/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Verify assumptive identity; confirm chimney material (modelled cut granite) against the nomination/photo.
footprintProblem: unsure-match
Improvement vs prior 3.0: main block narrowed 15.2->11.6 m to true 3-bay width, c.1900 two-story west bay added, granite foundation/chimneys replace dark accent, louvered blinds and stepped concave-Mansard portico tiers added.
Regression check vs stage 3: tall-window regularity preserved, no invented complexity; stepped Mansard tiers are boxy and granite chimneys are a material assumption to verify.
Assumptive 10.8 m match caps footprint fit at 3; mean below bar, HELD.
