---
nrhp_ref: 86001958
name: White Pine County Courthouse
state: nevada
county: white_pine
city: Ely
address: Campton St.
gers_id: 13b43bd6-7454-42cb-8b2d-f3c720f2d1f2
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.88895286666667
lat: 39.24757948333333
eave_height_m: 8.6
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001958.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001958.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001958
anchor:
  lon: -114.88895286666667
  lat: 39.24757948333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000447fb273e4b85cc0be9b1320af9f43408caa155ce2b85cc088cad0c2af9f4340dfbcdd37e3b85cc002e8418bb69f434042171e45e7b85cc0fd44af50b59f434078472124e6b85cc01f3af361ac9f4340cdc17d2ee4b85cc0ef6d9ffaac9f4340447fb273e4b85cc0be9b1320af9f4340
  bbox:
  - -114.8891156
  - 39.2474482
  - -114.8888159
  - 39.2477583
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 4ebc4abd-c5a7-48c2-9289-ea4e9dcbc2d1
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001958 — White Pine County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1908-09 Italianate Survival 2-story 8-bay coursed ashlar courthouse raised concrete basement, shallow hipped roof low parapet dentil cornice entablature, corner pilasters, central projecting pavilion pedimented gable, single-story cupola shallow dome flagpole, recessed double entry open porch piers balustrade flat roof, 1925 jail addition rear (not modelled separately).

## Match decision

score 115 point-in-footprint name exact. Chosen 13b43bd6-7454-42cb-8b2d-f3c720f2d1f2 v3, 587.6 m2, dist
0.0 m, score 115.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'White Pine County Courthouse'"]. Anchor = footprint ring vertex-mean (-114.88895286666667, 39.24757948333333),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 27.6x19.6 m
   (frame u at -79 deg) + wings/roof per evidence.
2. Openings/features: 8 front / 4 side bays,
   2 stories, principal entry.
3. Materials/refinement: ashlar texture, palette from text/photos,
   features: cupola, portico4, pilasters, band, steps; sign lettering not modelled.

Heights: eave 8.6 m, total 10.6 m (text/photos;
Overture height 7.33438777923584). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 fix (2026-12-30, per JUDGE.md)

L footprint respected (main + lower south/jail wing, notch no longer filled); shallower hip, raised single-story cupola with shallow dome+flagpole over entrance pavilion (TOTAL 12.9 m excl. pole); projecting pedimented pavilion, recessed double entry, open porch piers/flat roof/balustrade, dentil cornice, corner pilasters, raised basement.

Same-agent regression/detail check (not independent, no new scores): stage-5 render compared with stage-3; window regularity/bay rhythm and silhouette details checked against nomination text; no generic all-elevation grid reintroduced, no regular windows made irregular. Status remains held pending independent re-judge.

## Judge reviews

# Judge review — 86001958 White Pine County Courthouse

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 3.0, features 2.0, materials/color 3.0, footprint fit 4.0 (mean 2.90)

footprintFit: 4.0
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Cupola/dome is sunken/invisible in a steep pyramid-like hip; central pedimented pavilion and recessed porch with piers/balustrade do not read, despite correct 8-bay ashlar block.

Fixes for next round:
- Raise single-story cupola with shallow dome+flagpole above a shallower hipped roof; reconcile total height
- Project central pavilion with pedimented gable; recessed double entry, open porch piers, balustrade, flat porch roof
- Dentil cornice/entablature and corner pilasters; raised basement level

## Stage-5 fix (2026-12-30)

L footprint respected (main + lower south/jail wing, notch no longer filled); shallower hip, raised single-story cupola with shallow dome+flagpole over entrance pavilion (TOTAL 12.9 m excl. pole); projecting pedimented pavilion, recessed double entry, open porch piers/flat roof/balustrade, dentil cornice, corner pilasters, raised basement.

Regression/detail pass by the fixing agent (same-agent, labelled as such; NOT an independent re-judge and no new scores claimed): stage-5 candidate rendered and compared with stage 3 for over-complication/regression, window regularity and silhouette details. Verdict remains **HELD** pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.0, openings/bays 2.5, features 3.0, materials/color 3.0, footprint fit 4.0 (mean 3.10)

footprintFit: 4.0
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Cupola/dome now visible, but central pedimented pavilion and recessed porch do not read on visible elevations and window rhythm is sparse; rear jail addition is a blank slab.
