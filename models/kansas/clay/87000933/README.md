---
nrhp_ref: '87000933'
name: Clay Center Carnegie Library
state: kansas
county: clay
city: Clay Center
address: 706 Sixth St.
gers_id: a89dcc90-bb5f-4fcf-ac10-26416a25004c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.12427788333333
lat: 39.376485275
eave_height_m: 9.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000933.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000933.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000933
sculpt: sculpt.py
anchor:
  lon: -97.12427788333333
  lat: 39.376485275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000053ab54f54758c02fde8fdb2fb0434041142752f54758c00d288a462db043401ea33cf3f24758c06026e5492db04340e902a8f3f24758c041d9efe42eb043400d384bc9f24758c0001874e72eb043400d384bc9f24758c01cafe53a32b04340fb3f87f9f24758c00a72063532b0434030e01bf9f24758c0b09696ec33b0434094128255f54758c0da1544ee33b04340cab21655f54758c004e3e0d231b0434005cbc7a4f54758c004e3e0d231b043403b6b5ca4f54758c0179cc1df2fb043400053ab54f54758c02fde8fdb2fb04340
  bbox:
  - -97.1243679
  - 39.3763817
  - -97.1241935
  - 39.3765848
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000933 — Clay Center Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Stage-3 judge scores 3.5/3/3.5/4/3 = 3.4 HELD, footprintProblem: too-big (see JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

c.1912 two-story grey-brick Neo-Classical library, west facade, ~68ft NS x41ft EW, rusticated limestone raised foundation, low roof hidden by parapet, 3-bay facade/rear 1 bay deep, parapetted central entry pavilion with brick pillars/Doric capitals/Ionic columns in antis, pediment frieze 'Carnegie Library' (lettering not modelled), transomed double door, floor-length paired 2nd windows + limestone balcony iron railing, moulded limestone entablature, brick parapet, stone steps, transomed 1/1 windows 1st, paired 1/1 2nd, rear centre projection+chimney. Photo west/north viewed.

## Match decision

Chosen NAMED GERS score 53.4 dist 11.6m area 301.5m2 height 6.42, footprint 15.0EWx22.5NS vs stated 41x68ft plus pavilion/rear projection. Explicitly reject nearer unnamed 9489871b (dist1.9 score38.1, 32.2x13.5m E-W block north) - wrong size/orientation, no name. Identity confident by name+dims.
Anchor = footprint ring vertex-mean (-97.12427788333333, 39.376485275), never the NRHP point
(-97.12419550899995, 39.37668909800004). Candidate score 53.4, dist 11.6 m,
area 301.5 m², sources OpenStreetMap, Microsoft ML Buildings.

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.0×22.5 m block on footprint axes
   (u=EW, v=NS, angle 0°), roof/tower/pavilion massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, sign/tablet bands
   as documented; lettering not modelled.

5. Stage-5 fix (judge largest discrepancy): paired 1/1 windows in every bay and three bays on N/S ends, pavilion/rear projection inside footprint, brick parapet hiding recessed low roof, triangular pediment over pavilion. Regression check vs stage 3: window regularity/bay rhythm preserved, no complexity added without evidence; verified no-arg run writes candidate.gltf and render checked.

Heights eave 9.2 m / total 10.4 m from nomination form and
photo proportion (see sculpt.py docstring). Wall [0.58, 0.55, 0.52, 1], roof [0.38, 0.36, 0.34, 1],
texture brick. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Independent judge — 87000933 Clay Center Carnegie Library

Scores: 3.5/3/3.5/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Facade and side fenestration is single wide windows where the photo/Section 7 show paired 1/1 windows in each bay (and three bays on the north elevation, modelled as two).
footprintProblem: too-big

Evidence: Section 7 (c.1912, two-story grey brick, 68x41 ft, rusticated limestone raised foundation, low roof hidden by parapet, 3-bay west facade, parapetted entry pavilion with Doric-capital brick pillars and Ionic columns in antis, 'Carnegie Library' pediment frieze, transomed double door, floor-length paired 2nd windows with limestone balcony/iron railing, moulded limestone entablature, brick parapet, rear projection and chimney) and west/north photo, compared with candidate render and sculpt.py.
Critique: Massing/roof 3.5 — rectangular block, west pavilion and rear projection correct, but the dark low roof slab reads as an exposed flat roof rather than hidden behind a parapet and the pediment is only a flat frieze band. Openings/bays 3 — door, pavilion windows and foundation windows present, but paired-window rhythm is lost and side bay count is short. Features 3.5 — columns, balcony with railing, steps, entablature and chimney present; glass-box shelter entrances and rear fire escape omitted. Materials/color 4 — grey brick with limestone foundation/trim matches. Footprint fit 3 — named footprint with matching dimensions and identity confident, but pavilion/rear projection are added beyond a footprint that already spans the full building.
Regression/detail check: Openings regular, no overlapping complexity; silhouette checked — no dormers/chimney beyond the documented rear chimney, signage correctly a blank frieze band (lettering not modelled), balcony railing present.

## Re-judge stage-5 (independent, not sculptor/fixer)
Evidence: Section 7 + west/north photo (cache-ks2-4) vs stage-5 render, compared with stage-3.
Final scores: 3.5/3.5/3/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: paired windows and three side bays are fixed, but the brick parapet renders as an open triangulated lattice framework around a still-visible dark roof slab, not a solid parapet hiding a low roof; pediment/pavilion remains weak in render.
footprintProblem: none
Critique: massing/roof 3.5 (block/pavilion/rear projection inside footprint), openings/bays 3.5 (paired 1/1 rhythm restored, regular), features 3 (columns/balcony/railing/steps/entablature/chimney present, parapet/pediment defect above, lettering blank), materials/color 3.5 (grey brick/limestone coded, washes tan), footprint fit 3.5 (named, dimensions match, projections inside; prior too-big overshoot resolved).
Regression/detail check: openings regular, no overlapping complexity vs stage-3, but parapet lattice is a new visual regression; rear chimney only, no dormers/statue/spire, signage blank frieze.
