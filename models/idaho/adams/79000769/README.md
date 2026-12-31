---
nrhp_ref: '79000769'
name: Meadows Schoolhouse
state: idaho
county: adams
city: New Meadows
address: ID 55
gers_id: bd2737a0-4fc4-49dc-9e6d-51153bd37c91
overture_version: 4
status: finished
lon: -116.246569
lat: 44.960769625
eave_height_m: 7.2
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000769.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000769.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000769
sculpt: sculpt.py
anchor:
  lon: -116.246569
  lat: 44.960769625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004c70ea03c90f5dc051bb5f05f87a464023f77475c70f5dc02237c30df87a4640f372d87dc70f5dc0f14a92e7fa7a46409a5b21acc60f5dc0c1c6f5effa7a4640831953b0c60f5dc06d382c0dfc7a464040f67af7c70f5dc09dbcc804fc7a4640583849f3c70f5dc062bebc00fb7a46401cec4d0cc90f5dc062bebc00fb7a46404c70ea03c90f5dc051bb5f05f87a4640
  bbox:
  - -116.246646
  - 44.960694
  - -116.246501
  - 44.960817
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000769 — Meadows Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-4.gltf` (= candidate, re-root fix). Stage-5: `rounds/stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story brick school symmetrical box hipped roof, pedimented gable outset entrance pavilion eave returns circular ventilator shingled face, large inset open belfry hipped roof, segmental-arch windows, gabled porch round-arched double doors. Photo from northwest.

## Match decision

Chosen top candidate bd2737a0 (97.3 m2, 11.5 m): compact box directly south of ID 55 (nomination: south of Highway 55, block 15 old Meadows) with NE entrance-pavilion protrusion, matching the symmetrical two-story schoolhouse + outset pavilion + belfry; W/D refit to 11.5x13.6 m. Rejected e2e4f42e (161.9 m2, 38.1 m, north of highway). Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `bd2737a0-4fc4-49dc-9e6d-51153bd37c91` v4, score 28.5, dist 11.5 m, area 97.3 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-116.246569000, 44.960769625), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.5x13.6 m block on footprint axes (u at 0°, front at +v, centre offset OU=-0.35 OV=-1.6 in envelope), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses as documented; lettering not modelled.

Heights eave 7.2 m / total 11.8 m from nomination form and
photo proportion. Palette wall [0.55, 0.28, 0.2, 1], roof [0.45, 0.44, 0.43, 1], accent [0.93, 0.91, 0.86, 1],
texture brick. Gaps: unseen elevations follow documented rhythm; front
orientation inferred from photo caption/address, flagged where assumptive.
Mapillary not used — NPS text/photos sufficient.

## Stage-5 fix (2026-12-30, post-re-root)

Stage-5 fix: symmetrical box with centred outset pavilion (eave returns, circular ventilator, square-headed window over entrance, small square windows flanking pavilion, segmental-arch regular symmetric pairs elsewhere); large open belfry moved to surmount the pavilion with corner posts, rails on all sides and hipped cap; gabled porch with deck/columns/steps. Status remains held pending independent re-judge; pre-re-root JUDGE.md scores not updated here.

## Stage 6 fix (2026-12-30)

Stage 6 fix: Segmental/square dark sash with lintel bands replaces tall pale pointed windows; pavilion projects further with pediment band, eave returns and large dark circular ventilator; porch/belfry retained. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-6.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Judge — 79000769 Meadows Schoolhouse (adams, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-1, plus idaho-matches.json match evidence. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color.

Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: Elongated 23.7 m block with sunken belfry and misplaced pedimented entrance pavilion contradicts the symmetrical box in the photo
footprintProblem: wrong-shape

Photo: two-story brick symmetrical school, hipped roof, pedimented gable entrance pavilion with circular ventilator, large open belfry above, gabled porch, segmental/square windows. Model windows are pointy-arched, long side largely blank, porch/belfry undersized and displaced; assumptive footprint 22.8 m away. Fix: verify footprint, square the massing, raise belfry over entrance pavilion, segmental windows.

## Independent re-judge — stage-5 (2026-12-30, post-re-root)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-5.gltf at four rotations vs nomination Section 7 + Photos PDF (cache-tranche1-1), checked regression/orientation against prior pre-re-root JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass: mean>=3.5, none<3, footprint>=3.
Final scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Box, open belfry and porch restored, but windows are tall pointed pale shapes vs segmental/square sash and pedimented pavilion/circular ventilator not legible
footprintProblem: none

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 4/3.5/4/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Minor: segmental sash, pedimented pavilion, circular ventilator, porch and open belfry all read vs photo; side rhythm slightly regularised
footprintProblem: none
