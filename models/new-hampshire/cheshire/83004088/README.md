---
nrhp_ref: 83004088
name: Wood House
state: new-hampshire
county: cheshire
city: Dublin
address: NH 101 and 137
gers_id: 8f3dcf7e-cb38-421e-a722-71db174989d9
overture_version: 4
status: finished
held_reason: null
lon: -72.02323435
lat: 42.900328525
eave_height_m: 4.3
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004088
sculpt: sculpt.py
anchor:
  lon: -72.02323435
  lat: 42.900328525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008a90ba9d7d0152c0867c86263f734540193499967d0152c0763172bb3c734540de2120ba7b0152c02e6b07c83c734540507e41c17b0152c0aaf644323f7345408a90ba9d7d0152c0867c86263f734540
  bbox:
  - -72.023292
  - 42.9002909
  - -72.0231767
  - 42.9003661
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004088 — Wood House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: identity_held, awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

1890 2-story frame cottage covered with fish-scale shingles, upper story comprising 2 large interacting dormers extending over covered porch on first floor on north; prominent semi-circular almost Romanesque windows north and east; red painted with green trim; separate 2-story gabled barn (not modelled). Photos 1 and 3 viewed: house left of tall barn, shingled gable end with two upper windows, door and wide lower window, chimney.

## Match decision

ASSUMPTIVE identity_held: top candidate 8f3dcf7e 74.6m2 dist17.0m score23.0 southern building = house; REJECTED 2nd c7928a8d 164.3m2 dist36.0m north as the 2-story barn in Photo 1. No name/address in Overture; identity_held flagged.
Chosen GERS `8f3dcf7e-cb38-421e-a722-71db174989d9` v4, score 23.0, dist 17.0 m, area 74.6 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.02323435, 42.900328525), never the NRHP point (-72.02317815199996, 42.90013894500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 0°).
2. Openings/features: doors/windows/dormers/bays per text/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/railings/buttresses as documented.

Heights eave 4.3 m / total 7.4 m from nomination description and photo
proportion. Unseen elevations follow documented rhythm; inference flagged above.
Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Judge HELD largest discrepancy addressed: Upper story rebuilt as two large interacting gabled dormers whose fronts extend flush over the north porch outer edge, each with semi-circular window and green sill band; main eave lowered to first story under steep roof; porch columns green, chimney dark. Semi-circular east window retained. Regression/detail check: window regularity and silhouette re-checked against nomination description; no invented dormers/ornament added. Saved as `rounds/stage-5.gltf`; awaiting independent re-judge (JUDGE.md untouched).

## Judge reviews

# Judge review — 83004088 Wood House
Judge agent: 142285f1-c20b-4da0-971b-9b9e618877e2 (separate judge)
Final scores: 3/4/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Upper story should read as two large interacting dormers extending over the north porch, not a conventional gable with small dormers behind a porch slab.
footprintProblem: unsure-match
Red fish-scale shingle palette with green trim in code, semi-circular north/east windows and north covered porch capture key evidence; render ignores wall texture.
Main block is a plain square gabled volume, so the interacting-dormer upper story that defines the cottage is not legible.
Porch roof is a floating slab and dormers sit behind it rather than extending over it.
House-versus-barn reassignment is sound (southern 74.6 m2 footprint, barn rejected north), but identity remains assumptive at 17.0 m.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: The two dormers are separate boxes with a gap rather than truly interacting/merging into the roof; merge their inner cheeks/valley and carry fish-scale shingle texture if iterating further.
footprintProblem: unsure-match
Upper story rebuilt as two large dormers extending flush over the north porch outer edge, each with semi-circular window and green sill band; east semi-circular window and red/green palette retained. No regularity/silhouette regression vs stage 3. Improvement vs prior mean 3.4; house-vs-barn reassignment sound but identity assumptive at 17.0 m.
