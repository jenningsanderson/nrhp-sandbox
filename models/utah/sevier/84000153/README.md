---
nrhp_ref: 84000153
name: Richfield Carnegie Library
state: utah
county: sevier
city: Richfield
address: 83 E. Center St.
gers_id: 8362fa0c-4752-4415-a138-9f0ff6f7e888
overture_version: 2
status: held
lon: -112.083274875
lat: 38.7682555875
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000153.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000153.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000153
anchor:
  lon: -112.083274875
  lat: 38.7682555875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e662676556055cc03d5a417859624340751d4f7056055cc0639ef06d55624340a5a723db54055cc069a3df635562434099863cdd54055cc07bcc51915462434094e3a9a253055cc0ab50ee8854624340d5a425a053055cc0cede196d55624340f9c55b9d52055cc028e2636655624340356bdf9252055cc061a6ed5f59624340e662676556055cc03d5a417859624340
  bbox:
  - -112.0834008
  - 38.7682048
  - -112.0831649
  - 38.7683554
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 482551bd-5346-49ba-a226-01581d65edcf
  judge_agent: a0f3914f-66fc-419f-9de6-083c6f403a8b
  fix_agent: 102dcc14-8773-423a-b2fc-e967967b4f1a
  rejudge_agent: bf83fa62-6e77-4a27-b7b7-e791a009d503
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 84000153 — Richfield Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

Craftsman Carnegie library (1913): one-story rectangular yellow clinker-brick, raised concrete basement, steep gable roof, half-timbered gable ends, symmetrical facade with centered entrance pavilion between bands of three windows, two small gable dormers, belt course at sill level, ogee entrance opening with double doors/sidelights, stick-work gables, monumental brackets. NPS Text Sec.7 + Photos viewed; facade south to Center St.

## Match decision

Point-in, score 109.8 with name-sim 'Richfield Library', 293.0m2. Strong match.
Anchor = footprint ring vertex-mean (-112.083274875, 38.7682555875), never the NRHP point [-112.08332919499998, 38.768321197000034].
Footprint 293.0 m2, dist 0.0 m, score 109.8, sources ['OpenStreetMap'], name 'Richfield Library'.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.2 m, total 8.8 m. Eave 5.2m incl. raised basement, ridge 8.8 from photo; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): floating chimneys deleted (only dormers documented); stick-work/half-timbering added to entrance and end gables, ogee arch entrance with sidelights, monumental brackets, bands of three windows, yellow clinker brick. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 3/3/3/2/4 = 3.00 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 84000153 Richfield Carnegie Library

Independent judge (did not sculpt this model), tranche UT-6, Sevier County.
Evidence: nomination Section 7 text + photos in cache-ut6, building README, candidate.gltf rendered with pipeline/render_gltf_png.py (plus opposite-corner view).

## Scores (/5)
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/3/3/2/4 = 3.00
Verdict: HELD
Largest discrepancy: Two chimneys float detached in the air beside/above the roof, and the Craftsman identity — half-timbered/stick-work gable ends, ogee entrance opening, monumental brackets, bands of three windows — is missing; entrance pavilion is a plain folded gable.
footprintProblem: none

## Fix instructions
1. Seat/remove floating chimneys: only documented roof features are the two small gable dormers (present) — delete airborne chimney blocks.
2. Add stick-work/half-timbering in entrance and end gables, ogee-arched entrance with double doors/sidelights, brackets under eaves.
3. Facade: centered entrance pavilion flanked by bands of three windows each side; belt course at sill level; raised concrete basement.
4. Yellow clinker brick material, not tan stucco; steep gable roof pitch is close but eaves/brackets need depth.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Entrance pavilion and dormers are present, but roof planes/overhangs are mangled into a huge dark mass, half-timber/stick-work and ogee arch are weak, and windows are tall black slabs rather than bands of three.
footprintProblem: none
Regression check: Floating chimneys deleted and entrance/stick-work added over stage 3; regression: roof geometry and window scale worsened in legibility. Detail: monumental brackets/belt course barely read, clinker brick too orange.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
