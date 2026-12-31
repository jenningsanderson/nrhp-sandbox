---
nrhp_ref: '82000236'
name: Roosevelt School
state: idaho
county: ada
city: Boise
address: 908 E. Jefferson St.
gers_id: 984a4f26-f3d7-4400-9f0e-a2791ffe17e5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.18267303571429
lat: 43.60974207142857
eave_height_m: 8.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000236.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000236.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000236
sculpt: sculpt.py
anchor:
  lon: -116.18267303571429
  lat: 43.60974207142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000662e7079ac0b5dc0895c154d0cce45409c6f44f7ac0b5dc088e64bb90cce454089b9ff23ae0b5dc07e16f0d709ce454099b624acb20b5dc01de8a1b60dce4540d5d40d6fb10b5dc0a46318c110ce4540201e2edeb40b5dc091ecb6b013ce45408bfcfa21b60b5dc06979799510ce4540f6dac765b70b5dc0446f4caa11ce45408f3a9567b90b5dc071a47dbd0cce45403b5b9b21b00b5dc0a41820d104ce4540ff113c74b00b5dc0f2fd1e0604ce4540d6e07d55ae0b5dc070253b3602ce4540c79ba15daa0b5dc0534953f30bce45407ee60709ac0b5dc03bd33a600dce4540662e7079ac0b5dc0895c154d0cce4540
  bbox:
  - -116.1831912
  - 43.6094425
  - -116.1822733
  - 43.6099759
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000236 — Roosevelt School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical; no stage-4).
Status held: stage-5 fix built, awaiting independent re-judge. Stage-3 judge scores in JUDGE.md; no stage-5 score claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two-story brick and concrete flat-roofed school" "parapet roof and bands of large windows which extend across the facade on both the first and second stories" entrances at either end with segmental pediments, engaged Tuscan columns; small one-story 1946 addition. Photo view from west.

## Match decision

Point-in 984a4f26 v2 score90 dist0 area1721m2; outline merges main school, addition and yard-scale appendages, so main block and east addition inset with demoted plinth.
Anchor = footprint ring vertex-mean (-116.18267303571429, 43.60974207142857), never the NRHP point
(-116.18274523499997, 43.60986838500003).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -30° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 8.0 m / total 9.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.54, 0.32, 0.24, 1], roof [0.42, 0.4, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Window bands are plain sash units, no invented grid; interior court/rear simplified.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 3.00 HELD, cap too-big): facade window bands enlarged to ten large plain-sash units per floor with continuous sill/head bands; solid end-entrance blocks replaced by open piers, engaged columns, entablature and segmental-arch pediment with doors/windows on the recessed wall; main depth reduced. Candidate = stage-5; awaiting independent re-judge, no new score claimed.

## Judge reviews

# Judge — 82000236 Roosevelt School (stage-3)
Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Window bands are small, widely spaced plain units and end entrances are solid blocks; 47x24 m main block on merged 1721 m2 outline overstates depth.
footprintProblem: too-big
Evidence: NPS/photo: two-story brick/concrete flat-roof school, parapet, bands of large windows across facade both stories, segmental-pediment entrances at either end with engaged Tuscan columns, small one-story addition. Render: brick parapet mass, 8x2 front windows, end entries and addition present, but glazing does not read as continuous large bands and entry ensembles are solid. Cap too-big. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: End entrances are token pediment blocks without segmental pediments, Tuscan columns or dentilled entablature, on a merged oversized outline
footprintProblem: too-big
Candidate verified byte-identical to rounds/stage-5.gltf and rendered z-buffered with wall texture (mean [0.52,0.30,0.23]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Two-story flat-roofed brick school with parapet, continuous bands of large windows on both facade stories, concrete banding and the small one-story addition reads clearly against the NPS photo. Rear/side fenestration is sparse and the 1721 m2 merged outline with demoted plinth caps footprint fit at 2.
