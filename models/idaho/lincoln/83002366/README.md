---
nrhp_ref: '83002366'
name: Dill, Charles W., House
state: idaho
county: lincoln
city: Shoshone
address: E of Shoshone
gers_id: fc90f120-68f8-4719-8846-2940030a40e6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.363322
lat: 42.9187285
eave_height_m: 3.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002366.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002366.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002366
sculpt: sculpt.py
anchor:
  lon: -114.363322
  lat: 42.9187285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c1a8a44e40975cc0cb85cabf967545400f60915f3f975cc02ee3a6069a754540a94c310741975cc069e1b20a9b7545405b9544f641975cc00684d6c397754540c1a8a44e40975cc0cb85cabf96754540
  bbox:
  - -114.363401
  - 42.918663
  - -114.363243
  - 42.918794
footprint_problem: too-big
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 2.5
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

# 83002366 — Dill, Charles W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged HELD), `stage-5.gltf`
(judge fix round, = candidate). No stage-4 (judge gate scores stage 3).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Approx 24x30 ft, 1.5 story on high basement, steeply pitched shingled gable roof close eaves, plain bargeboard, vertical siding gables, window centred in each gable peak; facade (long side) centred door flanked by single windows, door ~5 ft above ground no steps; gable walls centred ground window above two basement windows; 6/6 sash curved heads, double yellow-brick relieving arches/surrounds; frame shed rear addition. Photo from northeast viewed.

## Match decision

Score 36.4, dist 3.6 m, but 12.0x8.9 m/107 m2 exceeds documented 9.1x7.3 m house - footprint includes rear addition/overshoot; modelled documented house inset in footprint, addition at rear. Other candidates ~390 m rejected. Chosen GERS `fc90f120-68f8-4719-8846-2940030a40e6` v2, score 36.4, dist 3.6 m, area 106.9 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.363322000, 42.918728500), never the NRHP point (-114.36328141299998, 42.91881024800006).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u at 67.2 degrees, 12.0x8.9 m
   footprint envelope, roof/massing per nomination (see sculpt.py `massing`).
2. Openings/features: plain sash/shop/door/arch openings with documented
   counts, no X/star muntins (see `openings`).
3. Refinement: bands, piers/columns, chimneys, steps, dormers as documented
   (see `refinement`); lettering/signage not modelled.

Eave 3.8 m/total 7.4 m: high basement + steep 1.5-story gable from photo.
Wall [0.24, 0.21, 0.19, 1], roof [0.3, 0.27, 0.24, 1], accent [0.08, 0.11, 0.14, 1], texture stone;
wall baseColorFactor set so colour reads without beige texture.
Gaps: Facade side chosen from photo; no porch invented (door had no steps). Mapillary not used.

## Stage 5 fix (after HELD stage-3 judge, mean 2.40, footprintProblem: too-big)

Blank long facade fixed: facade segment ran wrong way so centred door + flanking curved-head sash sat inside wall; reversed, openings proud (raised door, no steps). Cream gable band killed: muted siding only in gable triangles. Frame rear shed recoloured, shed slope, door/windows. House inset in oversize footprint; cap: too-big.

Ship everything, quality noted; verdict remains HELD until re-judge.

## Judge reviews

# Judge — 83002366 Dill, Charles W., House (stage-3, independent)

Method: rendered `rounds/stage-3.gltf` in 4 rotations (0/90/180/270, depth-buffered), compared with nomination Section 7 text and Photos sheet in cache-tranche2-14, and README match record. No sculpt.py/README edited.

Assessment: Steep gable and high basement massing are present and gable-peak/basement windows exist, but facade openings absent, a huge cream band slices both gables (vertical siding should be only the gable triangle, muted), rear shed addition is a blank slab, and yellow-brick arches/surrounds are not read. Footprint 12.0x8.9 m exceeds 24x30 ft house (too-big, capped).

Fix instructions: 1. Add facade centred door (raised, no steps/porch) flanked by single curved-head 6/6 plain sash with yellow-brick arches. 2. Confine gable siding to triangle above eave, desaturate cream. 3. Model frame shed rear addition with shed roof/openings. 4. Inset documented 7.3x9.1 m house within oversize footprint and label overshoot.

Scores: 3/2/2/2.5/2.5 = 2.40
Verdict: HELD
Largest discrepancy: Long facade is blank — documented centred door flanked by single windows is missing, openings only on gable ends.
footprintProblem: too-big

Final scores: 3.5/3.5/3/2.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Oversize footprint remains and muted vertical gable siding/yellow-brick trim are not differentiated from dark walls.
footprintProblem: too-big
