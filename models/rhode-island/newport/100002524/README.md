---
nrhp_ref: '100002524'
name: Van Rensselaer, Alexander, House
state: rhode-island
county: Newport
city: Middletown
address: 1 Ichabod Ln
gers_id: 4ffae7f5-049e-4865-9245-dd0cd22ddacd
overture_version: 4
status: finished
lon: -71.2963832
lat: 41.5065859
eave_height_m: 9.8
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002524.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002524.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002524
  note: NPS Photos pdfhost placeholder; photos embedded in Text PDF
sculpt: sculpt.py
anchor:
  lon: -71.2963832
  lat: 41.5065859
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000075bcb843f9d251c0167a0e76d4c04440354cc862f6d251c01c936a44d5c044408e075becf6d251c0376c5b94d9c0444005c58f31f7d251c0d8351081d9c044405df34f15f8d251c0a9554f41d9c0444098d7b6cdf9d251c03253ffc5d8c0444075bcb843f9d251c0167a0e76d4c04440
  bbox:
  - -71.2964968
  - 41.5064838
  - -71.2962882
  - 41.50664
publishable: true
held_reason: null
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 00071ee5-dfa5-41e7-835f-c47b7339687d
  judge_agent: 2f041b42-80c2-4648-b493-cacfbde77c4f
  fix_agent: 7d766dc9-3053-4688-92e0-c7bb7c0075ce
  rejudge_agent: 2406fe32-fb44-47f3-b3ce-097efca38933
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002524 — Van Rensselaer, Alexander, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate, verified
by standalone rerun (hash equality) 2026-12-31. Rendered facade-facing
(`render.png`) and compared with nomination photos/text. **Sculptor only —
awaiting independent judge; no score/verdict claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

1857 Richard Upjohn Italianate/Stick, south-facing three-story three-by-three-bay wood frame, main block 'approximately 49 feet by 52 feet', T-shaped two-story north ell (separate footprint), full-width one-story arcaded porch with Corinthian columns/flat bracketed roof, clapboard 1st/2nd stories, diagonal cross-timbering 3rd, dentil band between stories, shallow hip roof deep overhang bracketed eaves, two interior brick chimneys, angled two-story bays E/W/N, central double-leaf door fanlight.

## Match decision

Chosen 4ffae7f5 v4 score90 point-in-footprint area217.9m2; north ell is separate candidate 750a649b 1.1m away (fragmented), main block modelled.
Chosen GERS 4ffae7f5-049e-4865-9245-dd0cd22ddacd (Overture version 4, 2026-12-16.0).
Anchor = footprint ring vertex-mean (-71.29638320, 41.50658590), never the NRHP point.

## Model / stages / heights

1. Massing from Overture footprint plan/orientation and documented form
   (documented size inset/centred where footprint is merged/oversize).
2. Openings/features from Section 7 + photos (see evidence); opening planes
   proud of panelized walls, subdivided glazing.
3. Materials/refinement: explicit documented `baseColorFactor` on every
   material (wall/roof/accent/trim) in `sculpt.py`; eave 9.8 m,
   total 12.4 m from documented stories/form.
Gaps/inference: unseen elevations follow documented rhythm; fine ornament
is bands/blocks; lettering is a plain band/tablet, not modelled text.
Held, publishable false, awaiting independent judge.

## Stage 5 (judge fix round, 2026-12-31)

Invented SW turret removed; documented T-shaped two-storey north ell modelled joined (fragmented separate footprint in Overture, so ell extends beyond chosen main-block footprint — labelled, GERS/anchor unchanged) with angled north bay and fenestration; arcaded porch spandrels between Corinthian-capital columns, porch balustrade, bracketed/dentil bands; diagonal cross-timbering panels on 3rd storey all elevations; white clapboard (not beige), dark shutters, brick chimneys (accent=brick/timber, glazing=slate), fanlight over double door.
Candidate = `rounds/stage-5.gltf`, verified standalone rerun hash equality; rendered and compared with nomination photos/text. Held pending independent re-judge; no score claimed.

## Stage 7 (stage-5 re-judge fix round, 2026-12-31)

Porch arcade rebuilt open: arch band + keystones + slim entablature only, open spandrels so arches read between Corinthian columns; north ell roofs simplified to documented plain gables (stem ridge N-S, cross ridge E-W, angled-bay gable), multi-pyramid hips removed; cross-timbering toned to subtle framed panels with thin diagonals; fanlight/double-door surround and panels added.
GERS/footprint/anchor unchanged. Candidate = `rounds/stage-7.gltf`, verified
standalone rerun (`python3 sculpt.py`, no args) byte-identical, sha256
`97014306394dfb22f2c18b177d1f06ca1bcc0d053e9c3be279e81cd5ece0c622`. Facade/4-azimuth render in `render.png`, compared with nomination
photos/text and stage-5 judge renders. Held pending independent re-judge;
no score claimed.

## Judge reviews

# Judge review — 100002524 Van Rensselaer House (Newport tranche N2, independent judge)

Final scores: 3/3.5/2.5/2.5/3 = 2.90
Verdict: HELD
Largest discrepancy: Arcaded porch and third-storey cross-timbering absent; north ell missing and invented round turret added
footprintProblem: one-of-several

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.

Method: candidate.gltf sha256 verified equal to rounds/stage-3.gltf. Read README match/evidence and nomination Section 7/photos in cache-newport-2 (RIHPHC substitutions where NPS pdfhost was placeholder). Own z-buffer renders at azimuths 0/90/180/270 in cache-newport-2/judge-renders/100002524-judge.png, compared with photos; 66000014/66000015 rendered first by judge (sculptor renders had timed out). Regression/detail check: window regularity, silhouette vs text/photos, invented features.

## Identity / match
Identity confident: point-in-footprint, main block 14.8x14 m vs documented ~49x52 ft. North T-ell is fragmented into separate GERS 750a649b 1.1 m away and is not modelled, so footprint fit is partial, not wrong-building.

## Justification
Three-storey 3-bay massing, shallow hip, angled side bays and full-width porch roof are present, openings regular. But porch is plain posts (photo/text: arcaded, Corinthian), no diagonal cross-timbering/dentils/shutters, wall is generic beige vs white clapboard in photos, chimneys/foundation near-black accent instead of brick/stone. SW cylindrical turret is invented. Blank-ish north wall where ell should attach.

## Stage-5 fix list
- Model north T-ell (or explicitly join fragmented footprint) and remove SW turret.
- Add porch arches between columns, Corinthian capitals, bracketed eaves; diagonal cross-timbering on 3rd storey, dentil band.
- White clapboard, dark shutters, brick chimneys; fanlight/double door detail.

## Stage-5 re-judge — 100002524 Van Rensselaer House (Newport tranche N2, independent re-judge, 2026-12-31)

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Porch arches still barely read (flat spandrel/entablature) and added north ell has complex invented steep hip/gable roofs
footprintProblem: one-of-several

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.
Method: candidate.gltf sha256 021367806b931c80... verified equal to rounds/stage-5.gltf; stage-1/2/3/5 present, README stage-5 notes present. Read JUDGE history/fix list, README evidence/match, nomination Section 7/photos in cache-newport-2. Own z-buffer renders az0/90/180/270, stage 3 (top) vs stage 5 (bottom), in cache-newport-2/judge-renders/100002524-stage5-rejudge.png; regression/detail check vs stage 3 (window regularity, silhouette, invented features). Re-judge only; no sculpt/README edits.

Fix completeness: invented SW turret removed, T-shaped north ell now modelled joined and fenestrated, diagonal cross-timbering on 3rd storey, dentil/bracket bands, white clapboard, dark shutters, brick chimneys and porch balustrade present. Incomplete: arcaded porch/Corinthian capitals do not read as arches in az0 render, cross-timbering is stark brown X panels between windows rather than framed panels, fanlight/double door reads as plain brown door, foundation still dark band. Regression vs stage 3: openings remain regular; ell addition is a massing gain but its multi-pyramid roofs are complexity without clear photo evidence. Ell extends beyond chosen main-block GERS into the fragmented separate footprint (labelled in README), so footprintProblem remains one-of-several, FP 3. Next: true arch spandrels, simplify ell roof to documented form, tone cross-timbering.

## Independent re-judge — stage-7 — 100002524 Van Rensselaer, Alexander, House (Newport tranche N2, independent re-judge, 2026-12-31)

Re-judge scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Cross-timber panels still stylised and angled bays plain; ell extends beyond main-block GERS
footprintProblem: one-of-several

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.
Method: candidate.gltf sha256 97014306394dfb22... verified equal to rounds/stage-7.gltf and to README stage-7 sha256; stage-1/2/3/5/7 present, README stage-7 notes present. Read JUDGE history/stage-5 fix list, README evidence/match, nomination Section 7/photos in cache-newport-2. Own z-buffer renders az0/90/180/270, stage 5 (top) vs stage 7 (bottom), in cache-newport-2/judge-renders/100002524-stage7-rejudge.png; regression/detail check vs stage 5 (window regularity, silhouette, invented features). Re-judge only; no sculpt/README edits.

Porch arcade now open (arch band/keystones/slim entablature, open spandrels, arches read between Corinthian columns az0, cf. porch photo), north ell roofs simplified to plain documented gables (multi-pyramid hips removed az180/270), cross-timbering toned to framed panels, fanlight/double-door surround present. Regression vs stage 5: none; openings regular, no invented turret. Ell in fragmented separate footprint, FP 3 with footprintProblem one-of-several allowed.
