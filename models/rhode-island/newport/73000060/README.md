---
nrhp_ref: '73000060'
name: Tillinghast, John, House
state: rhode-island
county: Newport
city: Newport
address: 142 Mill St.
gers_id: 4b3c1546-8716-441c-8208-73e16bceb5b2
overture_version: 3
status: finished
lon: -71.3096291
lat: 41.486205
eave_height_m: 6.8
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000060
sculpt: sculpt.py
anchor:
  lon: -71.3096291
  lat: 41.486205
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000006b532b02d2d351c0a1d0fc7b3abe444000581d39d2d351c04258326c39be44402bcc310fcfd351c007d0effb37be444061890794cdd351c045e91c4d3fbe444090d6bdbacfd351c086ec174740be4440f5b23742d0d351c0bd395cab3dbe44400c512a86d0d351c00562235a3cbe4440b38f5f89d1d351c0ffe66ad03cbe44409576b4bbd1d351c0bee36fd63bbe44408fe4f21fd2d351c0234dbc033cbe4440e8436161d2d351c0b86eefbf3abe44409a61fe65d2d351c0063a49a93abe44406b532b02d2d351c0a1d0fc7b3abe4440
  bbox:
  - -71.3097167
  - 41.4860835
  - -71.3094225
  - 41.4863366
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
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

# 73000060 — Tillinghast, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate), `stage-5.gltf`
(judge-fix round). Stage-5 = candidate (sha256[:16] ca6b77c557c63da9), verified
standalone 2026-12-31 (no-argument run, exit 0; candidate byte-identical to
`rounds/stage-5.gltf`). Facade renders (S/E/N/W + iso) compared with
nomination photos/text. **Sculptor fix round only — awaiting independent
re-judge; no score claimed.**

## Stage-5 fix round

- NE observatory and west glazed porch rebuilt as framed glazing (light frame mass, proud mullioned panels on every face) at reduced bulk, no longer oversized dark solids; rear-ell east/west/north and blank west main walls fenestrated at the documented regular rhythm (unseen-elevation placement is inference, labelled as such); two internal chimneys enlarged as corbelled brick stacks; south porch given four columns, rails and pediment, corner pilasters and dentilled cornice strengthened, stone basement differentiated in grey.
- Systemic: explicit baseColorFactor palette (wall/roof+glazing/accent/trim
  slots documented in `sculpt.py`), panelized walls, proud thin-framed
  glazing with bars at documented scale, valid texture label. GERS,
  footprint and anchor unchanged.

## Evidence (nomination Section 7 read; photos viewed)

- 1760 timber-framed 2.5-storey house on stone basement, beaded clapboarding, decked hipped roof, two internal chimneys; Colonial Revival triangular-pedimented Corinthian entrance porch with iron railings on south front; 2/2 sash in protruding frames, lower capping cornices; three dormers with heavy triangular pediments in south front; panelled Tuscan corner pilasters, modillion/dentil eaves cornice with frieze band; north-east extension topped by glazed observatory, 2.5-storey rear ell running north, glazed porch on west side. Photos viewed are interiors; exterior from Section 7.

## Match decision

Chosen named candidate score 34.8 at 24.5 m, area 365 m2, name 'John Tillinghast House'; nearer 22 m2 and 18 m2 sheds rejected as too small for the documented 2.5-storey house with rear ell.
Chosen GERS 4b3c1546-8716-441c-8208-73e16bceb5b2 (Overture version 3, score 34.8, distance 24.5 m, area 364.7 m2).
Anchor = footprint ring vertex-mean (-71.30962908, 41.48620496), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor palette, panelized
   walls (1.0 m), proud openings, coherent glazing grids in `sculpt.py`.
   Eave 6.8 m / total 9.8 m from documented 2.5 storeys on stone basement; Overture height 7.3 m is below hip ridge.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; colours not documented in text are labelled inference in the
evidence/match notes. Held, publishable false, awaiting independent judge.

## Judge reviews

# Judge review — 73000060 Tillinghast, John, House

Independent critical judge (Newport tranche N7; did not sculpt). Read repo-root
SKILL.md fresh. Scored stage-3 candidate against README evidence, nomination
Section 7 and photos in cache-newport-7 (interior-only photos noted where applicable;
exterior from text) and own facade z-buffer renders `cache-newport-7/judge-73000060.png`
(az 0/90/180/270 + iso). Candidate sha256
cd3a77a8d480e1e925770e1726775051f039e6ef390a209fabdc965c5204c0e2 = rounds/stage-3.gltf (verified). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Final scores: 3.5/3.5/3.0/3.0/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Glazed NE observatory renders as an oversized near-black solid box and the rear-ell/west elevations are largely blank, weakening the documented extensions
footprintProblem: none

## Identity assessment

Named candidate (34.8, 24.5 m, 365 m2, 'John Tillinghast House'); nearer sheds correctly rejected. Identity accepted; footprint_problem none, anchor unverified.

## Per-category justification

- Massing/roof: 2.5-storey main block, decked hip, rear ell and NE extension read correctly; observatory mass too dominant, chimneys undersized stubs.
- Openings/bays: south 2/2 rhythm and three pedimented dormers present; rear ell long wall and parts of west/east elevations blank or sparse against documented regular fenestration.
- Features: entrance pediment present but Corinthian porch/iron railing, Tuscan corner pilasters and modillion/dentil cornice only weakly suggested; glazed observatory and west glazed porch are dark solid boxes, not glazing.
- Materials/color: explicit palette wall [0.92,0.88,0.76], roof [0.32,0.33,0.36], trim [0.97,0.95,0.90] is plausible inference (text gives clapboard/stone, no colour); stone basement barely differentiated.
- Footprint fit: model follows named footprint plan/orientation including ell; no inflation beyond footprint.

## Regression/detail check

No blank/shard geometry; window rhythm regular where placed (defects are scale/omission, not irregular overlapping complexity). Silhouette features checked against text/photos as noted; invented features flagged above.

## Stage-5 fix list

1. Rebuild observatory/west porch as framed glazing (light mullions, translucent-value panels), reduce observatory bulk.
2. Fenestrate rear-ell and blank side walls at documented rhythm; enlarge two internal chimneys to brick stacks.
3. Strengthen south porch columns/pediment and corner pilasters/cornice band; differentiate stone basement.

## Independent re-judge — stage-5

Independent critical re-judge (Newport N7 stage-5; did not sculpt or fix).
Read repo-root SKILL.md and README stage-5 fix round; candidate.gltf verified
byte-identical to rounds/stage-5.gltf (sha256 ca6b77c557c63da962e6bf3590d1c1863821b1fb3ec4f3c1b7f21c3050386932). Own per-pixel z-buffer
facade renders (S/E/N/W + isoSE/isoNW, texture-sampled) in
cache-newport-7/rejudge-73000060.png (+ -crop, stage-3 iso for regression),
compared with nomination text/photos in cache-newport-7. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Re-judge scores: 3.5/4.0/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Chimneys remain short squat stacks on the decked hip and the south Corinthian porch/pilasters read small at facade scale, though the observatory defect is fixed
footprintProblem: none

- Massing/roof: 2.5-storey main block, decked hip, north rear ell and reduced NE observatory read correctly in all facades.
- Openings/bays: south 2/2 rhythm + three pedimented dormers; rear-ell E/W/N and west main walls now fenestrated at a regular documented rhythm (unseen placement inference, labelled in README); no blank elevations remain.
- Features: NE observatory and west glazed porch are now framed glazing — light mullioned frames with dark panes on every face, no longer oversized near-black solids; south porch columns/pediment/rails, corner pilasters and dentilled cornice legible; two brick chimneys present but short.
- Materials/color: clapboard is a valid plain_texture kind and courses render on walls; wall [0.92,0.88,0.76], roof/glazing [0.34,0.38,0.42], brick accent and grey stone basement differentiated and plausible (text gives materials, no colour; photos interior-only).
- Footprint fit: named footprint plan/orientation incl. ell followed, GERS/anchor unchanged, no inflation.
- Regression/detail: vs stage-3 iso, observatory/porch glazing and side fenestration improve without irregular/overlapping openings; window rhythm regular, no invented silhouette features.
