---
nrhp_ref: 82001758
name: Simonsen, Soren, House
state: utah
county: sevier
city: Monroe
address: 55 W. 200 North
gers_id: fd58a64a-d994-46c4-bf98-f99d3833ccc7
overture_version: 2
status: held
lon: -112.12282445
lat: 38.6348987
eave_height_m: 3.8
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001758.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001758.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001758
anchor:
  lon: -112.12282445
  lat: 38.6348987
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005ae0e12cdb075cc08997a77345514340ee96e480dd075cc0124da08845514340be124889dd075cc0552ef944435143402b5c4535db075cc0cc780030435143405ae0e12cdb075cc08997a77345514340
  bbox:
  - -112.1228965
  - 38.6348629
  - -112.1227524
  - 38.6349345
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 482551bd-5346-49ba-a226-01581d65edcf
  judge_agent: a0f3914f-66fc-419f-9de6-083c6f403a8b
  fix_agent: 102dcc14-8773-423a-b2fc-e967967b4f1a
  rejudge_agent: bf83fa62-6e77-4a27-b7b7-e791a009d503
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: unsure-match
---

# 82001758 — Simonsen, Soren, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

1.5-story brick Type II pair-house, three-bay facade, paired internal chimneys, central shingled cross gable with flared pent, Greek-return side gables, decorative brick relieving arches, rear T extension, later hipped-roof front porch on tapering bungalow piers. NPS Text Sec.7 + photo viewed; facade south to 200 North.

## Match decision

Nearest 8.8m (score 31.2), 94.4m2 12.5x7.9m; pair-house size and address converge. Assumptive, identity held.
Anchor = footprint ring vertex-mean (-112.12282445, 38.6348987), never the NRHP point [-112.12267526, 38.634853134000025].
Footprint 94.4 m2, dist 8.8 m, score 31.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 3.8 m, total 6.6 m. Eave 3.8m, ridge 6.2, cross gable 6.6 from photo; Overture ML 2.1 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): red brick with rectangular sash and brick relieving arches; shingled central cross gable with flared pent and paired window; hipped porch on tapering piers with railing/lattice skirt; paired chimneys scaled and seated on ridge. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 3/3/2/2/3 = 2.60 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 82001758 Simonsen, Soren, House

Independent judge (did not sculpt this model), tranche UT-6, Sevier County.
Evidence: nomination Section 7 text + photos in cache-ut6, building README, candidate.gltf rendered with pipeline/render_gltf_png.py (plus opposite-corner view).

## Scores (/5)
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 3/5

Final scores: 3/3/2/2/3 = 2.60
Verdict: HELD
Largest discrepancy: Brick pair-house rendered in tan stucco with arched windows (photo: flat relieving arches over rectangular sash), oversized plain chimneys, and a front porch on huge tapering slabs with no railing/lattice; central shingled cross gable with flared pent is not distinct.
footprintProblem: unsure-match

## Fix instructions
1. Use red brick material with decorative brick relieving arches; rectangular sash, three-bay facade.
2. Rebuild hipped front porch: tapering bungalow piers at correct scale, porch roof, railing and lattice skirt, centered door.
3. Central cross gable in shingle with flared pent and paired window; Greek-return side gables.
4. Scale down paired internal chimneys and seat them on the ridge. Confirm assumptive 8.8 m match.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Red brick, rectangular sash and railed porch now read, but the shingled central cross gable with flared pent is not distinct on the front facade and porch piers/railing are crude; brick is over-saturated.
footprintProblem: unsure-match
Regression check: Material, relieving arches, porch and seated paired chimneys improve on stage 3; regression: cross gable reads on rear/opposite rather than front. Detail: lattice skirt suggested.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
