---
nrhp_ref: 72000087
name: Sherburne, Henry, House
state: new-hampshire
county: rockingham
city: Portsmouth
address: The Hill (62 Deer St.)
gers_id: 656e0c33-b0cd-4e37-8cda-90cc459b8bfc
overture_version: 2
status: finished
lon: -70.76031041666667
lat: 43.0787316
eave_height_m: 5.9
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000087
sculpt: sculpt.py
anchor:
  lon: -70.76031041666667
  lat: 43.0787316
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000268a3501abb051c001463c7e148a4540925d6919a9b051c0c839fb14118a4540512c5cfba7b051c068cf656a128a4540279309aea8b051c0eaef00aa138a4540ce6449caa7b051c0b4a8f4b8148a4540568ad3ffa8b051c06b949ae2168a4540268a3501abb051c001463c7e148a4540
  bbox:
  - -70.7604373
  - 43.0786463
  - -70.7602411
  - 43.0788234
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000087 — Sherburne, Henry, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Evidence: NPS Text Section 7 + Photos viewed. 1766-70 2-story (2.5 with dormers) wood-frame Georgian, steep hipped roof, 3 front gabled dormers 6/6 sash, heavy block modilion cornice, 5-bay front, scrolled-pediment doorway (last in NH in situ) with fanlight, bay window inserted west end wall, internal chimneys behind ridge, rear ell, clapboard (photo light siding).

## Match decision

MATCH assumptive identity_held: generic NRHP point shared by all Hill houses; REJECTED candidate fbb0de7f 430m2 north across Deer St (wrong identity/size) and 1e08d645 89m2 office square. Chosen 656e0c33 158m2 (from county footprint pool, Whidden tranche candidates) at 62 Deer St geocode 43.07876,-70.76030 inside it, west side of Hill facing Deer/Russell, Overture height 8.76m matches hip total; area includes ell/merged edge, flagged. Chosen GERS `656e0c33-b0cd-4e37-8cda-90cc459b8bfc` v2, score 2.8, dist 37.2 m, area 158.3 m².
Anchor = footprint ring vertex-mean (-70.76031041666667, 43.0787316), never the NRHP point [-70.76089004899995, 43.07896940400008].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination and photo.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, portico/steps/pilasters as documented; lettering not modelled.
5. Fix round addressing judge's largest discrepancy: identity/footprint front strip cannot be resolved in geometry (assumptive match, strip remains unmodeled and flagged); honest detail fix: glazed gabled dormer fronts (were flat roof squares), glazed west bay window, block-modilion brackets, fanlight + broken scrolled pediment replacing pyramid hood, siding lightened to photo tone. Awaiting re-judge.

Eave 5.9/total 9.0m from 2-story+dormer photo proportion; Overture height 8.76m corroborates total. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 72000087 Sherburne, Henry, House
Judge agent: 8d8509b8-1e22-41e1-b76a-0cba05060e6f
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Verify the assumptive identity against the footprint's unmodeled front strip before refining detail
footprintProblem: unsure-match
Steep hipped roof, 5-bay front, 3 front dormers, rear ell and two chimneys behind the ridge match Section 7.
Dormers render as flat roof squares without glazed gabled fronts; west bay window is an unglazed box.
Scrolled pediment doorway is reduced to a pyramid hood; heavy block modilion cornice is a plain band.
Tan clapboard is darker than the photo's light siding; brick chimneys are correct.
Identity rests on a geocode inside the footprint with generic NRHP point (score 2.8); modeled plan ~127 m2 vs 160 m2 footprint leaves area unexplained.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Verify the assumptive Hill-cluster identity against the unmodeled front strip; scrolled pediment discs/boxes crowd the upper center window
footprintProblem: unsure-match
Glazed gabled dormer fronts, glazed west bay window, block-modilion brackets, fanlight and lightened siding fix the prior detail defects; steep hip, 5-bay front and rear ell read correctly.
Improvement vs prior mean 3.00; regression check: dormer/window regularity good, but the scroll-pediment discs are crude complexity overlapping the center window zone.
Geocode-inside-footprint plus height/form convergence support the match, yet the unexplained front strip caps footprint fit at 3.
