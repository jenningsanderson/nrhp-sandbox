---
nrhp_ref: '88002085'
name: Holden--Leonard Mill Complex
state: vermont
county: Bennington
city: Bennington
address: 160 Benmont Ave.
gers_id: b250de85-c792-422f-abfe-7543150f13d2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Transverse cross-blocks,
  division strips, corbeled eaves, regular sash banks and the rebuilt arched/belfried bell tower improve
  readability over the stage-3 generic masses; still held because the model still fills the merged 10,048m2
  complex footprint at about 116x155m for 28 buildings, Big Mill's documented 53x227ft form and the seven-story
  tower are not readable as such in the render, and sub-mass identity remains approximate.
lon: -73.20288432000001
lat: 42.884566622
eave_height_m: 15.0
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002085.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002085.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002085
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Transverse cross-blocks,
    division strips, corbeled eaves, regular sash banks and the rebuilt arched/belfried bell tower improve
    readability over the stage-3 generic masses; still held because the model still fills the merged 10,048m2
    complex footprint at about 116x155m for 28 buildings, Big Mill's documented 53x227ft form and the
    seven-story tower are not readable as such in the render, and sub-mass identity remains approximate.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  - 2.0
footprint_problem: merged complex footprint (10,048m2, 51 verts) includes 28 buildings; Big Mill + representative
  mill masses modelled, sub-mass identity approximate
sculpt: sculpt.py
anchor:
  lon: -73.20288432000001
  lat: 42.884566622
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000330000004432e4d8fa4c52c02f8be4863a714540bb37d08dfa4c52c0069fe6e44571454098bad001ee4c52c0c5f70f33457145404b091c64ed4c52c0f47bac2a4571454063efc517ed4c52c0a77114c55071454039d21918f94c52c0ad5c5e6f51714540e0b7c60cf94c52c0a67f492a53714540507e41c1fb4c52c064ecdf50537145403e586bcdfb4c52c08910b2875171454067333d17fc4c52c0dc0e0d8b51714540c0649934fc4c52c0de7cd92c4d714540a273c817fe4c52c00e2f88484d714540dd747055fe4c52c01381ea1f4471454017563bd4004d52c013affc4344714540bef6cc92004d52c0de9046054e714540524e0f65034d52c05b3c612e4e71454028147d99034d52c083a62556467145408ef62e94024d52c00c2e0c47467145404630c4a0024d52c0fb9a406c44714540da59f44e054d52c04ec7ad9344714540276a696e054d52c0399787f13f71454052dbe10a034d52c0cd284cce3f714540c96a042c034d52c017d34cf73a71454080b56ad7044d52c0f486a00f3b714540c2e9132f054d52c0d1ad7c3b2e714540ecde8ac4044d52c02ab1c6342e71454045f9ddcf044d52c0073d409c2c714540dbef9aa1024d52c05a0d897b2c71454028e906af024d52c02c05ee8a2a7145400b49c1ae014d52c0b58cd47b2a714540fa563552004d52c0c196b2672a714540d6dc7646004d52c04f7974232c714540c5460f32ff4c52c0434184132c71454030e35c79ff4c52c0fb57fbe0217145402c4c3a25fb4c52c0a1f88c9f2171454068aca2e4fa4c52c06118b0e42a71454071845671f44c52c0f04861832a71454060a9d326f34c52c0911216702a7145402a204839f34c52c0f2de07d6277145409b79cd06f44c52c01559c6e127714540e8723914f44c52c06ad322ec25714540dd54ee4ff34c52c0db183be1257145409baa7b64f34c52c0365607e52271454067b796c9f04c52c077e970be2271454049e6a26bf04c52c0e7a15b54307145404aaa0029fb4c52c0c912e7f23071454014c550f3fa4c52c001b15bba38714540d34b8c65fa4c52c0c5f4ceb2387145406e10525cfa4c52c08904f8133a714540e5716259fa4c52c0898e2e803a7145404432e4d8fa4c52c02f8be4863a714540
  bbox:
  - -73.2034565
  - 42.8838386
  - -73.201971
  - 42.8853551
publishable: false
---

# 88002085 — Holden--Leonard Mill Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 60b3fed354805444847ef75069637b69), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- Mill complex of 28 mostly brick gable/flat-roofed buildings connected to central core dominated by 'Big Mill', 4.5 stories, 53x227ft (Sec.7).
- Stair/bell tower centred on Big Mill east facade rising equivalent of seven stories to elaborate belfry; corbeled eaves shared by 19th-century buildings; hundreds of large wood sash.

## Match decision

matched score 144.4, point-in-footprint, exact name, polygon-overlap 0.98. Footprint problem: merged complex footprint (10,048m2, 51 verts) includes 28 buildings; Big Mill + representative mill masses modelled, sub-mass identity approximate.
Anchor = footprint ring vertex-mean (-73.20288432000001, 42.884566622), never the NRHP point.
Eave 15.0m, total 24.0m; Overture height 21.4.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.40/5** (massing_roof 2.0,
openings_bays 2.5, features 2.5, materials_color 3.0,
footprint_fit 2.0). Largest discrepancy: Big Mill mass is ~46x147m filling the merged 10,048m2 complex footprint vs documented 53x227ft (16x69m); only 3 generic masses stand for 28 buildings and the seven-story stair/bell tower with elaborate belfry is a plain slab with pyramid cap.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Big Mill no longer one 46x147 m slab: transverse gabled cross-blocks and recessed dark division strips break the merged complex into readable mill buildings of varied height/roof (gable and flat), corbeled eaves bands added, regular large sash banks on the long faces, and the seven-story stair/bell tower rebuilt with arched openings on all faces, corner pilasters, cornice/balustrade band, open belfry columns and a steeper pyramid cap with finial. Sub-mass identity in the merged footprint remains approximate and flagged.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 60b3fed354805444847ef75069637b69). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
