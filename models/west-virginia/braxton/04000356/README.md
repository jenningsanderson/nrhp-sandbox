---
nrhp_ref: '04000356'
name: Haymond, William Edgar, House
state: west-virginia
county: braxton
city: Sutton
address: 110 S. Stonewall St.
gers_id: 129cbfb9-9e87-4a0e-851b-5a6e904d1019
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.70901466153845
lat: 38.664304699999995
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000356
anchor:
  lon: -80.70901466153845
  lat: 38.664304699999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000ffb91e3b5e2d54c06494675e0e554340fd625bab622d54c0aa82ac0210554340dfa5d425632d54c0116e32aa0c5543402669a3df632d54c097789b9207554340e0979fc0602d54c0cdedb9a7065543402789809e612d54c012578451ff5443406f6990dd602d54c0cb34f515ff5443401cb3ec49602d54c0d42c2ba803554340e79f2af05f2d54c0af4ad86d0655434094d27d4a5f2d54c0869d184806554340cf1bddf75e2d54c02667cd3406554340be54c7855e2d54c08ff172220b5543404db38a485e2d54c07c1eedc90d554340ffb91e3b5e2d54c06494675e0e554340
  bbox:
  - -80.7092208
  - 38.6640346
  - -80.7088764
  - 38.6645511
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000356 — Haymond, William Edgar, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, re-judge pending).

## Evidence

1894 Queen Anne (Franzheim), 2.5 stories, 4 bays, sandstone foundation, wood frame/coved siding under aluminium, slate hipped roof, octagonal 3-story NE tower flat roof with round-headed 3rd-floor windows, wide front porch flat roof on 4 round Doric columns, centred entrance+transom, pedimented front gable pair of bays with ox-eye, dentils, dormers E/S/W, red brick corbelled chimneys, rear shed porch on 5 turned posts. Photo p5 viewed: white house, porch columns, tower left, front gable right.

## Match decision

FLAGGED MERGED: top candidate score 90 point-in-footprint but 829.3 m2 named 'R&W Electric', 57 m long L-polygon vs 4-bay house; footprint merges house with neighbouring/commercial mass to south. Modelled house only in northern portion of footprint (u 2..24 in frame), southern merged mass not modelled; anchor is merged-footprint vertex-mean so judge must check placement. Do not force whole polygon.
Anchor = footprint ring vertex-mean (-80.70901466153845, 38.664304699999995),
never the NRHP point [-80.70906654199996, 38.66431392900006]. Footprint 829.3 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name 'R&W Electric'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 10.8 m. Eave 7.6/total 10.8 (tower) from 2.5 stories+photo; Overture height null.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

Stage-5 fix (HELD 2.80, re-judge pending, status held): solid stacked octagonal tower prism with flat cap, floor bands and round-headed windows on all octagon faces (verified filled in front-view render, not wireframe); block reduced to 12x12 m for 4-bay front, regular split-sash bays unclipped from porch/roof, porch floor+entablature, red-brick corbelled chimneys (accent) with slate-glass sash, sandstone foundation band. Merged footprint: house only in northern sub-volume, southern merged mass not modelled, anchor remains merged vertex-mean — footprint fit may honestly stay <3.
