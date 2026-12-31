---
nrhp_ref: '85000148'
name: Crosby and Hill Building
state: delaware
county: new_castle
city: Wilmington
address: 605 N. Market St.
gers_id: edf367fb-ae9b-430e-bbb6-c17d36aaefe9
overture_version: 1
status: held
lon: -75.5503389
lat: 39.7422177
eave_height_m: 15.0
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000148
anchor:
  lon: -75.5503389
  lat: 39.7422177
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f4588eeb3ae352c04750a15f00df434013c3c4d537e352c07ecbf7e7fdde4340c642be9536e352c0e1b20a9b01df4340a7d887ab39e352c0ab37b41204df4340f4588eeb3ae352c04750a15f00df4340
  bbox:
  - -75.5504712
  - 39.7421236
  - -75.5502066
  - 39.7423118
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000148 — Crosby and Hill Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

c.1859, facade 1920, storefront 1959: four-story three-bay commercial building, rectangular plan, bearing-wall brick; Market facade corrugated metal over first-floor posts/foundation/sign, large plate-glass display windows either side of entrance; above, tan brick with brown brick panels and tan piers with corbelled finial bases + pyramidal concrete caps; floors 2-3 three sets of triple windows with transoms, floor 4 three sets multi-pane factory windows; flat roof with parapet; Shipley facade three stories red brick, 2/2 windows, segmental lintels floor 3 (Photo 8). Parcel 117.6 x 45.6 ft.

## Match decision

Top candidate exact name, score 48.9, dist 16.1 m, 258.5 m2, floors 4; footprint 18.4x14.2 m is the Market St block only - rear three-story wing/Shipley depth not in footprint, flagged. Chosen GERS edf367fb-ae9b-430e-bbb6-c17d36aaefe9 v1, score 48.9,
dist 16.1 m, area 258.5 m2, Overture name "Crosby and Hill Building",
height None, evidence ['dist 16.1m', "name-sim 1.00 'Crosby and Hill Building'"]. NRHP point [-75.55005006499994, 39.742314442000065]
(never the anchor). Anchor = footprint ring vertex-mean (-75.5503389, 39.7422177), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands and
   documented features; lettering/relief not modelled.

Heights: eave 15.0 m, total 15.6 m. Four stories: eave/parapet 15.0 m, total 15.6 m with parapet finials, from Photo 8 proportions; Overture floors=4 corroborates, no height given.
Uncertainties: Facade width in footprint (18.4 m) exceeds parcel frontage 45.6 ft (13.9 m) - footprint may include neighbour bay; modelled to footprint with three documented bays. Rear wing omitted (outside footprint).

## Stage-5 fix (NF27)

Market frontage trimmed 18.4 m to documented parcel frontage 45.6 ft = 13.9 m (centred on footprint centre; excess-bay side unknown), 3 bays/piers/storefront rescaled, party-wall windows removed, sign band front-only. Added rear three-storey wing (eave 11.2 m, flat roof/cornice, Shipley 2/2 windows with segmental-arch top floor) extending total depth to parcel 117.6 ft = 35.8 m. FLAGGED: wing lies beyond the Overture footprint (Market block only); anchor unchanged (footprint vertex-mean, unverified). candidate.gltf = rounds/stage-5.gltf (cmp verified); render checked (long rear wing + Shipley end, blank party walls).

## Judge reviews

# Judge — 85000148 Crosby and Hill Building (separate critical judge NJ25, did not sculpt)

Final scores: 3.0/3.0/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Footprint/model is only the Market St block: 18.4 m wide (parcel frontage 45.6 ft / 13.9 m) and 14.2 m deep, omitting the rear three-story wing and Shipley St depth, so it reads as a cube.
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Materials judged on sculpt WALL palette/texture (renderer ignores wall texture and shows beige).

Justification: Massing/roof: four-story flat-roof parapet block correct in height, wrong narrow-deep proportions. Openings/bays: Market storefront, triple windows with transoms and factory top floor present in code, but invented windows pierce both party walls and the sign band wraps the sides. Features: tan piers, pyramidal caps, parapet and brown panel bands present. Materials/color: tan brick palette/texture right; brown panels reduced to thin bands and corrugated sign band reads pale trim. Footprint fit: exact-name footprint but frontage includes excess width and rear wing is outside it.

Identity: Correct building front block; rear/Shipley portion missing from footprint.

## Re-judge NR20 (separate judge, did not sculpt/fix; stage-5 candidate rendered, cmp candidate=stage-5)
Re-judge scores: 3.5/3.5/3.5/3.0/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Rear three-storey wing to Shipley St lies wholly beyond the Overture footprint (Market block only), so the now-correct parcel-depth model does not root in its footprint.
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Justification: Stage-5 fix verified in render/code, no regression: frontage trimmed 18.4->13.9 m documented parcel width, party-wall windows removed, sign band front-only, rear 3-storey wing added to 35.8 m parcel depth with Shipley 2/2 windows and segmental-arch top floor — massing 3.0->3.5, openings/features 3.5 (Market storefront, triple windows+transoms floors 2-3, factory floor 4, tan piers/pyramidal caps/parapet). Materials on palette: WALL [0.72,0.62,0.48] tan brick texture right for Market facade, but same tan palette covers the documented red-brick Shipley/rear wing, brown panels are thin accent bands and corrugated sign band reads pale trim — 3.0. Footprint fit unchanged 2.5: footprint too-small (front block only, excess-bay side unknown, centred trim assumed, anchor unverified); below pass gate.
Identity: Correct Crosby and Hill Building, now full Market-to-Shipley depth; footprint, not identity, is the hold.
