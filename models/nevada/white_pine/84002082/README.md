---
nrhp_ref: 84002082
name: East Ely Depot
state: nevada
county: white_pine
city: East Ely
address: 11th St.
gers_id: 9dc5d578-a728-4551-9850-17fac1203aba
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.869082425
lat: 39.2593227
eave_height_m: 7.4
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002082
anchor:
  lon: -114.869082425
  lat: 39.2593227
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000eb43cd469db75cc056d5cbef34a14340b37a87dba1b75cc0ecfc361f32a14340319f07d2a0b75cc0eec627092ea143407589343b9cb75cc0589fbcd930a14340eb43cd469db75cc056d5cbef34a14340
  bbox:
  - -114.869254
  - 39.2592174
  - -114.8689106
  - 39.259428
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 4ebc4abd-c5a7-48c2-9289-ea4e9dcbc2d1
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002082 — East Ely Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). East Ely Depot 2-story rectangular high-pitch hipped asbestos roof overhang molded cornice curved rafters, rusticated tan stone ground floor, plaster 2nd, white belt course, Mission curvilinear gables N/S triple arched vent 'East Ely' lettering, shed canopy N on brackets, 2-story slanted bay N, 2/2 sash (Photo 1 south).

## Match decision

score 39.4 at 0.6m name Nevada Northern Railway Museum; margin vs distant namesake only. Chosen 9dc5d578-a728-4551-9850-17fac1203aba v2, 386.7 m2, dist
0.6 m, score 39.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['dist 0.6m']. Anchor = footprint ring vertex-mean (-114.869082425, 39.2593227),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 24.0x13.8 m
   (frame u at 21 deg) + wings/roof per evidence.
2. Openings/features: 7 front / 3 side bays,
   2 stories, principal entry.
3. Materials/refinement: ashlar texture, palette from text/photos,
   features: missiongable, band, brackets, bay, platform; sign lettering not modelled.

Heights: eave 7.4 m, total 10.6 m (text/photos;
Overture height 6.292586803436279). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 fix (2026-12-30, per JUDGE.md)

Mission curvilinear gables rebuilt as solid stepped parapets over N/S entrances with triple arched vents; high-pitch hip with overhang/curved-rafter brackets; N shed canopy on brackets, 2-story slanted bay, rusticated stone ground/plaster upper split with white belt course.

Same-agent regression/detail check (not independent, no new scores): stage-5 render compared with stage-3; window regularity/bay rhythm and silhouette details checked against nomination text; no generic all-elevation grid reintroduced, no regular windows made irregular. Status remains held pending independent re-judge.

## Judge reviews

# Judge review — 84002082 East Ely Depot

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 3.5 (mean 2.70)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Mission curvilinear gables render as thin triangular fins at the ends and roof reads gabled not high-pitch hipped; shed canopy, slanted bay and stone/plaster storey split are missing.

Fixes for next round:
- Model curvilinear Mission gables (N/S) with triple arched vents as solid parapet forms, not fins
- Restore hipped roof with overhang/curved rafters; add N shed canopy on brackets and 2-story slanted bay
- Rusticated tan stone ground floor, plaster upper, white belt course as separate materials

## Stage-5 fix (2026-12-30)

Mission curvilinear gables rebuilt as solid stepped parapets over N/S entrances with triple arched vents; high-pitch hip with overhang/curved-rafter brackets; N shed canopy on brackets, 2-story slanted bay, rusticated stone ground/plaster upper split with white belt course.

Regression/detail pass by the fixing agent (same-agent, labelled as such; NOT an independent re-judge and no new scores claimed): stage-5 candidate rendered and compared with stage 3 for over-complication/regression, window regularity and silhouette details. Verdict remains **HELD** pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 3.5 (mean 3.10)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Mission curvilinear gables read as stepped stacks rather than curved parapets; shed canopy and slanted bay are not legible in render, stone/plaster split only tonal.
