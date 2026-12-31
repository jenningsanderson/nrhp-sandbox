---
nrhp_ref: '77000024'
name: Beavertail Light
state: rhode-island
county: Newport
city: Jamestown
address: Beavertail Rd.
gers_id: 01a0ff9e-c0e0-4343-b6f8-8be663698bd9
overture_version: 2
status: finished
lon: -71.399499
lat: 41.4494618
eave_height_m: 12.4
total_height_m: 15.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000024.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000024
sculpt: sculpt.py
anchor:
  lon: -71.399499
  lat: 41.4494618
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001900000044b467e091d951c01a6ec0e787b944406240400892d951c0c1841b3a87b94440b69d5b8d91d951c091a45afa86b94440b689eeb490d951c05059a89086b94440922639bb90d951c0f7274c7386b944406ec383c190d951c0c7759d5786b9444092544bdf90d951c056783cd285b94440033e3f8c90d951c0b04d74a785b944401667b1b98fd951c0b0c33d3b85b9444028a72cf98ed951c0d8648d7a88b94440995f72488fd951c096d123a188b94440f7a68efa90d951c0ae275f7589b944406803b00191d951c001f8a75489b94440b62a2e3391d951c0ddabfb6c89b9444009b3bfa291d951c0a85082a389b944405cc823b891d951c0a24b93ad89b94440fd7acf9291d951c0d1b58a598ab944403831242793d951c07193ac1e8bb944400e81c8c793d951c0a884cc3a88b9444014ff1c8b92d951c08552c59e87b944405692866492d951c04f9b278d87b944408b04094092d951c0afa3607c87b944409d13d62192d951c031dea00788b944409de5c3fd91d951c0fc2603f687b9444044b467e091d951c01a6ec0e787b94440
  bbox:
  - -71.3996448
  - 41.4493784
  - -71.3993514
  - 41.4495581
publishable: true
held_reason: null
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 8b075a58-4dd3-432c-b672-f881934a7d01
  judge_agent: e4972ab2-78fd-4f94-b085-f3a31f26e375
  fix_agent: 5b4c3f3c-ae3e-4cf8-b4d9-3a3fbb14dbab
  rejudge_agent: 2cd07ea6-939f-4e85-aa03-bfd0a5c31392
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000024 — Beavertail Light

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate), `stage-5.gltf`
(judge-fix round). Stage-5 = candidate (sha256[:16] 94b90e6995267da7), verified
standalone 2026-12-31 (no-argument run, exit 0; candidate byte-identical to
`rounds/stage-5.gltf`). Facade renders (S/E/N/W + iso) compared with
nomination photos/text. **Sculptor fix round only — awaiting independent
re-judge; no score claimed.**

## Stage-5 fix round

- Circular galleries added at lantern room and lantern: round decks with posts and two rail bands, legible in facade renders; keeper-house openings recoloured boarded grey with granite sills and dwellings white stucco, green reserved for lantern-room/lantern glazing only; quoined tower corners, three documented tower openings verified (west ground, north top, south halfway), oil ell connected to tower. Tower/lantern height remains inferred, flagged; one-of-several footprint problem unchanged.
- Systemic: explicit baseColorFactor palette (wall/roof+glazing/accent/trim
  slots documented in `sculpt.py`), panelized walls, proud thin-framed
  glazing with bars at documented scale, valid texture label. GERS,
  footprint and anchor unchanged.

## Evidence (nomination Section 7 read; photos viewed)

- 1856 tower ten-foot-square straight-sided rock-faced grey granite, quoined corners, unpainted; three window openings (west ground, north top, south halfway); iron lantern room and lantern decagonal, circular galleries, green glazed lantern; one-storey gable oil ell c.13 ft square north of tower connecting keeper's house; keeper's house 1856 two-storey hip-roofed c.25x31 ft, one-storey gable ell 16x17 ft west, assistant keeper's house 1898 two-storey hip c.25x31 ft attached west, axes perpendicular, keeper axis E-W; dwellings brick stuccoed painted white, granite sills painted grey, openings boarded at nomination. Photo captions confirm assistant/tower/keeper/signal relationship.

## Match decision

Chosen 'Beavertail Lighthouse Museum' candidate score 63.3 at 24.9 m, area 224 m2 (merged keeper/assistant/oil-room/tower-arm complex; one of 5 contributing buildings). Named 'Beavertail Light' tower-only footprint (20 m2, score 58.9) and aquarium/signal candidates rejected as single components; documented tower + keeper houses modelled within merged footprint, signal house/garage excluded, one-of-several.
Chosen GERS 01a0ff9e-c0e0-4343-b6f8-8be663698bd9 (Overture version 2, score 63.3, distance 24.9 m, area 223.7 m2).
Anchor = footprint ring vertex-mean (-71.39949904, 41.44946183), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor palette, panelized
   walls (1.0 m), proud openings, coherent glazing grids in `sculpt.py`.
   Tower shaft 12.4 m, lantern top 15.4 m (documented 10 ft square plan; height inferred for 1856 coastal tower, flagged); keeper eave 6.2 m two storeys.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; colours not documented in text are labelled inference in the
evidence/match notes. Held, publishable false, awaiting independent judge.

## Judge reviews

# Judge review — 77000024 Beavertail Light

Independent critical judge (Newport tranche N7; did not sculpt). Read repo-root
SKILL.md fresh. Scored stage-3 candidate against README evidence, nomination
Section 7 and photos in cache-newport-7 (interior-only photos noted where applicable;
exterior from text) and own facade z-buffer renders `cache-newport-7/judge-77000024.png`
(az 0/90/180/270 + iso). Candidate sha256
281928d2f152fd31d0d661a4f29d6b6d688563ea6647fe5946705f98f07d8075 = rounds/stage-3.gltf (verified). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Final scores: 3.5/3.0/3.0/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Circular galleries around decagonal lantern are not legible and all keeper-house openings are green, importing lantern colour into dwellings
footprintProblem: one-of-several

## Identity assessment

Identity accepted: chosen 'Beavertail Lighthouse Museum' 63.3/224 m2 merged keeper/assistant/oil-room/tower complex contains documented components; tower-only 20 m2 named candidate correctly rejected as single component. One of 5 contributing buildings, signal/garage excluded, footprint_problem one-of-several. Tower height inferred (shaft 12.4 m/top 15.4 m) flagged, plausible for 1856 coastal tower but unverified.

## Per-category justification

- Massing/roof: square straight granite tower, decagonal green lantern, oil ell and two hip-roofed keeper houses at perpendicular axes read clearly; tower appears detached in some views, keeper side walls blank.
- Openings/bays: tower west ground/south halfway openings present, north top not clear; keeper fenestration regular but boarded-at-nomination openings shown as green glazing.
- Features: green lantern present; circular galleries, quoined corners, iron lantern-room detail and granite sills weak/absent.
- Materials/color: explicit granite wall [0.55,0.55,0.54], roof [0.22,0.23,0.25], white trim [0.95,0.94,0.90], green accent [0.14,0.30,0.28]; accent misapplied to all openings, white stucco dwellings read grey.
- Footprint fit: components modelled within merged footprint, excluded buildings flagged, no inflation beyond complex.

## Regression/detail check

No blank/shard geometry; window rhythm regular where placed (defects are scale/omission, not irregular overlapping complexity). Silhouette features checked against text/photos as noted; invented features flagged above.

## Stage-5 fix list

1. Add circular gallery decks/railings at lantern room and lantern, quoined tower corners; verify three tower openings (west ground, north top, south halfway).
2. Recolour keeper openings dark/boarded, dwellings white stucco; reserve green for lantern glazing.
3. Connect oil ell/tower/keeper junction legibly; label tower height inferred in README fix round.

## Independent re-judge — stage-5

Independent critical re-judge (Newport N7 stage-5; did not sculpt or fix).
Read repo-root SKILL.md and README stage-5 fix round; candidate.gltf verified
byte-identical to rounds/stage-5.gltf (sha256 94b90e6995267da77f2afb8a4b0b25a528685cbfba93fb201bfb5c16376ea5b0). Own per-pixel z-buffer
facade renders (S/E/N/W + isoSE/isoNW, texture-sampled) in
cache-newport-7/rejudge-77000024.png (+ -crop, stage-3 iso for regression),
compared with nomination text/photos in cache-newport-7. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Quoined tower corners render as over-white protruding blocks and tower/lantern height remains inferred and unverified
footprintProblem: one-of-several

- Massing/roof: square straight granite tower, decagonal lantern room/lantern, oil ell connected to tower, two hip-roofed keeper houses at perpendicular axes; relationship matches photo captions, signal/garage excluded.
- Openings/bays: three documented tower openings present (west ground, north top, south halfway); keeper openings regular and recoloured boarded grey/dark with granite sills — green now reserved for lantern glazing only.
- Features: circular galleries at lantern room and lantern now legible — round decks with posts and two rail bands in facade and iso views; quoined corners present but too white/prominent.
- Materials/color: stone is a valid plain_texture kind and tower coursing renders; grey granite tower, white stucco dwellings, dark roofs, green lantern photo/text-consistent.
- Footprint fit: documented tower+keeper complex modelled within merged footprint, one of several contributing buildings; one-of-several correctly retained, anchor unverified, height inferred flagged.
- Regression/detail: vs stage-3 iso, galleries/keeper colour/quoins improve; openings regular, no invented silhouette features.
