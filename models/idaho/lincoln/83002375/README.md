---
nrhp_ref: '83002375'
name: Johnson, Quet, Farm
state: idaho
county: lincoln
city: Richfield
address: NW of Richfield
gers_id: 4fc0bf12-056c-4aeb-8032-7a2d7a9e925d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.16994805
lat: 43.09850595
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002375.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002375.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002375
sculpt: sculpt.py
anchor:
  lon: -114.16994805
  lat: 43.09850595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a6f8533edf8a5cc068a730009e8c454039af5692e18a5cc020e1c50c9e8c4540c8693e9de18a5cc0b70e69af998c454034b33b49df8a5cc0ffd4d3a2998c4540a6f8533edf8a5cc068a730009e8c4540
  bbox:
  - -114.1700204
  - 43.0984386
  - -114.1698757
  - 43.0985733
footprint_problem: one-of-several
publishable: false
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002375 — Johnson, Quet, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged HELD), `stage-5.gltf`
(judge fix round, = candidate). No stage-4 (judge gate scores stage 3).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

House two-story on high basement approx 32x40 ft, shingled gable roof close enclosed eaves, decorative gable shingles, pair of sash windows centred in each gable, yellow-brick trim corners/arches; front gable entrance offset left in round arch with curved pane/sidelights, window right, upper centred + wide window; right wall four first-floor windows + door, porch-patio wraps; left wall three basement, three first-floor, stair window, two upper. Barn separate behind house, not in footprint. Photo from southeast viewed.

## Match decision

Nearest 16.7 m assumptive, 14.7x11.6 m vs documented 12.2x9.8 m house plus porch-patio - defensible; barn candidate north rejected as the separate barn. One-of-several (farm). Chosen GERS `4fc0bf12-056c-4aeb-8032-7a2d7a9e925d` v4, score 23.3, dist 16.7 m, area 170.1 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.169948050, 43.098505950), never the NRHP point (-114.17021794899995, 43.098606000000075).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u at 89.2 degrees, 14.7x11.6 m
   footprint envelope, roof/massing per nomination (see sculpt.py `massing`).
2. Openings/features: plain sash/shop/door/arch openings with documented
   counts, no X/star muntins (see `openings`).
3. Refinement: bands, piers/columns, chimneys, steps, dormers as documented
   (see `refinement`); lettering/signage not modelled.

Eave 6.6 m/total 9.2 m two-story + basement from photo.
Wall [0.24, 0.21, 0.19, 1], roof [0.34, 0.3, 0.26, 1], accent [0.08, 0.11, 0.14, 1], texture stone;
wall baseColorFactor set so colour reads without beige texture.
Gaps: Barn not modelled; rear elaborate arch simplified. Mapillary not used.

## Stage 5 fix (after HELD stage-3 judge, mean 3.00, footprintProblem: one-of-several)

Tall brick chimney above ridge; side counts per Section 7 (right 4+door no invented upper; left 3+3+stair+2), plain sash, arches only documented; wrap porch-patio decks/roofs/seated piers; yellow-brick corner blocks; decorative gable shingles. Cap: one-of-several.

Ship everything, quality noted; verdict remains HELD until re-judge.

## Judge reviews

# Judge — 83002375 Johnson, Quet, Farm (stage-3, independent)

Method: rendered `rounds/stage-3.gltf` in 4 rotations (0/90/180/270, depth-buffered), compared with nomination Section 7 text and Photos sheet in cache-tranche2-14, and README match record. No sculpt.py/README edited.

Assessment: Two-storey high-basement gable massing, dark lava walls, gable window pairs and front door/window arrangement are broadly right; barn correctly not in footprint (one-of-several). But opening counts/rhythm on side walls do not clearly match documented 4+door right / 3+3+stair+2 left, arched heads proliferate, yellow-brick trim becomes cream corner pillars/bands, decorative gable shingles absent, total height 9.9 m vs README 9.2 m.

Fix instructions: 1. Raise chimney to photo height, stone/brick colour. 2. Rebuild side openings exactly per Section 7 counts, plain sash, arches only where documented. 3. Model porch-patio wrap with piers/roof or label slab as placeholder. 4. Subtle yellow-brick corner/arch trim; check eave/total heights.

Scores: 3.5/3/2.5/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Tall chimney reduced to a stub and wrap porch-patio is only a ground slab; many arched openings look invented.
footprintProblem: one-of-several

Final scores: 3.5/3.5/3/2.5/3 = 3.10
Verdict: HELD
Largest discrepancy: Chimney remains a short brown stub versus the tall light chimney in the photo, and roof colour is oversaturated.
footprintProblem: one-of-several
