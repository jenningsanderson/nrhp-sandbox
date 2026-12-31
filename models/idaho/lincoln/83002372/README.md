---
nrhp_ref: '83002372'
name: J.C. Penney Company Building
state: idaho
county: lincoln
city: Shoshone
address: 104 S. Rail St.
gers_id: be4d6630-a2e6-4e5a-b300-d04095a0aa6a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.40664216
lat: 42.9351264
eave_height_m: 4.6
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002372.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002372.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002372
sculpt: sculpt.py
anchor:
  lon: -114.40664216
  lat: 42.9351264
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000040cfb062029a5cc057201f99b3774540c7a01342079a5cc0fc6c8901b7774540ea76f695079a5cc0eaed2affb577454042716ce2099a5cc018714bf5ae774540bc9f0903059a5cc07324e18cab77454040cfb062029a5cc057201f99b3774540
  bbox:
  - -114.4068533
  - 42.9349228
  - -114.4063956
  - 42.9352724
footprint_problem: too-big
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002372 — J.C. Penney Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged HELD), `stage-5.gltf`
(judge fix round, = candidate). No stage-4 (judge gate scores stage 3).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-story commercial approx 42x92.5 ft, white-painted brick front facing railroad, recessed centred door flanked by display windows, mezzanine window row above, low false front, three stepdowns on side walls hiding flat roof, lava side/rear walls, rear wide centred double door with I-beam lintel and two rows of eight square-paned windows above, party wall with neighbouring store. Photos from north and southwest viewed; painted signage not lettered in model.

## Match decision

Score 115/dist 0 but 808 m2 merged party-wall block vs documented 361 m2 building - too-big. Modelled documented 28.2x12.8 m building inset toward front of merged footprint; neighbouring candidates are parts of same block/other buildings, rejected as separate GERS. Chosen GERS `be4d6630-a2e6-4e5a-b300-d04095a0aa6a` v2, score 115.0, dist 0.0 m, area 808.1 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.406642160, 42.935126400), never the NRHP point (-114.40670728599997, 42.935020663000046).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u at 64.3 degrees, 30.3x26.8 m
   footprint envelope, roof/massing per nomination (see sculpt.py `massing`).
2. Openings/features: plain sash/shop/door/arch openings with documented
   counts, no X/star muntins (see `openings`).
3. Refinement: bands, piers/columns, chimneys, steps, dormers as documented
   (see `refinement`); lettering/signage not modelled.

Eave 4.6 m/false front 5.5 m; ~12 ft ceiling documented.
Wall [0.82, 0.8, 0.76, 1], roof [0.36, 0.34, 0.32, 1], accent [0.08, 0.11, 0.14, 1], texture brick;
wall baseColorFactor set so colour reads without beige texture.
Gaps: Exact inset within merged block unverified; signage/mural lettering not modelled. Mapillary not used.

## Stage 5 fix (after HELD stage-3 judge, mean 2.90, footprintProblem: too-big)

Side/rear walls dark lava both sides (north was white); front only white brick + ~5 ft wrap; three side step-downs + low false front; rear double door I-beam lintel, two rows of eight clear of parapet. Inset position unverified; cap: too-big.

Ship everything, quality noted; verdict remains HELD until re-judge.

## Judge reviews

# Judge — 83002372 J.C. Penney Company Building (stage-3, independent)

Method: rendered `rounds/stage-3.gltf` in 4 rotations (0/90/180/270, depth-buffered), compared with nomination Section 7 text and Photos sheet in cache-tranche2-14, and README match record. No sculpt.py/README edited.

Assessment: Documented 42x92.5 ft (12.8x28.2 m) inset scale and white-brick front with recessed centred door, display windows and mezzanine row are recognisable; plain glazing, no invented grid. But one long side is white, rear is grey, three side step-downs hiding flat roof are absent (uniform parapet), false front weak, rear double door/windows wrong count. Merged 808 m2 footprint is too-big, capped.

Fix instructions: 1. Colour both side and rear walls dark lava, front only white-painted brick. 2. Add three parapet step-downs on side walls and low false front. 3. Rear: centred wide double door with I-beam lintel plus two rows of eight square-paned windows. 4. Keep documented inset; verify its position in merged block before any pass.

Scores: 3.5/3.5/2.5/2.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Side/rear walls are white/grey instead of lava, and rear has one row of eight windows not two rows of eight.
footprintProblem: too-big

Final scores: 3/3.5/2.5/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Rear still has one row of eight windows not two, and three side parapet step-downs barely read.
footprintProblem: too-big
