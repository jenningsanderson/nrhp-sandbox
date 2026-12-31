---
nrhp_ref: '82000371'
name: Ruatsale, Matt, Homestead
state: idaho
county: valley
city: Lake Fork
address: N of Kantola Lane
gers_id: 1d03c317-6d4b-4450-b8f0-ca1a56873552
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.0467146
lat: 44.8281808
eave_height_m: 2.7
total_height_m: 4.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000371.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000371.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000371
sculpt: sculpt.py
anchor:
  lon: -116.0467146
  lat: 44.8281808
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003c66a032fe025dc0d6389b8e006a4640f6ed2422fc025dc0d6389b8e006a4640f6ed2422fc025dc0c9224dbc036a46403c66a032fe025dc0c9224dbc036a46403c66a032fe025dc0d6389b8e006a4640
  bbox:
  - -116.046765
  - 44.828142
  - -116.046639
  - 44.828239
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000371 — Ruatsale, Matt, Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, Stage-5 fix).
Status held: Stage-5 fix applied, awaiting independent re-judge. JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed)

Hewn-log home approx. 21x30 ft, four rooms with hewn-log partitions extending through walls, double-notched corners, moved to present site and lowered (board gables lower than original, low upstairs ceilings), six windows and three doors. Photo: wide gable front with two doors and a sash window, horizontal log/board siding, side sash windows, triangular gable opening.

## Match decision

REJECTED top candidate (score 34.9, 322.8 m2, 24.6x18 m merged complex at 5.1 m) as overscaled merged footprint. Chosen second candidate score 31.2, dist 8.8 m, area 106.7 m2, 10x10.7 m, itself larger than documented 6.4x9.1 m house: historic portion modelled at documented scale inset centred in footprint, additions/merged extent demoted and flagged merged. Assumptive, low confidence.
Anchor = footprint ring vertex-mean (-116.0467146, 44.8281808), never the NRHP point
(-116.04653019699998, 44.82825802100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 6.4x9.1 m form on footprint axes
   (u at 0°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/features
   as documented; lettering not modelled.

Heights eave 2.7 m / total 5.3 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.48, 0.39, 0.29, 1], roof [0.5, 0.46, 0.4, 1], accent [0.34, 0.26, 0.18, 1], texture log.
Gaps: Inset position within merged footprint unverified; door/window distribution from photo front + text counts. Mapillary not used — NPS/SHPO text and photos were sufficient.

## Stage-5 fix (2026-12-30)

Stage-5 fix: Documented house kept inset centred in merged outline; roof lowered to 4.55 m total (lowered board gables, steepness reduced); triangular gable opening with trim surround replaces rectangular gable window; east-west partition ends protrude through both side walls; board gables in lighter accent, log-course bands, plain dark sash. Merged cap stands. FOOTPRINTS/anchor unchanged. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-5.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Independent judge — 82000371 — Ruatsale, Matt, Homestead

Independent critical judge (did not sculpt this model). Rendered stage-3
(`rounds/stage-3.gltf`) from four rotations (azimuth 45/135/225/315) and
compared against Section 7 text and nomination photos in
`cache-tranche2-4` (Idaho SHPO form/photos for 100007007, whose NPS PDFs are
not digitized), plus the match record in README/sculpt.py. Painter ordering
and untextured wall base colour in the render obscure some openings/materials,
so opening counts and WALL/ROOF/ACCENT/TEXTURE were also read from sculpt.py
geometry. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3;
merged/assumptive footprints capped at footprint<=2.

Scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Historic 21x30ft house is inset centred in a larger 10x10.7m merged/assumptive outline at unverified position; roof is steeper than the lowered board-gable photo and the triangular gable opening is a rectangular window.
footprintProblem: merged — chosen 106.7m2 outline vs 6.4x9.1m house, score 31.2 at 8.8m after rejecting 322.8m2 merged complex; merged/assumptive cap footprint<=2

Front sash + two doors, two windows per side and rear door approach the six-window/three-door count and match the SW photo rhythm; hewn-log partition ends through walls and board-gable material are absent, log texture plain.

## Final (stage-5 independent re-judge, 2026-12-30)

Independent re-judge (did not sculpt): rendered `rounds/stage-5.gltf` from
four rotations (azimuth 45/135/225/315) and compared against Section 7 /
SHPO text and nomination photos in `cache-tranche2-4`, plus README/sculpt.py
match record; painter ordering/untextured wall colour obscure some
openings, so counts/materials also read from sculpt.py geometry.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. PASS = mean>=3.5, none<3, footprint>=3;
merged/unsure/too-small footprints capped at footprint<=2.

Final scores: 3/4/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Lowered roof (4.55 m total), triangular gable opening with trim, protruding east-west partition ends and lighter board gables now match the SW photo better, but the historic 21x30 ft house remains inset centred at unverified position in the larger merged outline and only five of six documented windows are modelled.
footprintProblem: merged — chosen 106.7 m2 / 10x10.7 m outline vs 6.4x9.1 m house, score 31.2 at 8.8 m after rejecting 322.8 m2 merged complex; merged cap footprint<=2
Regression: No regression vs stage-3 (3/4/3/3/2): features improved, merged cap unchanged.
