---
nrhp_ref: 1311314
name: US Post Office, Ely, Nevada
state: nevada
county: white_pine
city: Ely
address: 415 Fifth St.
gers_id: eaeda9db-5118-4043-9566-471742ae54b6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.8930538875
lat: 39.2473531125
eave_height_m: 5.2
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001122.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001122.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001122
anchor:
  lon: -114.8930538875
  lat: 39.2473531125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ff1fcc9225b95cc0b99c5c9dad9f43407a9164b128b95cc0ef117bb2ac9f4340ce4aa47e28b95cc05bcea5b8aa9f4340a33b889d29b95cc0e4f96761aa9f43406e28c64329b95cc03fdb0f1da79f43409837e22428b95cc0e633ea6ba79f434092d6cee627b95cc08ddab39da59f43401d531cac24b95cc0bda0cf91a69f4340ff1fcc9225b95cc0b99c5c9dad9f4340
  bbox:
  - -114.893165
  - 39.2472417
  - -114.8928633
  - 39.2474858
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 4ebc4abd-c5a7-48c2-9289-ea4e9dcbc2d1
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001122 — US Post Office, Ely, Nevada

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1937 Classical Revival 1-story (2-story rear wing) brick/stucco post office, flat roof coping+cornice, central pavilion pilasters/entablature inscribed UNITED STATES POST OFFICE, large tripartite wood windows pilaster-flanked, loading dock rear wing, brick chimney (Photo 1).

## Match decision

score 39.2 at 0.8m, margin 13.4. Chosen eaeda9db-5118-4043-9566-471742ae54b6 v2, 485.0 m2, dist
0.8 m, score 39.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['dist 0.8m']. Anchor = footprint ring vertex-mean (-114.8930538875, 39.2473531125),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 21.9x21.0 m
   (frame u at 101 deg) + wings/roof per evidence.
2. Openings/features: 5 front / 3 side bays,
   1 story, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: parapet, pilasters, steps, sign, chimney; sign lettering not modelled.

Heights: eave 5.2 m, total 5.7 m (text/photos;
Overture height 4.790604114532471). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 fix (2026-12-30, per JUDGE.md)

Massing re-rooted inside footprint (rear wing = footprint's central rear projection, even roofline, sub-grade dock); projecting central pavilion, tripartite pilaster-flanked windows with blank panels, entablature band, raised 3'9" base/entry steps, dock platform+canopy, dark red brick.

Same-agent regression/detail check (not independent, no new scores): stage-5 render compared with stage-3; window regularity/bay rhythm and silhouette details checked against nomination text; no generic all-elevation grid reintroduced, no regular windows made irregular. Status remains held pending independent re-judge.

## Judge reviews

# Judge review — 05001122 US Post Office, Ely, Nevada

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 2.5 (mean 2.60)

footprintFit: 2.5
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Main block reads as a deep near-square slab with a detached-looking rear wing protruding beyond the footprint; the photo's shallow central pavilion, tripartite windows and raised entry are not legible, and generic 5-bay windows replace the pilaster-flanked tripartite units.

Fixes for next round:
- Re-root massing inside the 485 m2 footprint (wing must not extend past it); make central pavilion project on the front (-v) face
- Replace generic front windows with large tripartite units between pilasters; add entablature/sign band at correct height and loading dock on rear wing
- Darken brick toward photo's dark red-brown; stucco only where documented

## Stage-5 fix (2026-12-30)

Massing re-rooted inside footprint (rear wing = footprint's central rear projection, even roofline, sub-grade dock); projecting central pavilion, tripartite pilaster-flanked windows with blank panels, entablature band, raised 3'9" base/entry steps, dock platform+canopy, dark red brick.

Regression/detail pass by the fixing agent (same-agent, labelled as such; NOT an independent re-judge and no new scores claimed): stage-5 candidate rendered and compared with stage 3 for over-complication/regression, window regularity and silhouette details. Verdict remains **HELD** pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 2.5 (mean 2.50)

footprintFit: 2.5
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Central pavilion, pilaster-flanked tripartite windows and raised entry still not legible on the visible elevation; deep slab under a dominant dark flat-roof plane, walls too pale for dark red-brown brick.
