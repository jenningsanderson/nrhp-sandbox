---
nrhp_ref: '78001080'
name: Salmon Odd Fellows Hall
state: idaho
county: lemhi
city: Salmon
address: 510--514 Main St.
gers_id: 61f885d1-7a58-4a2d-83dd-b723cbce701d
overture_version: 2
status: held
lon: -113.89319796
lat: 45.17568904
eave_height_m: 7.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001080
sculpt: sculpt.py
anchor:
  lon: -113.89319796
  lat: 45.17568904
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000009188df032a795cc08209922d819646400d3f93582d795cc0d4b0845a78964640d80693872a795cc06abe4a3e769646404be5ed0827795cc06b9fe9807f9646407f1deed929795cc0d591239d819646409188df032a795cc08209922d81964640
  bbox:
  - -113.8933927
  - 45.1754835
  - -113.8930075
  - 45.1758305
publishable: false
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001080 — Salmon Odd Fellows Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-4.gltf` (= candidate, re-root fix). Stage-5: `rounds/stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story buff brick hall terra cotta details, pilasters demarcate three store bays, round-arched entry fanlight, lodge second floor, each bay three sash with transoms capped piers, terra cotta bands, smaller keystone windows incl oval stained glass, modest cornice. Photo front from west.

## Match decision

Chosen top candidate 61f885d1 (540.5 m2, 0.9 m): NW of 71dfe25e in the Main St row, consistent with 510-514 Main St NW of 516; 15.4 m SW front fits the three-bay buff-brick facade, 35.4 m depth is the lodge-hall lot depth. Distinct from 78001079's 71dfe25e (duplicate-GERS resolved). Rejected aa0130d9 (430.3 m2, 21.5 m, next NW building). Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `61f885d1-7a58-4a2d-83dd-b723cbce701d` v2, score 39.1, dist 0.9 m, area 540.5 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-113.893197960, 45.175689040), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.4x35.4 m block on footprint axes (u at 152°, front at +v, centre offset OU=-1.5 OV=3.2 in envelope), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses as documented; lettering not modelled.

Heights eave 7.4 m / total 8.2 m from nomination form and
photo proportion. Palette wall [0.78, 0.66, 0.5, 1], roof [0.45, 0.44, 0.43, 1], accent [0.85, 0.82, 0.76, 1],
texture brick. Gaps: unseen elevations follow documented rhythm; front
orientation inferred from photo caption/address, flagged where assumptive.
Mapillary not used — NPS text/photos sufficient.

## Stage-5 fix (2026-12-30, post-re-root)

Stage-5 fix: three pilaster-demarcated bays with regular 3-sash groups + transoms (oval stained-glass window replacing centre sash), smaller keystone windows between bays, round-arched entry with fanlight disc, regular storefronts, terra-cotta bands, denticulated cornice and flat parapet cap; party-wall sides reduced to sparse regular rear windows. Status remains held pending independent re-judge; pre-re-root JUDGE.md scores not updated here.

## Stage 6 fix (2026-12-30)

Stage 6 fix: Historic hall at evidence depth (19.7 m) in front of merged lot envelope, rear demoted to lower addition; parapet + inset hip replaces flat slab; enlarged oval, fanlight and storefronts; deeper pilasters; party sides articulated; dark glazing. Merged cap stands. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-6.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Judge — 78001080 Salmon Odd Fellows Hall (lemhi, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-1, plus idaho-matches.json match evidence. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color.

Scores: 3/2/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: Identity/footprint unproven after duplicate-GERS rejection: chosen 28.1 m-long assumptive footprint leaves a blank third bay and may be too long for the three-bay buff-brick facade
footprintProblem: unsure-match

Photo: three pilaster-demarcated bays, each three sash with transoms, round-arched fanlight entry, oval stained-glass window, terra-cotta bands. Model front has grouped windows/pilasters but one oversized square storefront, no legible oval/fanlight, long blank end. Chosen GERS is 25.0 m away after rejecting 78001079's point-in footprint. Fix: verify 510-514 Main footprint/address order before detailing; restore oval, fanlight, regular 3-per-bay rhythm.

## Independent re-judge — stage-5 (2026-12-30, post-re-root)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-5.gltf at four rotations vs nomination Section 7 + Photos PDF (cache-tranche1-1), checked regression/orientation against prior pre-re-root JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass: mean>=3.5, none<3, footprint>=3.
Final scores: 2/2/2/3/3 = 2.4
Verdict: HELD
Largest discrepancy: Three-bay pilaster facade is compressed onto the narrow end; long blank party sides and flat roof slab dominate, oval/fanlight barely legible
footprintProblem: merged (35.4 m lodge-hall lot depth modelled as building depth)

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Pilaster front, oval and storefronts improved, but merged lot-depth mass and roof slabs dominate the three-bay buff-brick facade
footprintProblem: merged
