---
nrhp_ref: 83004065
name: Piper, Rufus, Homestead
state: new-hampshire
county: cheshire
city: Dublin
address: Pierce Rd.
gers_id: f53ed21d-ad35-476e-b1b0-cb995990adfe
overture_version: 4
status: held
lon: -72.0011291
lat: 42.8727133
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004065
sculpt: sculpt.py
anchor:
  lon: -72.0011291
  lat: 42.8727133
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000003aed0ac110052c0b4eed57db66f4540a9763c1c130052c0145333b5b66f45403e7b2e53130052c0a4198ba6b36f454098b2c2e3110052c045b52d6fb36f454003aed0ac110052c0b4eed57db66f4540
  bbox:
  - -72.0011795
  - 42.8726634
  - -72.0010788
  - 42.8727633
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-7): Chosen f53ed21d v4 score30.1 dist9.9m
  area73.5m2 height7.74m. Duplicate NRHP point shared with 83004067 Solomon Piper:
  assignment by form/height convergence - this tall 8.2x11.0m footprint is the 2.5-story
  Rufus front block; ell/barn are the separate... footprint fit 2 (JUDGE, mean 3.20
  HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-7): Chosen f53ed21d v4 score30.1
    dist9.9m area73.5m2 height7.74m. Duplicate NRHP point shared with 83004067 Solomon
    Piper: assignment by form/height convergence - this tall 8.2x11.0m footprint is
    the 2.5-story Rufus front block; ell/barn are the separate... footprint fit 2
    (JUDGE, mean 3.20 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004065 — Piper, Rufus, Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `rounds/stage-5.gltf` (= candidate, stage-5 fix).
Status held, assumptive identity (identity_held) as below; awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

Handsome white frame extended-plan farmhouse in 4 sections: nearest road a 2.5-story central-chimney 2-bay Federal front block (1832) with elliptical fan above doorway and sidelights, connected to shingled barn by long 1.5-story dormered ell (1817 original farmhouse) and 1-story addition; 6/6 windows predominate, ell narrow 9/6. Photo 1 viewed: tall white gable-front block right with dark shutters, lower ell/additions extending left to barn.

## Match decision

Chosen f53ed21d v4 score30.1 dist9.9m area73.5m2 height7.74m. Duplicate NRHP point shared with 83004067 Solomon Piper: assignment by form/height convergence - this tall 8.2x11.0m footprint is the 2.5-story Rufus front block; ell/barn are the separate neighbouring footprint 51ce87bd, flagged not modelled here (matched building only). Assumptive identity_held due duplicate point.
Anchor = footprint ring vertex-mean (-72.0011291, 42.8727133), never the NRHP point [-72.00098767099996, 42.87281672600005].

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/ell/wing volumes and roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors, windows, dormers per text/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, bands/cornices, porch columns/deck, shutters/steps as documented.

Eave 6.0m/total 8.8m from 2.5-story form + photo (Overture height 7.74m consistent, not used directly). Palette in sculpt.py WALL/ROOF/ACCENT/TEXTURE from text/photo.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge: only front block; ell/addition/barn missing, duplicate-point split with 83004067): ell/barn are the separate neighbouring footprint and are not modelled here (matched building only, no geometry invented outside footprint); honest improvement instead -- elliptical arched fanlight, sidelights, pilastered door surround, corner pilasters, dark brick central chimney. Split identity remains unresolved.

## Judge reviews

# Judge review — 83004065 Piper, Rufus, Homestead
Judge agent: f7013783-a33a-4a7a-a595-ef115fcd7635 (separate judge)
Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Only 1832 front block modelled; dormered ell, 1-story addition and barn defining the 4-section extended plan are missing — resolve duplicate-point split with 83004067.
footprintProblem: fragment
Text/photo: 4-section extended plan — 2.5-story 2-bay Federal front block, elliptical fan/sidelights, long dormered 1.5-story ell, 1-story addition, shingled barn. Front block alone is well proportioned with regular 2-bay openings and central chimney, but fanlight is a trim box and chimney white. Missing ell/addition/barn is the defining silhouette. Duplicate NRHP point with 83004067 makes the split assignment assumptive.

## Re-judge after stage 5
Re-judge scores: 3/4/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Only the 1832 front block is modelled; dormered ell, 1-story addition and barn of the 4-section plan are absent and duplicate-point split with 83004067 is unresolved.
footprintProblem: fragment
Improvement vs prior 3.00: elliptical arched fanlight, sidelights, pilastered surround/corner pilasters and dark central chimney strengthen the Federal front.
Minor regression/clutter: shutter panels also flank the door; otherwise openings are regular, but footprint fragment caps the verdict.
