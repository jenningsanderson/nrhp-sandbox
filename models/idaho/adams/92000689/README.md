---
nrhp_ref: '92000689'
name: Council Ranger Station
state: idaho
county: adams
city: Council
address: Jct. of US 95 and Whiteley Ave.
gers_id: 5c569a44-1ad7-4bf0-9961-3c28a4409035
overture_version: 4
status: finished
lon: -116.4322415
lat: 44.730452
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000689.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000689.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000689
sculpt: sculpt.py
anchor:
  lon: -116.4322415
  lat: 44.730452
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009dbd33daaa1b5dc00bd3f71a825d46409dbd33daaa1b5dc0317903cc7c5d46400f7f4dd6a81b5dc0317903cc7c5d46400f7f4dd6a81b5dc00bd3f71a825d46409dbd33daaa1b5dc00bd3f71a825d4640
  bbox:
  - -116.432303
  - 44.730371
  - -116.43218
  - 44.730533
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000689 — Council Ranger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-4.gltf` (= candidate, re-root fix). Stage-5: `rounds/stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Ranger Station Feature 1 office (five-building complex; matched building only, rest flagged): one-story gable frame shiplap tin roof, concrete basement, exposed eaves, nine 6/6 sash, central brick chimney, gabled front porch four pillars, rear porch, 24x44ft, white green trim. Photo office view west.

## Match decision

Chosen top candidate 5c569a44 (174.2 m2, 0.4 m): west building of the ranger-station complex by US 95/Whiteley Ave; 17.9x9.7 m envelope is porch-inclusive around the documented Feature 1 office core (24x44 ft = 7.3x13.4 m, front+rear porches modelled). Rejected e1fab813 (250.8 m2, 10.3 m, garage-scale), fea8e857 (65.3 m2, 13.8 m, oil-house-scale) and cfd01a54 (127.8 m2, 17.1 m). Features 2-5 not modelled. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `5c569a44-1ad7-4bf0-9961-3c28a4409035` v4, score 39.6, dist 0.4 m, area 174.2 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-116.432241500, 44.730452000), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.9x9.7 m block on footprint axes (u at 90°, front at +v, centre offset OU=0.0 OV=0.0 in envelope), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses as documented; lettering not modelled.

Heights eave 3.4 m / total 5.6 m from nomination form and
photo proportion. Palette wall [0.93, 0.91, 0.86, 1], roof [0.45, 0.44, 0.43, 1], accent [0.25, 0.42, 0.3, 1],
texture clapboard. Gaps: unseen elevations follow documented rhythm; front
orientation inferred from photo caption/address, flagged where assumptive.
Mapillary not used — NPS text/photos sufficient.

## Stage-5 fix (2026-12-30, post-re-root)

Stage-5 fix: documented 24x44 ft (7.3x13.4 m) office core modelled inside the porch-inclusive envelope instead of filling it; white shiplap walls with green only as trim (door, eave band, porch pillars) — sash glass and concrete basement no longer green; proper gabled front porch with deck, beam and four pillars, rear porch, central brick chimney. Status remains held pending independent re-judge; pre-re-root JUDGE.md scores not updated here.

## Judge reviews

# Judge — 92000689 Council Ranger Station (adams, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-1, plus idaho-matches.json match evidence. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color.

Scores: 4/3/3/2/4 = 3.2
Verdict: HELD
Largest discrepancy: Green base band and green X-paned windows contradict white shiplap with green trim; front porch roof is a thin spike/overhang
footprintProblem: none

Photo/Section 7: one-story gable frame office, 24x44 ft, white with green trim, tin roof, central brick chimney, gabled front porch on four pillars, 6/6 sash. Model size identity is strong (102 m2 vs 98 m2 documented) and massing/chimney/porch pillars are right; other complex buildings correctly excluded. Fix: white walls, green only as trim, plain 6/6 sash, proper porch gable.

## Independent re-judge — stage-5 (2026-12-30, post-re-root)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-5.gltf at four rotations vs nomination Section 7 + Photos PDF (cache-tranche1-1), checked regression/orientation against prior pre-re-root JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass: mean>=3.5, none<3, footprint>=3.
Final scores: 4/3/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: X-mullioned sash and porch gable merging into main roof; otherwise documented 24x44 ft white shiplap office, green trim only, four-pillar porch and central chimney read correctly
footprintProblem: none
