---
nrhp_ref: '82000352'
name: Salmon City Hall and Library
state: idaho
county: lemhi
city: Salmon
address: 200 Main St.
gers_id: aa0130d9-25c7-4c39-a313-ac5328c5607f
overture_version: 2
status: held
lon: -113.89336134
lat: 45.17573584
eave_height_m: 4.6
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000352.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000352.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000352
sculpt: sculpt.py
anchor:
  lon: -113.89336134
  lat: 45.17573584
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000e90c8cbc2c795cc00ba5e5f681964640b23275b22f795cc0330faa1e7a9646400d3f93582d795cc0d4b0845a789646409188df032a795cc08209922d81964640377cc15d2c795cc0e167b7f182964640e90c8cbc2c795cc00ba5e5f681964640
  bbox:
  - -113.8935362
  - 45.1755479
  - -113.8931894
  - 45.1758711
publishable: false
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; identity unverified: candidate in 500 block vs documented 200
  Main ~3 blocks NW; wider-radius rematch owed'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 1.5
  footprint_fit: 1.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; identity unverified: candidate in 500 block vs documented
    200 Main ~3 blocks NW; wider-radius rematch owed'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000352 — Salmon City Hall and Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-4.gltf` (= candidate, re-root fix). Stage-5: `rounds/stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story stone/concrete city hall+library, rectangular two blocks each entrance 3ft up, library transomed double doors flanked plate glass, city hall indented door + plate glass pair, dressed sandstone, stone lintels/sills/coping, basement, thin pilasters beveled tops, tiered keystone cornice. Photo from south-southwest (PDF caption mislabels Gooding; text Salmon 200 Main).

## Match decision

Duplicate resolved by address: top candidate 71dfe25e (point-in) is 516 Main St (78001079), SE in the row; 200 Main St is at the NW end of the commercial row, so the NW-most unclaimed candidate in the corrected set, aa0130d9 (430.3 m2, 21.5 m, NW of 510-514), is taken as the assumptive envelope and the one-story two-block city hall/library modelled within it. FLAG: corrected candidate radius is centred on the clustered NRHP point near 510 Main, so the true 200 Main footprint may lie NW outside this set - identity unverified, awaiting judge/coordinator check. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `aa0130d9-25c7-4c39-a313-ac5328c5607f` v2, score 18.5, dist 21.5 m, area 430.3 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-113.893361340, 45.175735840), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.9x33.8 m block on footprint axes (u at 152°, front at +v, centre offset OU=-1.25 OV=2.6 in envelope), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses as documented; lettering not modelled.

Heights eave 4.6 m / total 5.3 m from nomination form and
photo proportion. Palette wall [0.72, 0.64, 0.55, 1], roof [0.45, 0.44, 0.43, 1], accent [0.85, 0.82, 0.76, 1],
texture ashlar. Gaps: unseen elevations follow documented rhythm; front
orientation inferred from photo caption/address, flagged where assumptive.
Mapillary not used — NPS text/photos sufficient.

## Stage-5 fix (2026-12-30, post-re-root)

Stage-5 fix: two distinct one-storey blocks at compact evidence scale (11 m depth in the 33.8 m envelope; right/city-hall block indented 1.25 m), each entrance raised 0.95 m with steps — library transomed double doors flanked by plate glass, city-hall corner door + plate-glass pair + basement-jail door; thin pilasters, tiered keystone at cornice, stone coping. IDENTITY STILL UNVERIFIED: candidate aa0130d9 sits in the 500 block beside 510-514 Main (Odd Fellows), while 200 Main St is about three blocks NW along Main (300 Main library geocodes ~210 m NW of the candidate); coordinator rematch with a wider NW radius is needed before this anchor can be trusted — model kept in the candidate envelope, not re-rooted to an invented footprint. Status remains held pending independent re-judge; pre-re-root JUDGE.md scores not updated here.

## Stage 6 fix (2026-12-30)

Stage 6 fix: Quality only — identity unverified cap stands (candidate in 500 block, 200 Main ~3 blocks NW; coordinator rematch needed). Deeper pilasters, larger plate glass, added cornice tier, dark side/rear glazing. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-6.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Judge — 82000352 Salmon City Hall and Library (lemhi, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-1, plus idaho-matches.json match evidence. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color.

Scores: 2/2/2/3/1 = 2.0
Verdict: HELD
Largest discrepancy: Merged 527 m2 / 29.8x25.1 m footprint modelled as one huge low slab; the two distinct one-story blocks with raised entrances are lost
footprintProblem: merged

Photo: two stone/concrete blocks, each entrance 3 ft up with steps, plate glass/transomed doors, thin pilasters, tiered keystone cornice, dressed sandstone. Model visible elevations are mostly blank with tiny windows under an oversized roof plane; pilasters/steps only on far side. Fix: split/rematch footprint to the two blocks, model raised entrances, pilasters and plate-glass bays at photo scale.

## Independent re-judge — stage-5 (2026-12-30, post-re-root)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-5.gltf at four rotations vs nomination Section 7 + Photos PDF (cache-tranche1-1), checked regression/orientation against prior pre-re-root JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass: mean>=3.5, none<3, footprint>=3.
Final scores: 3/2/3/3/1 = 2.4
Verdict: HELD
Largest discrepancy: Identity unverified (cap): candidate sits in 500 block beside Odd Fellows while 200 Main is ~3 blocks NW; pilasters/plate-glass front also weak
footprintProblem: unsure-match (identity unverified, coordinator rematch needed)

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3.5/3/3/3.5/1.5 = 2.90
Verdict: HELD
Largest discrepancy: Pilasters, plate glass and twin raised entrances read, but identity unverified: candidate in 500 block vs 200 Main ~3 blocks NW, coordinator rematch needed
footprintProblem: unsure-match
