---
nrhp_ref: '79003256'
name: McDowell County Courthouse
state: west-virginia
county: mcdowell
city: Welch
address: Wyoming St.
gers_id: 730c2401-55a1-4083-bc01-b7f04559c844
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.584134603125
lat: 37.432611471875
eave_height_m: 10.0
total_height_m: 18.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003256.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003256.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003256
anchor:
  lon: -81.584134603125
  lat: 37.432611471875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002100000004882760606554c09509641b5db74240b189cc5c606554c0e70187ab5eb74240106157ee606554c05342b0aa5eb742403ae004f0606554c0f34de4935fb74240ce9fdbf0606554c046d6750360b7424045741948616554c01c57c80160b742402d324b4c616554c0aa679ce161b742402d324b4c616554c0099ee7f461b74240b629c35d626554c08c20dfef61b74240aa08dc5f626554c0986c3cd862b7424045a22b6c616554c0802a6edc62b74240b0f95d7d616554c0ab1a29006bb742407b59c97d616554c0dbfae93f6bb742401ad2f24d646554c0f941a7316bb74240af7ac03c646554c09e712bce62b74240a4175a42636554c01bef33d362b742400f588341636554c098e2056c62b74240af384140636554c00fa3d6ea61b74240c1b79f42646554c09225cee561b74240d9f96d3e646554c0a5deaef25fb7424050b7a283646554c07c5f01f15fb742403259dc7f646554c0f4812e2b5eb74240b5dbd37a646554c072c3efa65bb74240626a4b1d646554c09c429da85bb74240af4cae18646554c020e5716259b742401a8dd717646554c097d3540559b742405c4e5315646554c0d9243fe257b74240e63dce34616554c0509d58f157b742408d3a843b616554c066d3b6065bb74240ec59c63c616554c013bbb6b75bb7424034c40ce8606554c03c3a64b95bb74240bd62fcea606554c0004a8d1a5db7424004882760606554c09509641b5db74240
  bbox:
  - -81.5842599
  - 37.4323695
  - -81.5840065
  - 37.4329605
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003256 — McDowell County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, held pending re-judge).
Render in `render.png`.
Stage 5 fix round (McDowell HELD, JUDGE.md fixes, cache-wv7 evidence re-checked): Square 3-story tower rebuilt projecting at the NE corner, clear of the annex/connector, with pyramidal roof and finial, paired windows, clock faces and louvered belfry openings with grille strips on all four elevations; intersecting truncated hip roofs with flat decks; west and south wall dormers with circular windows and gable finials; windows paired throughout (flat-headed below, arched above); dentil cornice rows, rock-faced course lines and corbeled chimney caps. Total height raised to 18.8 m in sculpt.py/README so the tower reads; later additions in the merged footprint remain flagged, not modelled as original fabric. `rounds/stage-5.gltf` = `candidate.gltf`, pending independent re-judge; fixer did not judge.

## Evidence

1893-94 Romanesque Revival courthouse, 90x56 ft rectangular 2.5-story native rock-faced stone block, square 3-story tower at NE corner with pyramidal roof, clock faces and louvered belfry, intersecting truncated hip slate roofs, wall dormers with circular windows and gable finials, west entrance recessed under Byzantine columns supporting balustraded architrave, paired double-hung windows flat-headed first floor and arched second, stone dentil cornice, three tall square corbeled chimneys; 1909 north annex same materials joined by porte-cochere connector. Section 7 + Photos viewed (rock-faced stone tower/entrance). Later stone-veneered additions in footprint not modelled in detail.


## Match decision

Top candidate score 53.6, exact name, dist 11.4 m, 1041.9 m2 merged original+annex+later additions. Accepted, flagged merged/partial.
Anchor = footprint ring vertex-mean (-81.584134603125, 37.432611471875),
never the NRHP point [-81.58396840599994, 37.43271621500003]. Footprint 1041.9 m2,
dist 11.4 m, score 53.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name McDowell County Courthouse. Footprint problem: merged: original+1909 annex+later additions in one footprint.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.0 m, total 18.8 m. Eave 10.0 m / total 18.8 m (tower, stage-5 raised) from 2.5 stories + 3-story tower photo proportion; Overture height 12.88 m is between eave and tower top.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Stage-5 fix applied per JUDGE.md; held pending independent re-judge. Fixer did not judge; JUDGE.md and county index unchanged by this round.

## Judge reviews

# JUDGE — 79003256 McDowell County Courthouse

Independent judge (did not sculpt). Evidence: nomination Text Section 7 and Photos in cache-wv7 (1893-94 Romanesque Revival 90x56 ft 2.5-story rock-faced stone block, square 3-story NE tower with pyramidal roof, clock faces and louvered belfry, intersecting truncated hip slate roofs, wall dormers with circular windows and gable finials, recessed west entrance under Byzantine columns with balustraded architrave, paired windows flat-headed below and arched above, dentil cornice, three corbeled chimneys, 1909 north annex joined by porte-cochere connector); README, render.png and sculpt.py inspected, geometry not edited. Triangular shards in the render are a painter's-algorithm artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Original block, annex and connector present at roughly documented size, but roofs are full hips not intersecting truncated hips and the tower is embedded between the blocks so its pyramidal top barely reads in the render. |
| Openings/bays | 3.0 | Flat-headed first floor and arched second floor correct in kind, but windows are single wide units, not the documented pairs; tower openings lack clock faces and belfry louvers. |
| Features | 3.0 | Entrance columns, balustrade, dormer discs, cornice band, porte-cochere columns and three chimneys present; dentils, finials, clock faces and ornate belfry grilles are token/absent. |
| Materials/color | 3.5 | Tan-grey ashlar stone with slate-grey roofs is the right palette; rock-faced texture contrast is low. |
| Footprint fit | 2.5 | Exact name at 11.4 m, but the 1041.9 m2 footprint merges original, 1909 annex and later additions; model volumes approximate only part of it. |

Final scores: 3.0/3.0/3.0/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: The signature square tower does not read as a 3-story NE-corner tower with clock faces and louvered belfry — it is swallowed between the two hip-roofed blocks.
footprintProblem: too-big

Specific fix instructions:
- Move/raise the tower to the NE corner as a clearly projecting square 3-story volume with pyramidal roof, clock faces and louvered belfry openings on four elevations.
- Truncate/intersect the hip roofs, put wall dormers with circular windows and finials on west and south elevations, and pair the double-hung windows.
- Strengthen dentil cornice and corbeled chimney caps; keep later additions flagged, not silently modelled as original fabric.
- Regression/detail pass: arched/flat-headed rhythm regular, no spire/statue-type error beyond the tower legibility above; no prior judged round.

## Independent re-judge (stage 5)

Independent re-judge (did not sculpt/fix). Stage-5 candidate/render/README/sculpt.py inspected against prior JUDGE.md evidence and fix instructions; geometry not edited. Triangular shards are a painter's-algorithm render artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Truncated intersecting hips, annex/connector and raised tower improve legibility, though tower still reads small between blocks in render. |
| Openings/bays | 3.5 | Paired flat-headed/arched windows, clock faces and louvred belfry on four elevations now modelled. |
| Features | 3.5 | Wall dormers with circular windows/finials, dentils, corbelled chimney caps and entrance features present. |
| Materials/color | 3.5 | Tan-grey ashlar stone and slate roofs correct; rock-faced contrast low. |
| Footprint fit | 2.5 | 1041.9 m2 footprint still merges original, 1909 annex and later additions; model approximates only part. |

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Merged oversize footprint and tower still not dominant as the 3-storey NE-corner landmark.
footprintProblem: too-big

Specific fix instructions:
- Resolve/split the merged oversize footprint or document why modelled volumes cover it; strengthen the largest discrepancy above.
- Regression/detail pass: documented rhythm/silhouette checked against prior round; no new spire/statue-type error introduced.
