---
nrhp_ref: 93000692
name: Capital Theater
state: nevada
county: white_pine
city: Ely
address: 460 Aultman St.
gers_id: d828336d-d959-4b49-ae8c-e313dc411599
overture_version: 2
status: held
held_reason: below judge pass bar (mean 1.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.8943893
lat: 39.247991174999996
eave_height_m: 10.5
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000692.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000692.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000692
anchor:
  lon: -114.8943893
  lat: 39.247991174999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c280ca9d3eb95cc0aa9784b0bf9f43402216d6323eb95cc0e1d05b3cbc9f43406a108bbd3cb95cc0e15a92a8bc9f434022bd4d243db95cc03ee1911dc09f4340c280ca9d3eb95cc0aa9784b0bf9f4340
  bbox:
  - -114.8944468
  - 39.247932
  - -114.8943323
  - 39.2480504
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 1.9
  scores_massing_openings_features_materials_footprint:
  - 1.5
  - 2.0
  - 2.0
  - 2.5
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 1.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 4ebc4abd-c5a7-48c2-9289-ea4e9dcbc2d1
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000692 — Capital Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1916/1929 Capital Theater tall rectangular brick faces N, Spanish Colonial Revival facade: lower third 3 businesses square piers plate glass, concrete band, upper central enriched classical stone door motifs stacked scalloped parapet stone coping, stone vases niches cartouche, recessed side panels blind arcading flat parapets, perpendicular signs (Photo 1).

## Match decision

ASSUMPTIVE <=25m: d828336d 93.6m2 at 22.2m fragment/front portion only vs tall theater plan; facade modelled on fragment, fit low. Chosen d828336d-d959-4b49-ae8c-e313dc411599 v2, 93.6 m2, dist
22.2 m, score 17.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['dist 22.2m']. Anchor = footprint ring vertex-mean (-114.8943893, 39.247991174999996),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 11.4x7.6 m
   (frame u at -79 deg) + wings/roof per evidence.
2. Openings/features: 3 front / 2 side bays,
   3 stories, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: parapet, storefront, band, pilasters, sign; sign lettering not modelled.

Heights: eave 10.5 m, total 12.0 m (text/photos;
Overture height 3.1840455532073975). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 fix (2026-12-30, per JUDGE.md)

Rematch search in cached Overture 2026-12-16 candidates: only this 93.6 m2 fragment and the abutting east neighbour sharing the party wall (next candidate 443.7 m) -- no full theater footprint, so retained and labelled FACADE-ONLY, footprint problem stands. Invented 3-story window grid removed; north facade modelled: 3 plate-glass businesses between square piers, concrete band, stacked stone door motifs, vases in niches, cartouche, blind arcading in recessed side panels, stacked scalloped parapet, perpendicular sign.

Same-agent regression/detail check (not independent, no new scores): stage-5 render compared with stage-3; window regularity/bay rhythm and silhouette details checked against nomination text; no generic all-elevation grid reintroduced, no regular windows made irregular. Status remains held pending independent re-judge.

## Judge reviews

# Judge review — 93000692 Capital Theater

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 1.5, openings/bays 2.0, features 1.5, materials/color 2.5, footprint fit 1.5 (mean 1.80)

footprintFit: 1.5
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Fragment footprint (93.6 m2 at 22.2 m) yields a narrow 3-story tower, not the tall theater; scalloped parapet, stone vases/cartouche, blind arcading and 3-business storefront base are absent.

Fixes for next round:
- Rematch/search latest Overture for full theater footprint before further sculpting; do not ship fragment as whole building
- If retained as facade-only, label as such: lower-third plate-glass businesses, concrete band, stacked scalloped parapet, niches/vases/cartouche
- Remove invented 3-story window grid on all elevations

## Stage-5 fix (2026-12-30)

Rematch search in cached Overture 2026-12-16 candidates: only this 93.6 m2 fragment and the abutting east neighbour sharing the party wall (next candidate 443.7 m) -- no full theater footprint, so retained and labelled FACADE-ONLY, footprint problem stands. Invented 3-story window grid removed; north facade modelled: 3 plate-glass businesses between square piers, concrete band, stacked stone door motifs, vases in niches, cartouche, blind arcading in recessed side panels, stacked scalloped parapet, perpendicular sign.

Regression/detail pass by the fixing agent (same-agent, labelled as such; NOT an independent re-judge and no new scores claimed): stage-5 candidate rendered and compared with stage 3 for over-complication/regression, window regularity and silhouette details. Verdict remains **HELD** pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 1.5, openings/bays 2.0, features 2.0, materials/color 2.5, footprint fit 1.5 (mean 1.90)

footprintFit: 1.5
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Fragment footprint still yields a narrow tower-box, not the tall theater; scalloped parapet, stone vases/cartouche, blind arcading and 3-business storefront base are not legible.
