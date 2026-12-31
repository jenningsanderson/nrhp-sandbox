---
nrhp_ref: 85000481
name: Green Street School
state: new-hampshire
county: strafford
city: Somersworth
address: 104 Green St.
gers_id: 6734e1c0-cb5b-4f5e-b6e6-1e33289e8fe4
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (strafford-2): fragment footprint pair; 423m2
  plan overhangs two ML fragments 72+151m2, re-match/verify plan (JUDGE)'
lon: -70.86345345000001
lat: 43.256381250000004
eave_height_m: 9.0
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000481.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000481.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000481
sculpt: sculpt.py
anchor:
  lon: -70.86345345000001
  lat: 43.256381250000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008b8faa8141b751c0471e882cd2a0454019cbf44b44b751c0d0ed258dd1a045409c1fda2244b751c078f01307d0a045400ee48f5841b751c0ef2076a6d0a045408b8faa8141b751c0471e882cd2a04540
  bbox:
  - -70.8635435
  - 43.2563485
  - -70.8633634
  - 43.256414
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (strafford-2): fragment footprint pair;
    423m2 plan overhangs two ML fragments 72+151m2, re-match/verify plan (JUDGE)'
  sculptor_agent: b6d3818a-330b-4365-82fa-ddf33230c945
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000481 — Green Street School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, re-judge fix round).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched (text+photos))

1890-91 pressed brick+granite Queen Anne/Colonial Revival, rectangular plan; east/west short elevations identical primary entrances recessed brick arch granite keystone, 8 bays 3-2-3; north/south long elevations 12 bays 4-4-4 with gable-roofed pavilion stair towers projecting 4in, lunette window in gable; 2 overscaled stories + exposed basement east, steep massive hipped roof asphalt, 4 massive rectangular brick chimneys tapering tops piercing N/S slopes; corbeled brick cornice, granite sills/lintels, 1/1 sash.

## Match decision

Top candidate 6734e1c0 score90 point-in-footprint but only 72m2 ML fragment 14x5.2m; adjacent 5c8450b3 151m2 fragment south is same building roof section, both listed in FOOTPRINTS, primary GERS 6734e1c0. Rejected 4f0b5e58 350m2 SW neighbour and 76893aa7/447f3b08 houses. Identity confident by point/address, footprint fragmented identity_held; plan modelled across both fragments, bay counts compressed.
Anchor = footprint ring vertex-mean (-70.86345345000001, 43.256381250000004), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof/tower form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, finials/crosses as documented; lettering not modelled.

5. Fix round (judge HELD 2.80, fragmented footprint): bay counts restored - 12 bays (4-4-4) long elevations, 8 bays (3-2-3, centre pair arched entrances) short elevations, basement row; plan expanded to 25.2x16.8 m centred on the two ML fragments (which cannot contain documented plan, still flagged); pavilions shallow-projection with gable lunettes on long faces.

Heights eave 9.0 m / total 15.0 m (roof 14.0, chimneys 15.0).
photo proportion. Gaps/inference flagged in match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos sufficient.

6. Fix round (re-judge HELD 3.20): pavilion/window overlap fixed - centre four bays (4-7 of 4-4-4, v 0.8-9.2) now a stepped pavilion (outer pair on 0.18 m tier to eave with corbelled shoulder band, inner pair on 0.38 m gabled tier with lunette); centre-four windows both storeys + basement drawn on pavilion faces at unchanged bay centres/sizes and suppressed on wall behind, so no window is covered. Expanded plan still overhangs the two ML fragments (72+151 m2) - footprint fragment remains flagged, unfixable in geometry without re-match.

## Judge reviews

# Judge review — 85000481 Green Street School
Judge agent: separate judge
Final scores: 3/2/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Footprint is two fragments and bays are compressed (long 8 vs 12, short 4 vs 8); re-match full footprint and restore bay counts.
footprintProblem: fragment
Pressed-brick block, steep hip roof, corbelled cornice and four massive chimneys capture school form.
Entrance arches on short elevations and pavilion lunettes are present but pavilions are thin slabs.
Granite basement/bands and 1/1 sash rhythm are plausible.
Fragmented ML footprint (72+151 m2) cannot support documented plan/bays, so openings and footprint fail.

## Re-judge after stage 5
Re-judge scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Expanded 25.2x16.8 m plan still overhangs the two ML fragments (72+151 m2); re-match a full footprint or verify plan size/centre before passing.
footprintProblem: fragment
Documented 12-bay long and 8-bay (3-2-3) short elevations, steep hip, corbelled cornice, granite basement and four chimneys restore the stage-3 compressed rhythm.
Pavilion slabs cover the centre-four-bay windows behind them and lack the documented stepped pavilion fenestration, so openings/features stay at 3 despite correct counts.
Improvement vs prior 2.80, but footprint fit still fails.

## Re-judge after stage 6
Re-judge scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Expanded 25.2x16.8 m plan (423 m2) still overhangs the two ML fragments (72+151 m2); re-match a full footprint or verify plan size/centre before passing.
footprintProblem: fragment
Centre-four windows now drawn on pavilion faces at unchanged bay centres/sizes, suppressed behind — no covered windows; 12-bay long and 8-bay (3-2-3) short rhythm regular, no regression vs stage 3/5.
Stepped 0.18/0.38 m tiers overstate the documented 4-inch single pavilion projection, and the documented 1-2-1 stepped lintel/sill fenestration and granite blocks are still absent, so features stay 3.
Steep hip, corbelled cornice, granite basement, lunettes and four chimneys unchanged and correct.
Improvement vs prior 3.20, but footprint fit still fails the pass bar.
