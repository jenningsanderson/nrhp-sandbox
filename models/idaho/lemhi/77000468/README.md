---
nrhp_ref: '77000468'
name: Myers, Socrates A., House
state: idaho
county: lemhi
city: Salmon
address: 300 Hall St.
gers_id: e6fc1787-bd95-4337-8536-ab720a519fb8
overture_version: 2
status: held
lon: -113.893979962
lat: 45.178856675
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000468.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000468.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000468
sculpt: sculpt.py
anchor:
  lon: -113.893979962
  lat: 45.178856675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c1406bd935795cc09164b1a8e39646403e65ebcf34795cc0c50fdfd3e6964640c03dcf9f36795cc01279dc01e8964640a83d80a037795cc0e400b0f0e4964640fbc5111038795cc0791cab39e59646407e2e64bf38795cc0f7e7a221e3964640eaa2d75537795cc0989dea35e296464037b6e8ae36795cc0149ff133e4964640c1406bd935795cc09164b1a8e3964640
  bbox:
  - -113.8940886
  - 45.1787784
  - -113.8938484
  - 45.1789553
publishable: false
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000468 — Myers, Socrates A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-4.gltf` (= candidate, re-root fix). Stage-5: `rounds/stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story brick-veneer farmhouse, handmade brick, steep gabled roof, curving veranda surrounding facade/side, segmental arches first story, ornamented gables, 1937 wood rear dairy addition. Photo front from southwest, cross-gable, wraparound porch slender columns.

## Match decision

Chosen e6fc1787: irregular 168.5 m2 outline (19.3x11.8 m) 33.9 m from NRHP point is the only candidate sized/shaped for the two-story farmhouse + curving veranda + rear dairy addition; top candidates e3056ec7 (20.8 m2 shed, 15.3 m), 2a3640ec (97.7 m2, 20.5 m) and 76af0b49 (69.8 m2, 24.4 m) are too small for the documented house, and 4db354fc (662.2 m2, 36.7 m) is an oversize merged/commercial outline to the south. Front SW (+v), veranda/rear-addition massing kept, W/D refit to outline. Assumptive flagged. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `e6fc1787-bd95-4337-8536-ab720a519fb8` v2, score 6.1, dist 33.9 m, area 168.5 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-113.893979962, 45.178856675), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.8x19.2 m block on footprint axes (u at 155°, front at +v, centre offset OU=-0.5 OV=-1.0 in envelope), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses as documented; lettering not modelled.

Heights eave 6.2 m / total 9.0 m from nomination form and
photo proportion. Palette wall [0.55, 0.28, 0.2, 1], roof [0.45, 0.44, 0.43, 1], accent [0.85, 0.82, 0.76, 1],
texture brick. Gaps: unseen elevations follow documented rhythm; front
orientation inferred from photo caption/address, flagged where assumptive.
Mapillary not used — NPS text/photos sufficient.

## Stage-5 fix (2026-12-30, post-re-root)

Stage-5 fix: compact 9.4x10.2 m cross-gabled house (projecting front bay, ornamented gable bands) replacing the elongated block; curving segmented-arc veranda with slender columns wrapping facade/side; segmental-arch first-storey and regular second-storey openings seated on actual wall planes; smaller wood rear dairy addition. Openings offset outward from model centre. Status remains held pending independent re-judge; pre-re-root JUDGE.md scores not updated here.

## Stage 6 fix (2026-12-30)

Stage 6 fix: Twin projecting front gables with ornament bands, gablet windows and finials (second gable restored); recessed centre entry; four-bay segmental sides; dark glazing throughout (no pale X-mullions). Unsure-match cap stands (33.9 m assumptive outline). Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-6.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Judge — 77000468 Myers, Socrates A., House (lemhi, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-1, plus idaho-matches.json match evidence. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color.

Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: Elongated 25.5 m-deep envelope loses the compact cross-gabled farmhouse silhouette; curving wraparound veranda is a straight slab and front openings float/sparse at the end
footprintProblem: too-big

Photo: compact two-story brick house, twin steep front gables, curved veranda with slender columns, segmental first-story arches. Model: single dominant gable over a long block, small cross-gable, sparse star-mullioned windows, porch columns present but no curve/ornamented gables. Match assumptive (24.2 m, 281 m2 envelope incl. veranda/addition); rejected 128 m2 candidate may be closer to house proper. Fix: rematch/shrink to house+veranda plan, restore cross-gables and curved veranda, regular segmental openings.

## Independent re-judge — stage-5 (2026-12-30, post-re-root)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-5.gltf at four rotations vs nomination Section 7 + Photos PDF (cache-tranche1-1), checked regression/orientation against prior pre-re-root JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass: mean>=3.5, none<3, footprint>=3.
Final scores: 4/3/4/3/3 = 3.4
Verdict: HELD
Largest discrepancy: Curving veranda and compact cross-gable now read, but second front gable/ornament is weak and side openings are sparse X-mullioned slots
footprintProblem: unsure-match (33.9 m assumptive outline, sized for house+veranda+addition)

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Twin front gables, curved veranda and segmental sides now read, but main roof mass is heavy, rear dairy addition blank, and assumptive 33.9 m outline identity cap stands
footprintProblem: unsure-match
