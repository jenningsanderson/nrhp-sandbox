---
nrhp_ref: 100002071
name: Ely City Hall and Fire Station
state: nevada
county: white_pine
city: Ely
address: 501 Mill St.
gers_id: 3f61f9a7-17be-4bb5-a9d9-a725dfa26346
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.8951023375
lat: 39.2469283375
eave_height_m: 7.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002071.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002071.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002071
anchor:
  lon: -114.8951023375
  lat: 39.2469283375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d5fa6c2e48b95cc0080f89319f9f434033e02c254bb95cc067bb9dd89e9f4340ecbd9de94ab95cc0fefcad539b9f43408c2b2e8e4ab95cc00a359e639b9f4340c26f9e454ab95cc083bf5fcc969f4340ffefe3c347b95cc018096d39979f4340a648be1248b95cc045a973fb9b9f43408ed8ddf247b95cc03fa484059c9f4340d5fa6c2e48b95cc0080f89319f9f4340
  bbox:
  - -114.8952115
  - 39.2467895
  - -114.8950052
  - 39.2470457
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 4ebc4abd-c5a7-48c2-9289-ea4e9dcbc2d1
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002071 — Ely City Hall and Fire Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1928 Classical Revival 2-story blond-red brick city hall, patterned quoins 1st floor, metal belt bands, projected eave/parapet, 1.5-story garage/fire addition N, 4/1 sash upper, siren NE roof corner.

## Match decision

score 134.5 point-in-footprint name Ely City Hall polygon-overlap 0.98. Chosen 3f61f9a7-17be-4bb5-a9d9-a725dfa26346 v1, 390.8 m2, dist
0.0 m, score 134.5, sources ['OpenStreetMap'], evidence
['point-in-footprint', 'dist 0.0m', 'polygon-overlap 0.98 of footprint', "name-sim 0.60 'Ely City Hall'"]. Anchor = footprint ring vertex-mean (-114.8951023375, 39.2469283375),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 24.7x14.2 m
   (frame u at 96 deg) + wings/roof per evidence.
2. Openings/features: 6 front / 3 side bays,
   2 stories, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: parapet, band, steps, garagedoor; sign lettering not modelled.

Heights: eave 7.6 m, total 8.2 m (text/photos;
Overture height None). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 fix (2026-12-30, per JUDGE.md)

Fire addition moved to north (+u) end inside footprint with 3 sliding garage doors, unmasking east front; original garage north of entry, patterned 1st-floor quoins, metal belt bands, projected eave, NE roof siren, 4/1 sash rhythm.

Same-agent regression/detail check (not independent, no new scores): stage-5 render compared with stage-3; window regularity/bay rhythm and silhouette details checked against nomination text; no generic all-elevation grid reintroduced, no regular windows made irregular. Status remains held pending independent re-judge.

## Judge reviews

# Judge review — 100002071 Ely City Hall and Fire Station

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 3.5 (mean 3.00)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Garage/fire addition sits as a blank box masking the front elevation instead of the documented 1.5-story north addition; quoins, belt bands and roof siren are absent/tiny.

Fixes for next round:
- Move/resize fire addition to north side with a real garage bay facing out; unmask front bays
- Add patterned quoins (1st floor), metal belt bands, projected eave; model siren at NE roof corner
- Check 6-bay rhythm against photo; 4/1 sash proportions upper floor

## Stage-5 fix (2026-12-30)

Fire addition moved to north (+u) end inside footprint with 3 sliding garage doors, unmasking east front; original garage north of entry, patterned 1st-floor quoins, metal belt bands, projected eave, NE roof siren, 4/1 sash rhythm.

Regression/detail pass by the fixing agent (same-agent, labelled as such; NOT an independent re-judge and no new scores claimed): stage-5 candidate rendered and compared with stage 3 for over-complication/regression, window regularity and silhouette details. Verdict remains **HELD** pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 3.5 (mean 2.80)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Large hipped roof contradicts projected-eave/parapet Classical Revival block; quoins, belt bands and siren remain token/invisible and garage addition reads as plain rear box.
