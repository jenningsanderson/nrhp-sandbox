---
nrhp_ref: '13000569'
name: First Baptist Church of Tiverton
state: rhode-island
county: Newport
city: Tiverton
address: 7 Old Stone Church Rd.
gers_id: a84cba50-bf58-4860-bb10-1a7f278994c2
overture_version: 2
status: held
lon: -71.1430053
lat: 41.5615403
eave_height_m: 5.6
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000569.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000569.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000569
  note: NPS Photos PDF not digitized; photos embedded in Text PDF
sculpt: sculpt.py
anchor:
  lon: -71.1430053
  lat: 41.5615403
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005706d50627c951c029081edfdec744401cee23b726c951c036ea211addc74440c43e011423c951c0643a747adec74440c4245cc823c951c0f12a6b9be2c74440b6f468aa27c951c05167ee21e1c7444074eb353d28c951c056bc9179e4c7444032aeb8382ac951c09d9ca1b8e3c74440afe9414129c951c000750305dec744405706d50627c951c029081edfdec74440
  bbox:
  - -71.143202
  - 41.561435
  - -71.142766
  - 41.56166
publishable: false
held_reason: provisional reassignment at published coordinates, merged church+Fellowship
  Hall footprint; identity provisional
footprint_problem: too-big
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
  held_reason: provisional reassignment at published coordinates, merged church+Fellowship
    Hall footprint; identity provisional
  sculptor_agent: 00071ee5-dfa5-41e7-835f-c47b7339687d
  judge_agent: 2f041b42-80c2-4648-b493-cacfbde77c4f
  fix_agent: 7d766dc9-3053-4688-92e0-c7bb7c0075ce
  rejudge_agent: 2406fe32-fb44-47f3-b3ce-097efca38933
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000569 — First Baptist Church of Tiverton

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate, verified
by standalone rerun (hash equality) 2026-12-31. Rendered facade-facing
(`render.png`) and compared with nomination photos/text. **Sculptor only —
awaiting independent judge; no score/verdict claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

1841 Greek Revival east-facing front-gable church, 'approximately 45 feet by 55 feet', two bays wide three deep, rubblestone stucco walls, asphalt roof plain box cornice partial returns, hipped-roof belfry set back from facade with louvered openings/pilasters/frieze/cornice and copper rooster weathervane, two facade door pairs with blind transoms and marble tablet, three tall 16-over-16 windows each side with shutters, two brick chimneys lancet caps near east end, 1958 Fellowship Hall 30x60ft off northwest corner wood shingles.

## Match decision

Top candidates score30 polygon-overlap only at parcel point ~110m away. Rematch at published 41.56167,-71.14278: reassigned provisional to a84cba50 v2 area498m2 merged church+Fellowship Hall footprint; documented church inset east, hall northwest.
Chosen GERS a84cba50-bf58-4860-bb10-1a7f278994c2 (Overture version 2, 2026-12-16.0).
Anchor = footprint ring vertex-mean (-71.14300525, 41.56154025), never the NRHP point.

## Model / stages / heights

1. Massing from Overture footprint plan/orientation and documented form
   (documented size inset/centred where footprint is merged/oversize).
2. Openings/features from Section 7 + photos (see evidence); opening planes
   proud of panelized walls, subdivided glazing.
3. Materials/refinement: explicit documented `baseColorFactor` on every
   material (wall/roof/accent/trim) in `sculpt.py`; eave 5.6 m,
   total 11.8 m from documented stories/form.
Gaps/inference: unseen elevations follow documented rhythm; fine ornament
is bands/blocks; lettering is a plain band/tablet, not modelled text.
Held, publishable false, awaiting independent judge.

## Stage 5 (judge fix round, 2026-12-31)

Facade door pairs full height with individual steps (wide truncating step removed), blind transom panels, marble tablet, door pilasters; belfry rebuilt with louvred openings (proud slats), corner pilasters, frieze/cornice, hipped cap and copper rooster weathervane; shutters on side windows, brick chimneys with lancet caps (accent=brick, glazing=asphalt roof mat); stucco church differentiated from shingled Fellowship Hall (roof-mat walls) with its brick chimney.
Candidate = `rounds/stage-5.gltf`, verified standalone rerun hash equality; rendered and compared with nomination photos/text. Held pending independent re-judge; no score claimed.

## Stage 7 (stage-5 re-judge fix round, 2026-12-31)

REGRESSION fixed: Fellowship Hall restored pale wood-shingle gable-roofed form (stage-5 had roof-material charcoal walls and its gable-roof call commented out on the same line); shingle course bands, dark glazing; church stage-5 fixes (doors, louvred belfry, pilasters, weathervane, shutters, brick chimneys) kept. Texture stucco->ashlar (valid plain_texture kind).
GERS/footprint/anchor unchanged. Candidate = `rounds/stage-7.gltf`, verified
standalone rerun (`python3 sculpt.py`, no args) byte-identical, sha256
`91054331f11c2079286eb6c3c10e3ee83cccd79e205f8d10481db8e1994a9a3a`. Facade/4-azimuth render in `render.png`, compared with nomination
photos/text and stage-5 judge renders. Held pending independent re-judge;
no score claimed.

## Judge reviews

# Judge review — 13000569 First Baptist Church of Tiverton (Newport tranche N2, independent judge)

Final scores: 3.5/3/2.5/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Belfry is a glazed box without louvres/pilasters/weathervane and facade doors render truncated
footprintProblem: too-big

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.

Method: candidate.gltf sha256 verified equal to rounds/stage-3.gltf. Read README match/evidence and nomination Section 7/photos in cache-newport-2 (RIHPHC substitutions where NPS pdfhost was placeholder). Own z-buffer renders at azimuths 0/90/180/270 in cache-newport-2/judge-renders/13000569-judge.png, compared with photos; 66000014/66000015 rendered first by judge (sculptor renders had timed out). Regression/detail check: window regularity, silhouette vs text/photos, invented features.

## Identity / match
PROVISIONAL ACCEPTED: parcel-point candidates were polygon-overlap only ~110 m away; at published coordinates chosen 498 m2 merged footprint contains church+Fellowship Hall in documented relative positions (church east, hall off NW corner). Church modelled 16.8x13.6 m matches ~55x45 ft, hall ~12x9 m vs 60x30 ft. Name/plan/size/position converge; neighbour risk low, anchor unverified due to merge.

## Justification
Front-gable Greek Revival massing, three tall side windows, tablet between door pairs, set-back hipped belfry and hall mass are present. Facade doors appear half-height behind steps, shutters missing, belfry openings are subdivided glazing not louvres, no pilasters/frieze/cornice/rooster weathervane, chimneys near-black not brick with lancet caps, stucco church vs wood-shingle hall not distinguished (uniform pale beige).

## Stage-5 fix list
- Fix facade door planes/steps so both door pairs read full height with blind transoms.
- Belfry: louvered openings, pilasters, frieze/cornice, copper rooster weathervane.
- Shutters on side windows, brick chimneys, differentiate stucco church from shingled hall.

## Stage-5 re-judge — 13000569 First Baptist Church of Tiverton (Newport tranche N2, independent re-judge, 2026-12-31)

Final scores: 3/3.5/3.5/2.5/3 = 3.10
Verdict: HELD
Largest discrepancy: REGRESSION: Fellowship Hall rebuilt as dark-grey flat-roof slab, losing its pale gable-roofed shingled form in photos/text
footprintProblem: too-big

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.
Method: candidate.gltf sha256 d82b2928aaa42cb6... verified equal to rounds/stage-5.gltf; stage-1/2/3/5 present, README stage-5 notes present. Read JUDGE history/fix list, README evidence/match, nomination Section 7/photos in cache-newport-2. Own z-buffer renders az0/90/180/270, stage 3 (top) vs stage 5 (bottom), in cache-newport-2/judge-renders/13000569-stage5-rejudge.png; regression/detail check vs stage 3 (window regularity, silhouette, invented features). Re-judge only; no sculpt/README edits.

Fix completeness (church): facade door pairs now full height with steps/blind transoms/tablet/pilasters, belfry has louvred openings, corner pilasters, frieze/cornice, hipped cap and copper rooster weathervane, shutters on side windows, brick chimneys with lancet caps. Incomplete/regression: Fellowship Hall, documented/photo pale one-storey gable-roofed 30x60 ft shingled addition, now renders as a dark charcoal flat-topped block with white-outline windows (roof-material walls) - worse in massing and materials than stage 3, which had the gable and pale walls. Church stucco vs hall distinction is achieved only by making the hall near-black. Footprint unchanged merged/too-big, FP 3. Next: restore hall gable roof and pale wood-shingle walls with dark glazing, keep church fixes.

## Independent re-judge — stage-7 — 13000569 First Baptist Church of Tiverton (Newport tranche N2, independent re-judge, 2026-12-31)

Re-judge scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Church/hall pale tones close; hall shingle courses stylised bands
footprintProblem: too-big

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.
Method: candidate.gltf sha256 91054331f11c2079... verified equal to rounds/stage-7.gltf and to README stage-7 sha256; stage-1/2/3/5/7 present, README stage-7 notes present. Read JUDGE history/stage-5 fix list, README evidence/match, nomination Section 7/photos in cache-newport-2. Own z-buffer renders az0/90/180/270, stage 5 (top) vs stage 7 (bottom), in cache-newport-2/judge-renders/13000569-stage7-rejudge.png; regression/detail check vs stage 5 (window regularity, silhouette, invented features). Re-judge only; no sculpt/README edits.

Stage-5 regression fixed: Fellowship Hall restored pale wood-shingle gable-roofed form with course bands and dark glazing all azimuths (cf. exterior photos, pale gabled hall beside church), no charcoal flat slab. Church fixes retained with no regression: full-height door pairs/tablet/pilasters, louvred belfry with pilasters/frieze/cornice/hipped cap and copper rooster weathervane, shutters, brick chimneys with lancet caps. Merged footprint, FP 3 with footprintProblem too-big allowed.
