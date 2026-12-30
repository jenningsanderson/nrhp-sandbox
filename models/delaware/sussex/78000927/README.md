---
nrhp_ref: '78000927'
name: Burton Hardware Store
state: delaware
county: sussex
city: Seaford
address: High St. and Spring Alley
gers_id: 11bc6d73-c7e6-4f39-8e71-8665144bf81c
overture_version: 2
status: finished
lon: -75.61043502
lat: 38.64144878
eave_height_m: 7.6
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000927.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000927.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000927
anchor:
  lon: -75.61043502
  lat: 38.64144878
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008cc2894311e752c044ba449a1d5243406d16d45c13e752c0ec8e20f01b5243407469b23511e752c0be1c2c52175243409f05a1bc0fe752c0a0450081185243408cc2894311e752c044ba449a1d524340
  bbox:
  - -75.6105568
  - 38.6413367
  - -75.6103355
  - 38.6415284
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 5923ecf2-f79a-4fa2-aba0-1371ed8d0b4f
  judge_agent: 3b75c547-7373-4b4e-a871-49ad33bd945d
  fix_agent: 577ac490-e169-4b79-9b9b-2ebabc4efd81
  rejudge_agent: c851b750-fdb6-4e8c-8062-801fa06c1f27
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000927 — Burton Hardware Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (exterior p.3, interior timbers p.1). Burton Brothers hardware store c.1900, High St + Spring Alley: roughly square two-story frame building, low-pitched roof, facade two identical storefronts facing High Street (east hardware, west ex-theatre/appliance), original plate-glass street level, elaborate pressed-metal cornice imitating cast-iron/wood, three second-story windows on each facade element bracketed with tin trim/urn panels, second pressed-steel cornice over sign above storefronts, pressed sheet-metal imitation rusticated cement blocks on facade and east (Spring Alley) wall, west party wall unembellished.
MATCH: top candidate point-in-footprint score 90, 201 m2, clean rotated rectangle 19.3x12.6 m at frame -65 deg (facade NE long side, alley end SE). Brimming Horn candidate rejected by name/distance. Identity confident by point+form; anchor unverified.

Identity confidence: confident — point-in-footprint, clean rectangle matching two-storefront form. Chosen GERS 11bc6d73-c7e6-4f39-8e71-8665144bf81c v2,
score 90.0, dist 0.0 m, area 201.4 m2,
Overture height 4.4203338623046875, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.61048647499996, 38.641502143000025] (never the anchor).
Anchor = footprint ring vertex-mean (-75.61043502, 38.64144878), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   cornices/buttresses/chimneys/dormers as documented; lettering not modelled.

Heights: eave 7.6 m, total 8.5 m. Facade eave/cornice 7.6 m, low-pitch roof ridge 8.5 m from Photos p.3 proportions (two stories, tall storefront); Overture height 4.42 m is below two-story eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 fix round
Re-framed to the actual footprint polygon (facade u-7.7..11.3 at v4.3, west
end to v-8.25, east/Spring Alley end only to v-4.48, diagonal rear edge)
using a prism on the footprint corners, replacing the overshooting
19.3x12.6 m rectangle. Prominent hip roof replaced with a shallow inset
low-pitched deck (top 8.05 m) behind the parapet cornice. Storefront plate
panes re-spaced (centres c+/-1.85, c+/-3.65, w1.55) so they clear the centre
doors with regular rhythm. Pressed-metal cornice now facade + east wall only
(west party wall/rear plain, per text); urn-panel insets added. East/rear
openings re-registered to the true wall segments. Render checked vs Photo p.3.

## Judge reviews

# Judge — 78000927 Burton Hardware Store (independent, did not sculpt)

Final scores: 3/2.5/3/3.5/2.5 = 2.9
Verdict: HELD
Largest discrepancy: Model is a full 19.3x12.6 m rectangle (243 m2) filling beyond the 201 m2 footprint, whose east end is much shallower — shrink/re-frame to the actual footprint and flatten the hip roof behind the parapet cornice.
footprintProblem: too-big

Identity: confident by point-in-footprint and two-storefront form at High St/Spring Alley; footprint shape, not identity, is the problem.
Massing/roof 3: two-story block with cornice reads as the store, but prominent hip/pyramid roof contradicts text/photo low-pitched roof largely hidden behind the pressed-metal cornice.
Openings/bays 2.5: six upper windows (3 per element) correct, but storefront plate-glass panes overlap the centre doors in each element (pane spans c+/-0.225..1.875 vs door c+/-0.65) — irregular overlapping openings, a regularity regression vs Photo p.3.
Features 3: double cornice, sign band, pilasters and tin-trim panels present; cornice wraps all walls incl. unembellished west party wall/rear, urn panels reduced to plain bars, signage absent (acceptable, lettering not modelled).
Materials/color 3.5: pale ashlar/rusticated-block texture and dark roof fit pressed sheet-metal imitation blocks (render ignores wall texture); trim too uniformly pale.
Footprint fit 2.5: in frame, footprint north/facade edge u-7.7..11.3 at v4.3 but south edge runs v-8.3 (west) to v-4.5 (east); model rectangle v-8.3..4.3 overshoots the SE half by ~42 m2; anchor unverified.

## Re-Judge (independent, stage-5; did not sculpt or fix)
Re-Judge scores: 3.5/3.5/3.5/3.5/4.0 = 3.6
Verdict: PASS
Largest discrepancy: East/rear openings are inferred rhythm and trim is uniformly pale with signage absent; the shallow roof deck reads as a flat dark slab in isometric view though it is hidden behind the cornice from the street (Photo p.3).
footprintProblem: none

Stage-5 fixed the initial largest discrepancy: model is now a prism on the actual footprint corners (facade u-7.7..11.3 at v4.3, west end to v-8.25, east/Spring Alley end only to v-4.48, diagonal rear edge) instead of the overshooting 19.3x12.6 m rectangle, the prominent hip roof is replaced by a shallow inset low-pitched deck (top 8.05 m) behind the parapet cornice, and storefront plate panes are re-spaced (centres c+/-1.85, c+/-3.65) so they clear the centre doors with regular rhythm — no overlapping openings. Pressed-metal cornice now facade + east wall only (west party wall/rear plain per text), urn-panel insets added, sign band present (lettering not modelled, acceptable). Massing/openings/features/materials each 3.5 (two identical storefronts, six upper windows 3 per element, pale ashlar/rusticated-block texture, dark roof), footprint 4.0 (prism follows outline; anchor unverified). No regression or unevidenced complexity. Fresh render of candidate.gltf (= rounds/stage-5.gltf) checked vs Photo p.3.
