---
nrhp_ref: '97000318'
name: District Four School
state: rhode-island
county: Kent
city: Warwick
address: 1515 W. Shore Rd.
gers_id: 3528557f-7425-4010-82c9-b089c358b68a
overture_version: 2
status: held
lon: -71.3836818
lat: 41.7067431
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000318
sculpt: sculpt.py
anchor:
  lon: -71.3836818
  lat: 41.7067431
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dbca01718dd851c0785ecf7c73da4440e78fc4268dd851c05da8fc6b79da444028be350b8fd851c0fdcdd5a079da44401cf972558fd851c01884a8b173da4440dbca01718dd851c0785ecf7c73da4440
  bbox:
  - -71.3837484
  - 41.7066494
  - -71.3836152
  - 41.7068368
publishable: false
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: ce5584a3-10fa-4059-a2ae-4a1535f0b721
  judge_agent: 4b26c7ad-2bae-4227-8160-356a2f4b1fab
  fix_agent: effee8a4-2df9-4189-899c-ff8f512ba226
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: one-of-several
---

# 97000318 — District Four School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- District Four School 1886: 2.5-story wood Late Victorian rectangular, gable-on-hip roof, grouped 1/1 sash 15-light transoms sets of three E/W, shingled/fishscale gables, east gable inscription District No.4 1886 (plain band, no text), brick foundation/chimney, asbestos shingles over clapboard, broad eaves molded cornice asphalt roof, primary entrances N/S angled corners double-leaf doors flat-roof porches square posts, secondary doors shed covers brackets, rear west vestibule, south fire escape. Photo ph-01 SE: east grouped windows, south entrance porch + fire escape, gable-on-hip.

## Match decision

Chosen 3528557f score29.8 dist10.2m area191.4 rectangle 20.0x9.6m N-S, east long facade. Nearest <=25m assumptive flagged; angled pavilion corners absent in rectangle. Rejected 5f5071f1 (245.4m2 N = Fire Company No.4 at 1501 W Shore, 20ft N per text), 66b3b7c2 (482.8m2 N merged). Identity: assumptive, dimension/neighbour-convergent.
Chosen GERS 3528557f-7425-4010-82c9-b089c358b68a (Overture version 2, score 29.8,
dist 10.2m, area 191.4m2). Anchor = footprint ring vertex-mean
(-71.38368180, 41.70674310), never the NRHP point (-71.38376347599996, 41.706925726000065).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.6m/gable top 11.2m 2.5-story school photo; Overture h4.0 rejected.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text.

5. Stage-5 fix (judge HELD 3.30): north/south entrances moved to angled-corner pavilions (SE south, NW north; prism pavilions, double-leaf doors on angled faces, steps) and overlapping centre end-wall first-floor window removed; secondary shed-roof doors with brackets east/west; fire escape rebuilt on south elevation with landing, rails and descending stair; basement hopper windows east/west and east bulkhead added; grouped sash split with distinguished 15-light transom bands, fishscale gablets in dark shingle material, glass dark, brick accent kept. Regression check: rectangular massing, gable-on-hip/gablets, grouped triples and inscription band unchanged; no door/window overlap remains. Candidate = rounds/stage-5.gltf, rebuilt exit 0 and rendered; awaiting re-judge.

## Judge reviews

# Judge review — 97000318 District Four School

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-kent-6 (ph-1 southeast view), README,
`sculpt.py`, and `judge-render.png` rendered from `candidate.gltf`
(= `rounds/stage-3.gltf`, md5 identical) with `pipeline/render_gltf_png.py`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: North/south entrances are centred on the end walls with the door overlapping the centre first-floor window, whereas the documented entrances are in the angled pavilion corners
footprintProblem: partial

## Per-category justification

- Massing/roof 3.5/5: Rectangular 2.5-story block (u -4.8..4.8, v -10..10,
  eave 7.6 m) with gable-on-hip roof, end gablets (to 11.2 m) and east
  gablet matches the Late Victorian school in ph-1. Deductions: roof reads
  as hip with applied gablets rather than a true gable-on-hip; west
  vestibule block projects beyond the rectangle.
- Openings/bays 3/5: East and west elevations have grouped triple windows
  (v centres +/-5.6) on both floors, as documented/photographed, with a wide
  east gablet window. Deductions: end walls have three windows per floor plus
  a central door overlapping the centre first-floor window; 15-light transoms
  are not distinguished from the tall sash; basement hopper windows absent.
- Features 3/5: Flat-roof entrance porches on posts, steps, brick chimney,
  inscription band (plain, no text), cornice/foundation bands and a fire-
  escape stair are present. Deductions: entrances are centred, not in angled
  corners with double-leaf doors; secondary shed-roof doors with brackets
  absent; fire escape is crude ascending blocks on the east side with no
  rails/landing, not the south-elevation steel stair in ph-1; fishscale
  gable shingles are plain wall.
- Materials/color 3.5/5: Pale shingle walls, dark asphalt roof and red-brown
  brick foundation/chimney accent match ph-1 in value. Deduction: asbestos
  shingle/fishscale texture distinction is absent.
- Footprint fit 3.5/5: Footprint is an exact 9.6 x 20.0 m rectangle
  (u -4.8..4.8, v -10..10, u at -4 deg) and the main block follows it;
  porches, west vestibule and fire escape project beyond it, and the angled
  pavilion corners are absent from the footprint itself. Identity is
  assumptive, dimension/neighbour-convergent (Fire Company No. 4 to the north
  correctly rejected), as flagged.

## Identity assessment

Assumptive nearest-footprint match (score 29.8, 10.2 m) with dimension and
neighbour convergence documented. No evidence of wrong identity, but not
confident; anchor `verified: false` is appropriate.

## Regression/detail check

Stage 1 massing/gablets/vestibule -> stage 2 grouped windows/porches/fire
escape -> stage 3 bands/inscription band: no regression in window regularity
(triples stay regular), but the end-wall door/window overlap is a detail
defect introduced at stage 2 and not caught at stage 3. Silhouette: gablets
and chimney correct, no spire/statue confusion; inscription is a plain band,
correctly not modelled text.

## Concrete fix instructions (fix round)

1. Move north/south entrances to angled-corner pavilions (or offset double-
   leaf doors) and remove the overlapping centre end-wall window; add
   secondary shed-roof doors.
2. Rebuild the fire escape on the south elevation with landing and rails;
   add basement hopper windows and east bulkhead.
3. Distinguish 15-light transoms above grouped sash and fishscale gable
   shingles by colour/texture.


## Re-judge — stage-5 (independent, did not sculpt)

Scored against prior JUDGE/README/`sculpt.py`, cache-kent-6 nomination
text/photos (84001880 text-only), `judge-render.png` (stage-3) and
`render.png` (stage-5; candidate.gltf md5 = rounds/stage-5.gltf).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category
order: massing/roof, openings/bays, features, materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: Angled-corner pavilions read as solid wedges projecting beyond the rectangular footprint, with doors on their flat end faces rather than truly angled faces; east bulkhead is a crude protruding box
footprintProblem: partial

Massing/roof 3.5: rectangular gable-on-hip/gablets retained, pavilions added at SE/NW corners. Openings 3.5: centre door/window overlap removed, grouped triples with distinguished 15-light transoms, basement hoppers. Features 3.5: secondary shed doors/brackets, south fire escape with landing/rails/stair, fishscale gablets; pavilion/porch form above. Materials 4: pale shingle, dark roof/fishscale, brick accent. Footprint 3: main rectangle exact but pavilions/bulkhead/vestibule project beyond it and angled corners absent from footprint; assumptive identity flagged. Regression: no regression in grouped-window regularity or roof silhouette; added complexity documented.
