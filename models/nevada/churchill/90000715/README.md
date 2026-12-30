---
nrhp_ref: 90000715
name: Oats Park Grammar School
state: nevada
county: churchill
city: Fallon
address: 167 E. Park St.
gers_id: ba1cc4d5-9862-4d04-adc9-8d0646d76b80
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -118.76825905833334
lat: 39.47345300833333
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000715.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000715.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000715
anchor:
  lon: -118.76825905833334
  lat: 39.47345300833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000096534cef2cb15dc07143424aa2bc4340ff53bb7031b15dc07171546ea2bc43405eb818a831b15dc0155edd0c92bc4340606e9cb92cb15dc02c7299e491bc4340137530ac2cb15dc02475a7e095bc4340928e177728b15dc0e38519bf95bc43408051387128b15dc0b329577897bc43404b13002d27b15dc0b82e466e97bc4340ab1b391c27b15dc0f767507e9cbc4340f756242628b15dc0c8e3b3869cbc4340515a6e1f28b15dc08bab25789ebc4340842d76fb2cb15dc04a18bc9e9ebc434096534cef2cb15dc07143424aa2bc4340
  bbox:
  - -118.7686558
  - 39.4732023
  - -118.7680121
  - 39.473707
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: dad77f95-b229-4ed8-a996-1d921db85549
  judge_agent: 1be24238-31fd-4681-a4e1-3f2dd04d081e
  fix_agent: d2bf5ac4-3e97-47d8-92f7-107dda2d757f
  rejudge_agent: 6b31ff8a-535e-4606-81d6-a177a101f680
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000715 — Oats Park Grammar School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending re-judge (stage-4 was the judge gate).

## Evidence

Oats Park Grammar School (1914-15, wings 1921, DeLongchamps), 167 E Park St, Fallon. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (1990 front/south/entrance). One-story symmetrically massed hip-roofed brick school, full concrete basement (painted schoolhouse red), projecting pedimented pavilion centred on west facade, raised concrete steps, pair slightly projecting rectangular wings north/south ends, regular fenestration: nine-light basement groups, 6/6, 9/1 and 1/1 double-hung with six-light transoms first story, recessed portal squared pilasters fanlight cast-cement ornament, cream filled pediment inscribed Oats Park School (lettering not modelled), floor ~12,435 sq ft/floor, ceilings 15-18 ft. 1946 gymnasium east is excluded from nomination, NOT modelled.

## Match decision

Chosen ba1cc4d5 named 'Oats Park Arts Center' (2,186 m2, point-in, score 105.6) BUT flagged merged: outline includes excluded 1946 gymnasium east wing; model is historic school block only (west ~25x55 m portion), gymnasium omitted. Anchor unverified (merged outline).
Anchor = footprint ring vertex-mean (-118.76825905833334, 39.47345300833333),
never the NRHP point [-118.76848208999996, 39.473465273000045]. Footprint 2185.7 m2,
dist 0.0 m, score 105.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Oats Park Arts Center. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 10.6 m. Eave 7.6 (basement+15-18 ft ceilings stated)/pediment 10.6 m; Overture height 5.6 m noted as ML under-read.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (judge largest: merged footprint incl. excluded 1946 gym, weak pavilion/wings/basement/fenestration): west pavilion projected further with squared pilasters, portal door + fanlight and side sash, transom rows over the regular sash rhythm, basement water-table band, end-wing cornices. Gymnasium remains excluded from the model but the merged footprint remains flagged too-big; no split made without candidate data. Regression: openings regular, length unchanged. Pending independent re-judge; still HELD.

## Judge reviews

# Judge review — 90000715 Oats Park Grammar School

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/2.5/4/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Merged 2,186 m2 footprint includes excluded 1946 gymnasium; projecting pedimented west pavilion, end wings, basement and regular transomed fenestration barely read.
footprintProblem: too-big

## Assessment
Hip-roofed brick school block with pediment trace, steps and sparse windows present; historic block only modelled.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Split footprint to historic school excluding gym; project pavilion/wings, raise basement, regular 6/6-9/1 windows with transoms, portal pilasters/fanlight/pediment.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared depth-buffer renders of candidate.gltf at two azimuths (candidate verified byte-identical to rounds/stage-5.gltf) against stage-3 geometry/extents, nomination Section 7/description and Photos pp.1-3 in cache-tranche2-0 (08000509 photos not digitized, text-judged), README match evidence, and sculpt.py WALL/ROOF/TEXTURE palette (wall texture color not in render). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/2.5/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Merged 2,186 m2 footprint including the excluded 1946 gymnasium remains unresolved, and the regular sash/transom/basement windows render as pale cream slits (pale accent) rather than dark glazed openings, so the fenestration barely reads against Photos 1-3; end wings and basement are weak.
footprintProblem: too-big

Assessment: West pavilion projects further with squared pilasters, portal door/fanlight and side sash, transom rows over the sash rhythm, basement water-table band and end-wing cornices added; hip-roofed brick block and pediment panel present, gymnasium excluded from the model. Brick palette correct, window accent wrong.
Regression/detail check vs stage-3: Openings are regular in spacing/size with no irregular shapes, but pale glazing is a continuing detail/material defect. Pediment silhouette present, lettering not modelled.
