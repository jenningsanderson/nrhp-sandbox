---
nrhp_ref: '80004530'
name: Fairmont Opera House
state: minnesota
county: martin
city: Fairmont
address: Downtown Plaza and Blue Earth Ave.
gers_id: c78ecac4-878c-42cd-98cb-5a8919780c55
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive 32.9/7.1m'
lon: -94.46189165
lat: 43.65196902
eave_height_m: 9.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004530.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004530.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004530
sculpt: sculpt.py
anchor:
  lon: -94.46189165
  lat: 43.65196902
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a1cf91a68b9d57c076525f9676d345403dee5bad939d57c046a0b07a76d34540615111a7939d57c0315c1d0071d3454065fcfb8c8b9d57c0a37323d170d34540a1cf91a68b9d57c076525f9676d34540
  bbox:
  - -94.4621385
  - 43.6518804
  - -94.4616425
  - 43.6520565
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive 32.9/7.1m'
  sculptor_agent: mn13 3421f5a9
  judge_agent: mn13 judge 3870acae (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004530 — Fairmont Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Fairmont Opera House / Nicholas Theatre: two-story rectangular brick building with hipped roof and Mankato stone trim; front facade three bays, slightly projecting center bay capped by complete pediment with pilaster strips, originally name plate, open second-story balcony with two Ionic columns and recessed double doors over short stairs, altered with lowered pediment, enclosed balcony, sunburst marquee and ticket window; side bays with parapet and modillioned cornice, bricked-in arched/rectangular windows, rusticated stone base; north facade projecting front and rear stage sections. Section 7 read; Photos PDF viewed (front marquee + long north side).

## Match decision

Chosen GERS `c78ecac4-878c-42cd-98cb-5a8919780c55` v2, score 32.9, dist 7.1 m,
area 756.9 m², sources OpenStreetMap, Microsoft ML Buildings, margin 4.2 over next candidate.
Assumptive match: nearest footprint 7.1 m, score 32.9, area 756.9 m2, 40.1x19.5 m elongated auditorium plan at Downtown Plaza/Blue Earth Ave; small 32 m2 neighbour rejected on size. Identity_held flagged (below 34 threshold).
Anchor = footprint ring vertex-mean (-94.46189165, 43.65196902), never the NRHP point
(-94.46210431299994, 43.65182133800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.5×40.0 m frame (u at 90°, front at +v),
   roof/tower massing per nomination/photos as coded in stage 1 of `sculpt.py`.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented
   (stage 3); lettering not modelled.

Heights eave 9.0 m / total 11.6 m. Eave 9.0 m / hip ridge 11.6 m from two-story theatre form and photo proportion.
Gaps/inference are flagged in held_reason and the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — see evidence note
for NPS/SHPO source quality per building.

## Judge reviews

# Judge review — 80004530 Fairmont Opera House

Scores: 3/3/3.5/4/3 = 3.30
Verdict: HELD
Largest discrepancy: a single long hip roof dominates where the photo shows parapeted front/side elevations with modillioned cornice, and the projecting north stage sections are not differentiated
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent judge (not the sculptor), mn13 tranche; nomination Section 7 + Photos PDF from cache-mn13 (substitute/text-only where noted) compared with render of candidate.gltf (stage-3) and sculpt.py specification. Local only; sculpt.py not edited.

Brick two-story auditorium block with projecting centre bay, pediment, marquee canopy/sign face (altered state), pilaster strips, cornice band and rusticated base matches the front photo; side openings are more regular/open than the bricked-in side windows documented. Match is assumptive below threshold (score 32.9), hence unsure-match despite a plausible elongated plan. Regression/detail: stage-3 = candidate; marquee lettering absent as stated, windows regular, no spurious chimneys.
