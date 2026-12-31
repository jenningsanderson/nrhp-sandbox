---
nrhp_ref: '99001413'
name: Star Theater
state: idaho
county: washington
city: Weiser
address: 342 State St.
gers_id: 65ba691e-2f15-47ba-b3c4-c58c57c9ded4
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.9704657
lat: 44.2448752
eave_height_m: 7.6
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001413.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001413.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001413
sculpt: sculpt.py
anchor:
  lon: -116.9704657
  lat: 44.2448752
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b6bddd921c3e5dc006741541521f46408e78b29b193e5dc07d3d5fb35c1f46402df477a51b3e5dc0f4250ae35d1f46405639a39c1e3e5dc07c5cc070531f4640b6bddd921c3e5dc006741541521f4640
  bbox:
  - -116.9706184
  - 44.2446977
  - -116.970313
  - 44.2450527
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001413 — Star Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story Art Deco brick theatre, narrow proscenium with balcony/full fly, primary west elevation on State St, small north wing at rear with exits to Idaho St, flat roof, raised fly loft at rear, triangular marquee and Art Deco tower with Star name/neon, recessed centered entry under marquee, small ticket bay flanked by double doors, projections ticket office south/restroom north with poster displays, vertical tower stepped curvilinear panels flanking central sign pylon, undecorated common-bond brick sides. Photos from NW and SW. Nomination address 642 State vs record 342 State noted.

## Match decision

Chosen candidate 1 score 37.5 dist 2.5m area 407.4m2 10.7x38.1m depth axis NE from State St; candidate 0 (26x9.2m NW strip) is commercial structure to north, candidate 2 parallel NW strip likewise north neighbour - text says commercial north, vacant lot south, so southern long strip is theatre. Margin vs candidates 0/2 is identity-based, flagged. No duplicate GERS.
Anchor = footprint ring vertex-mean (-116.970465700, 44.244875200), never the NRHP point
(-116.97044032399998, 44.24507521700008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -22°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 7.6 m / total 11.5 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.3, 0.24, 1], roof [0.38, 0.36, 0.34, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture brick.
Gaps: Neon/lettering not modelled; marquee/tower simplified stepped boxes; fly loft raised rear block. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 3.00, footprint fit 3, footprintProblem unsure-match (merged recorded as too-big where applicable; cap stands, quality improved only). Enlarged triangular marquee and Art Deco tower pylon/stepped panels/sign panel, recessed entry jambs, ticket bay and poster projections enlarged, Deco vertical strips, added side exit/window openings. Match cap stands. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3.5/2.5/2.5/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: Art Deco tower and triangular marquee are miniaturised at the end of a long blank brick strip, with recessed entry/ticket bay/poster projections barely legible; theatre identity rests on choosing the southern of three parallel strips, capping fit.
footprintProblem: unsure-match

Final scores: 3.5/3/3.5/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Art Deco tower, marquee and recessed entry now read at the end of the long brick strip, but theatre identity rests on the chosen southern strip.
footprintProblem: unsure-match
