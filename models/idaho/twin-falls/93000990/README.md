---
nrhp_ref: '93000990'
name: Duquesne, Achille, House
state: idaho
county: twin-falls
city: Filer
address: 710 W. Midway
gers_id: 1f216b0c-3aaf-4c1c-8945-46dd52434d8a
overture_version: 4
status: finished
held_reason: null
lon: -114.6143515
lat: 42.571444
eave_height_m: 4.1
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000990.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000990.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000990
sculpt: sculpt.py
anchor:
  lon: -114.6143515
  lat: 42.571444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000007f0164850a75cc095ba641c2349454007f0164850a75cc03fc4060b27494540ca6fd1c952a75cc03fc4060b27494540ca6fd1c952a75cc095ba641c2349454007f0164850a75cc095ba641c23494540
  bbox:
  - -114.614428
  - 42.571384
  - -114.614275
  - 42.571504
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000990 — Duquesne, Achille, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1912 rock-faced cast-concrete-block house, irregular roofline, cast-stone lintels/sills, shingle roof, Gothic Revival surrounds in Queen Anne plan, diamond-shingle dormer surrounds S/E and south bargeboards, slender brick chimney centre of north hip, squared wrap-around flat-roof porch on fluted banded cast-stone columns, east broad plate window between columns + gabled dormer sash, south entry + plate window + gable sash in expanding Gothic bargeboard, shed dormers N/W hips, west plate window + narrow windows. Photos south/east/north.

## Match decision

score 37.9 (>=34), dist 2.1m, 12.5x13.3m outline matches house+porch.
Candidate 1f216b0c-3aaf-4c1c-8945-46dd52434d8a v4 score 37.9, dist 2.1m, area 166.4m2, height 4.394305229187012, evidence ['dist 2.1m']; score>=34.
Anchor = footprint ring vertex-mean (-114.6143515, 42.571444), never the NRHP point [-114.61445319099994, 42.571422674000075].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 4.1 m / total 8.6 m from nomination stories/dimensions and photo proportion.
Wall [0.82, 0.78, 0.7, 1], roof [0.38, 0.32, 0.28, 1], accent dark glass, texture ashlar — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Diamond shingle pattern/fluting not modelled; enclosed NW porch simplified. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Broad plate windows single-pane (no invented grids); south entry widened, south gable 1/1 sash added with expanding Gothic bargeboard and diamond-shingle dormer surrounds; grey rock-faced cast-block wall colour; slender brick chimney centred on north hip; shed dormers embedded into N/W hips with cheeks seated on the slopes.

footprintProblem: none
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Stage-6 fix (2026-12-31)

Stage-6 fix: walls back to light rock-faced cast-concrete block (stage-3 colour [0.82,0.78,0.70], stone texture) with white baseColorFactor so rendered colour matches (no texture x factor charcoal double-darkening), plain sash accent.

footprintProblem: none
Status remains HELD (capped ship) pending independent re-judge; JUDGE.md unchanged. `rounds/stage-6.gltf` is byte-identical to the no-argument `candidate.gltf`; rendered 4 azimuths z-buffered with texture x factor and regression-checked vs stage-5.

## Judge reviews

# 93000990 — Duquesne, Achille, House — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 3.5/3.0/3.0/2.5/4.0 = 3.2
Verdict: HELD
Largest discrepancy: Broad plate-glass windows are invented 3x2 grids and the south gable sash/Gothic bargeboard are missing.
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

Wrap-around flat-roof porch on columns, irregular hip/gable roof, east plate window and gabled dormer, and footprint fit are good. But cast concrete block reads as plain cream stucco, diamond-shingle dormer surrounds and expanding Gothic bargeboard are absent, south gable triangle is blank, entry door is a narrow slit, shed dormers N/W are boxy flat-capped blocks floating on the hips, and the slender brick chimney is an oversized cream stack. Roof mass dominates more than in photos.

## Fix instructions (next round)

- Single-pane plate windows; add south entry, gable 1/1 sash and Gothic bargeboard/diamond-shingle surrounds.
- Grey rock-faced block wall colour/texture; slender brick chimney centre of north hip.
- Embed shed dormers into N/W hips instead of applied boxes.

Final scores: 3.5/3.5/3/2.5/4 = 3.3
Verdict: HELD
Largest discrepancy: Wall colour regressed to charcoal against the light rock-faced cast-concrete block in photos.
footprintProblem: none
Final scores: 3.5/3.5/3/3.5/4 = 3.5
Verdict: PASS
Largest discrepancy: Porch columns are thin plain posts rather than fluted banded cast stone, and diamond-shingle dormer surrounds/Gothic bargeboard barely read.
footprintProblem: none
