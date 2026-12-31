---
nrhp_ref: '88002051'
name: Yester House
state: vermont
county: Bennington
city: Manchester
address: West Rd.
gers_id: 763be052-1ccd-41e8-b0f9-524a19837962
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Both half-octagonal
  east pavilions with French doors, widened central block, paired-column west entrance, swan's-neck east
  pediment and pilastered French windows address the stage-3 missing-pavilion/entrance discrepancy with
  symmetric hyphen/ell massing retained; still held because identity remains a reassignment among campus
  buildings, pavilions read as small low boxes, hyphen/ell wings are largely blank, and central-block
  fenestration is sparse.
lon: -73.08051347058824
lat: 43.17733742058823
eave_height_m: 8.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002051
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Both half-octagonal
    east pavilions with French doors, widened central block, paired-column west entrance, swan's-neck
    east pediment and pilastered French windows address the stage-3 missing-pavilion/entrance discrepancy
    with symmetric hyphen/ell massing retained; still held because identity remains a reassignment among
    campus buildings, pavilions read as small low boxes, hyphen/ell wings are largely blank, and central-block
    fenestration is sparse.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: identity reassigned among Southern Vermont Arts Center buildings by documented overall
  dimensions (48m long, 11.2m high); top candidate e62d53cf rejected as another campus building; east
  pavilions not distinct in footprint
sculpt: sculpt.py
anchor:
  lon: -73.08051347058824
  lat: 43.17733742058823
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002300000064ffe153254552c03efdb15aaa964540052bf3fb234552c001b4f7f3b7964540946c7539254552c084921337b89645408e7e8f55254552c096cff23cb8964540bde5eac7264552c03c28cd8bb89645405df4baea264552c078e45993b8964540285426eb264552c0fb66518eb8964540f2b391eb264552c0a868f68ab8964540286b2ffd264552c013c3c4d5b79645404be5ed08274552c0193e7d5fb796454093d96a20274552c0ea77616bb6964540a5164a26274552c0ccd47f31b6964540e0d2d62d274552c0bb3b7ce3b5964540dab6de25274552c0673d21e0b5964540571dde18274552c0eabf18dbb596454010577325274552c020bf6d5cb5964540f814a529274552c091d6732db59645406988cf42274552c03f96992db49645407bc5ae48274552c0cef45cf0b3964540c2b92b60274552c0f22c9cffb2964540fe75b867274552c00a1346b3b2964540e64af37d274552c01004c8d0b19645408126c286274552c0b1715875b19645403f7c4f9b274552c02fdbf3a1b096454004d7cba5274552c0ed8f4138b096454098adabb8274552c0e271f673af964540d46938c0274552c0fa57a027af964540bc3e73d6274552c000492245ae964540571a42df274552c0367689eaad9645401570cff3274552c0b3df2417ad964540daca4bfe274552c0ddd49bacac96454039019711284552c0d2b650e8ab9645405d7b551d284552c019f3846fab9645404b557f29284552c0e4b1b0f1aa96454064ffe153254552c03efdb15aaa964540
  bbox:
  - -73.0805763
  - 43.1770738
  - -73.0803213
  - 43.1775078
publishable: false
---

# 88002051 — Yester House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 086809bd7cc925747551ca5a06ccf2e9), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 1917-18 Colonial Revival house, 30+ rooms: 2.5-story eaves-front gable-roofed central block 66x41ft flanked symmetrically by hyphen (16x25ft) and ell (25x39ft) wings, white wide clapboards, slate roofs (Sec.7).
- Two 1-story flat-roofed half-octagonal pavilions east; paired columns/entablature at west entrance, swan's-neck pediment east entrance, pilastered window surrounds, multi-light French doors/windows.

## Match decision

reassigned within NRHP polygon by size/height/programme; assumptive, flagged for judge. Footprint problem: identity reassigned among Southern Vermont Arts Center buildings by documented overall dimensions (48m long, 11.2m high); top candidate e62d53cf rejected as another campus building; east pavilions not distinct in footprint.
Anchor = footprint ring vertex-mean (-73.08051347058824, 43.17733742058823), never the NRHP point.
Eave 8.4m, total 11.2m; Overture height 11.2.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.10/5** (massing_roof 3.5,
openings_bays 3.0, features 2.5, materials_color 3.5,
footprint_fit 3.0). Largest discrepancy: Symmetric hyphen/ell wings read, but both 1-story half-octagonal east pavilions are missing, central block is short (13m vs 66ft), and swan's-neck pediment, paired-column entrance, pilastered surrounds and multi-light French doors are absent; identity reassigned among campus buildings, assumptive.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Both missing 1-story flat-roofed half-octagonal east pavilions added with multi-light French doors, central block widened toward its documented 66ft length (still constrained by the hyphen wings in the merged footprint), paired columns + entablature at the west entrance, swan's-neck pediment arms and finial over the east entrance, and pilastered surrounds with mullioned French windows on the west front. Identity remains the flagged reassignment.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 086809bd7cc925747551ca5a06ccf2e9). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
