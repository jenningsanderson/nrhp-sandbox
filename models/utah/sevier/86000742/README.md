---
nrhp_ref: 86000742
name: Salina Municipal Building and Library
state: utah
county: sevier
city: Salina
address: 90 W. Main
gers_id: 1a92af3c-66b7-4d3b-87d2-46dfcc9f19c3
overture_version: 1
status: held
lon: -111.8614579875
lat: 38.957882325
eave_height_m: 5.95
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000742.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000742.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000742
anchor:
  lon: -111.8614579875
  lat: 38.957882325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000bec0ac5024f75bc06486d73f997a4340253ca1d71ff75bc035023b48997a4340253ca1d71ff75bc039cda7339c7a4340a72b8eb921f75bc0a40dd1329c7a43405a492bbe21f75bc0563c3fd69d7a43406b9a779c22f75bc0563c3fd69d7a43406b9a779c22f75bc0dac46e449c7a4340a67ede5424f75bc07589343b9c7a4340bec0ac5024f75bc06486d73f997a4340
  bbox:
  - -111.8615925
  - 38.9578018
  - -111.8613185
  - 38.9579418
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

# 86000742 — Salina Municipal Building and Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

Prairie School/Art Deco municipal building-library (1936-37): one-story rectangular brick box, flat roof, full basement, symmetrical design, abstract geometric stick-work at corners/above entrance/below roof edge, stone plastered foundation and curved stair to round-arch entrance, deep brown brick vs cream plaster panel with white stick-work. NPS Text Sec.7 + Photos viewed; facade south to Main St.

## Match decision

Score 37.7 with margin, 2.3m, 261.5m2 at 90W Main. Strong match.
Anchor = footprint ring vertex-mean (-111.8614579875, 38.957882325), never the NRHP point [-111.861386144, 38.95778186800004].
Footprint 261.5 m2, dist 2.3 m, score 37.7, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.6 m, total 8.0 m. Eave/parapet 5.6m incl. raised basement, chimney to 8.0; Overture ML 3.4 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): cream plaster frieze panel with geometric stick-work drops on facade/ends and panel above entrance; flat roof behind parapet with coping; broad entrance stair with cheeks, tall brick chimney seated at rear, deep brown brick vs cream contrast. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 3/2/2/2/4 = 2.60 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 86000742 Salina Municipal Building and Library

Independent judge (did not sculpt this model), tranche UT-6, Sevier County.
Evidence: nomination Section 7 text + photos in cache-ut6, building README, candidate.gltf rendered with pipeline/render_gltf_png.py (plus opposite-corner view).

## Scores (/5)
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: Prairie School/Art Deco identity is absent: no cream plaster panel with white geometric stick-work at corners/above entrance/below roof edge, no curved stair to the round-arch entrance, facade windows sparse and irregular, deep brown brick rendered tan, flat roof a dark slab, chimney small and misplaced.
footprintProblem: none

## Fix instructions
1. Add cream plaster frieze/panel band with abstract stick-work at corners, over entrance and below parapet.
2. Symmetrical south facade: grouped rectangular windows either side of centered round-arch entrance, curved entrance stair, stone-plastered foundation/basement windows.
3. Deep brown brick vs cream panel contrast; flat roof with parapet, tall chimney at documented location (photo 2, rear/side).
4. Regularize side window bays (three upper windows on end elevation per photo).

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Cream frieze/stick-work, flat roof and stair now read, but the geometric panel is thin, entrance arch is small, windows are grey slits, and the rear chimney is far shorter than the tall stack in photos.
footprintProblem: none
Regression check: Prairie/Deco frieze, coping, stair cheeks and brown brick are clear gains over stage 3; regression: window openings grey/merged, no floating parts. Detail: stick-work drops present but shallow.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
