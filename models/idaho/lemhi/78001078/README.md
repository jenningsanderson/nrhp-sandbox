---
nrhp_ref: '78001078'
name: Lemhi County Courthouse
state: idaho
county: lemhi
city: Salmon
address: 1st St., N. and Broadway
gers_id: 6ca9aff3-750e-487b-8821-622cba8aa735
overture_version: 2
status: held
lon: -113.90243136
lat: 45.17931036
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001078
sculpt: sculpt.py
anchor:
  lon: -113.90243136
  lat: 45.17931036
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000be423058bb795cc001738813f3964640334d7dc5bf795cc01c32d417f8964640a3a60293c0795cc0b125f5aff696464044561234c1795cc0704ad466f7964640a26f1cc2c2795cc024e70eacf49646408acbf10ac4795cc0472d8320f6964640e22428d9c5795cc0a7412cf6f2964640257c4a29c3795cc08b06dfeaef9646403d1dd9a6c2795cc04354e1cff0964640feaf84ffbe795cc063658fabec964640be423058bb795cc001738813f3964640
  bbox:
  - -113.9027007
  - 45.1790976
  - -113.9020596
  - 45.1794462
publishable: false
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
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

# 78001078 — Lemhi County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-4.gltf` (= candidate, re-root fix). Stage-5: `rounds/stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story brick courthouse, rusticated stone trim, inset central bay four hand-carved stone Doric columns, denticulated cornice interrupted by central dormer flanked by finials, broken pediment pedestal for stone statue of Justice (statue not spire), shallow hipped roof iron cresting, stone lintels/sills. Photo front from northeast.

## Match decision

Chosen top candidate 6ca9aff3 (979.5 m2, 7.5 m): merged courthouse + later annex envelope at 1st St N/Broadway (206 Courthouse Dr); historic two-story block modelled in its SE/front (NE-facing) portion at evidence size 20.6x13.1 m, offset within envelope, rest left empty. Rejected cf987cb6 (355.3 m2, 19.4 m, east across street) and 48002796 (169.6 m2, 23.6 m). Merged-envelope flagged. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `6ca9aff3-750e-487b-8821-622cba8aa735` v2, score 32.5, dist 7.5 m, area 979.5 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-113.902431360, 45.179310360), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.6x13.1 m block on footprint axes (u at -38°, front at +v, centre offset OU=13.9 OV=10.2 in envelope), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses as documented; lettering not modelled.

Heights eave 7.6 m / total 10.6 m from nomination form and
photo proportion. Palette wall [0.55, 0.28, 0.2, 1], roof [0.45, 0.44, 0.43, 1], accent [0.85, 0.82, 0.76, 1],
texture brick. Gaps: unseen elevations follow documented rhythm; front
orientation inferred from photo caption/address, flagged where assumptive.
Mapillary not used — NPS text/photos sufficient.

## Stage-5 fix (2026-12-30, post-re-root)

Stage-5 fix: inset central bay panel with four Doric columns at the facade line; central dormer broken pediment with legible Justice statue (pedestal, robed figure, head, arm with scales disc — not a spire/drum); denticulated cornice brackets, iron ridge cresting, regular symmetric bays on all elevations. Openings offset outward from model centre (merged-envelope centroid previously flipped side openings). Status remains held pending independent re-judge; pre-re-root JUDGE.md scores not updated here.

## Stage 6 fix (2026-12-30)

Stage 6 fix: Removed occluding centre accent panel (blank front); symmetric six-bay front both halves incl. windows behind colonnade; shallower historic block (D 13.1→11.2 m) and steeper hip in merged envelope; dark glazing; Justice statue retained. Merged-envelope cap stands. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-6.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Judge — 78001078 Lemhi County Courthouse (lemhi, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-1, plus idaho-matches.json match evidence. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color.

Scores: 1/3/1/3/3 = 2.2
Verdict: HELD
Largest discrepancy: Giant faceted drum (exploded cylinder, ~19 m diameter) engulfs the building and obliterates the Justice-statue silhouette
footprintProblem: unsure-match

Photo/Section 7: two-story brick courthouse, four Doric columns, central dormer, broken pediment with stone Justice statue (not a spire), shallow hip roof. Code has regular bays/columns/dormer, but s.cyl argument order (r/h swapped) creates the drum; statue is unreadable. Match assumptive nearest 21.5 m, 269 m2 plausible but unverified. Fix cyl call, model a small statue figure on pedestal, verify identity against church footprint rejection.

## Independent re-judge — stage-5 (2026-12-30, post-re-root)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-5.gltf at four rotations vs nomination Section 7 + Photos PDF (cache-tranche1-1), checked regression/orientation against prior pre-re-root JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass: mean>=3.5, none<3, footprint>=3.
Final scores: 3/2/3/3/3 = 2.8
Verdict: HELD
Largest discrepancy: Four Doric columns and Justice statue are restored, but right half of front is blank and shallow hip roof sits over an over-deep block
footprintProblem: merged (historic block modelled in portion of 979.5 m2 courthouse+annex envelope)

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3/2.5/3.5/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Columns and Justice statue read, but right half of front remains blank in render despite symmetric-bay fix and shallow hip sits over over-deep merged block
footprintProblem: merged
