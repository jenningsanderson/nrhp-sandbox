---
nrhp_ref: '66000016'
name: Wanton-Lyman-Hazard House
state: rhode-island
county: Newport
city: Newport
address: 17 Broadway
gers_id: a55e6493-922f-4dcb-a35d-a34373453e9a
overture_version: 4
status: finished
lon: -71.3126089
lat: 41.4908327
eave_height_m: 5.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000016.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000016.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000016
sculpt: sculpt.py
anchor:
  lon: -71.3126089
  lat: 41.4908327
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000063a2f77c03d451c03599f1b6d2be4440e7cb666902d451c059ebd511d1be444089b5f81400d451c0e7f5717ed4be4440058c892801d451c0c2a38d23d6be444063a2f77c03d451c03599f1b6d2be4440
  bbox:
  - -71.3127129
  - 41.4907553
  - -71.312505
  - 41.49091
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 00071ee5-dfa5-41e7-835f-c47b7339687d
  judge_agent: 2f041b42-80c2-4648-b493-cacfbde77c4f
  fix_agent: aa6bf104-035a-4ff1-b892-e6fa39465be8
  rejudge_agent: dee54587-8dd1-4f2b-a84d-ea5b64131fb4
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000016 — Wanton-Lyman-Hazard House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate, verified
by standalone rerun (hash equality) 2026-12-31. Rendered facade-facing
(`render.png`) and compared with nomination photos/text. **Sculptor only —
awaiting independent judge; no score/verdict claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

ca.1697 two-story massive frame, single room either side central brick chimney with pilastered top/mammoth size, steeply pitched roof extending front to huge plaster coved cornice, paneled door simple pediment plain pilasters (1782), two-story lean-to across back, sash windows 1772; photo: weatherboarded, five-bay front door right of centre, steep shingle gable, central chimney, stone foundation.

## Match decision

Chosen a55e6493 v4 score60.7 dist9.3m polygon-overlap1.00 area127.5m2 (16.6x7.8m); second candidate 31.3 rejected (smaller, overlap0.05).
Chosen GERS a55e6493-922f-4dcb-a35d-a34373453e9a (Overture version 4, 2026-12-16.0).
Anchor = footprint ring vertex-mean (-71.31260895, 41.49083265), never the NRHP point.

## Model / stages / heights

1. Massing from Overture footprint plan/orientation and documented form
   (documented size inset/centred where footprint is merged/oversize).
2. Openings/features from Section 7 + photos (see evidence); opening planes
   proud of panelized walls, subdivided glazing.
3. Materials/refinement: explicit documented `baseColorFactor` on every
   material (wall/roof/accent/trim) in `sculpt.py`; eave 5.8 m,
   total 9.8 m from documented stories/form.
Gaps/inference: unseen elevations follow documented rhythm; fine ornament
is bands/blocks; lettering is a plain band/tablet, not modelled text.
Held, publishable false, awaiting independent judge.

## Stage 5 (judge fix round, 2026-12-31)

Mammoth central chimney rebuilt as proper brick mass (accent=brick, glazing=shingle roof mat) with pilastered cap and flue pots, replacing squat black box; coved cornice as stepped cove profile on front only, thin band elsewhere; door pediment and plain pilasters; weatherboard grey (B&W photos, not beige), stone-grey foundation; lean-to rear upper windows and rear door added (rear door inferred from lean-to use, labelled here). Total height 10.45m.
Candidate = `rounds/stage-5.gltf`, verified standalone rerun hash equality; rendered and compared with nomination photos/text. Held pending independent re-judge; no score claimed.

## Judge reviews

# Judge review — 66000016 Wanton-Lyman-Hazard House (Newport tranche N2, independent judge)

Final scores: 4/3.5/3/2.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Mammoth central chimney is a squat near-black box; coved cornice is a thick white band
footprintProblem: none

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.

Method: candidate.gltf sha256 verified equal to rounds/stage-3.gltf. Read README match/evidence and nomination Section 7/photos in cache-newport-2 (RIHPHC substitutions where NPS pdfhost was placeholder). Own z-buffer renders at azimuths 0/90/180/270 in cache-newport-2/judge-renders/66000016-judge.png, compared with photos; 66000014/66000015 rendered first by judge (sculptor renders had timed out). Regression/detail check: window regularity, silhouette vs text/photos, invented features.

## Identity / match
Identity confident: polygon overlap 1.00, 127.5 m2 footprint, modelled 15.6 m front with rear lean-to matching photo/text; second candidate rightly rejected.

## Justification
Steep gable, two-storey five-bay front with door right of centre, two-bay ends, rear two-storey lean-to and regular sash match 1974 photos well. Materials/features hold it back: chimney should be tall brick with pilastered top (photo) but is short accent-black, foundation also black instead of stone, wall is generic taupe-beige weatherboard, huge plaster coved cornice is a plain thick band wrapping ends, door pediment/pilasters are a slab, lean-to rear openings sparse/inferred.

## Stage-5 fix list
- Tall brick chimney with pilastered cap; stone-grey foundation.
- Coved cornice profile on front only as documented; door pediment + plain pilasters.
- Weatherboard colour from evidence (not beige), verify lean-to openings against rear photo.

## Stage-5 re-judge — 66000016 Wanton-Lyman-Hazard House (Newport tranche N2, independent re-judge, 2026-12-31)

Final scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Coved cornice still reads as a thick white band and glazing is low-contrast dark grey against grey weatherboard
footprintProblem: none

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.
Method: candidate.gltf sha256 67763b4a5c4049fb... verified equal to rounds/stage-5.gltf; stage-1/2/3/5 present, README stage-5 notes present. Read JUDGE history/fix list, README evidence/match, nomination Section 7/photos in cache-newport-2. Own z-buffer renders az0/90/180/270, stage 3 (top) vs stage 5 (bottom), in cache-newport-2/judge-renders/66000016-stage5-rejudge.png; regression/detail check vs stage 3 (window regularity, silhouette, invented features). Re-judge only; no sculpt/README edits.

Fix completeness: squat near-black chimney replaced by mammoth brick central chimney with pilastered cap and flue pots, stone-grey foundation, weatherboard grey (not beige), door pediment/plain pilasters, lean-to rear upper windows and labelled inferred rear door all present. Incomplete: stepped cove profile does not read - cornice remains a plain thick band on the front, chimney cap is broad/flat, door is brown-red. Regression vs stage 3: massing/openings regularity retained (steep gable, five-bay front, door right of centre, two-bay ends, rear lean-to); glazing contrast slightly lower but windows remain readable with trim. Identity/footprint confident, FP 4. Passes bar.
