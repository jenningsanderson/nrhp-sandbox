---
nrhp_ref: 75000180
name: Rhodes Cabin
state: nevada
county: white_pine
city: Baker
address: Lehman Caves National Monument
gers_id: d9070f76-701b-46b2-900e-fcde8818164d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.21977724999999
lat: 39.0060744
eave_height_m: 2.45
total_height_m: 3.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000180.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000180.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000180
anchor:
  lon: -114.21977724999999
  lat: 39.0060744
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d42f6c28108e5cc0534dff48c7804340bcbcefce108e5cc0ff62111ec8804340fd63c680118e5cc0710a86cec680434015d742da108e5cc0c4f473f9c5804340d42f6c28108e5cc0534dff48c7804340
  bbox:
  - -114.2198183
  - 39.0060417
  - -114.2197362
  - 39.0061071
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 4ebc4abd-c5a7-48c2-9289-ea4e9dcbc2d1
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000180 — Rhodes Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1928 one-room log cabin 19x11ft, chinked logs, plank/sod roof on log beams (restored, concrete footing, cement chinking), front+side doors, 2 windows back 1 end 1 front (Photo 1).

## Match decision

NAME-EXACT reassignment: d9070f76 'Rhodes Cabin' 25.6m2 at 63.6m; rejected cb79c598 Great Basin Visitor Center merged 1079.7m2 at 4.9m. Chosen d9070f76-701b-46b2-900e-fcde8818164d v1, 25.6 m2, dist
63.6 m, score 25.0, sources ['OpenStreetMap'], evidence
["name-sim 1.00 'Rhodes Cabin'"]. Anchor = footprint ring vertex-mean (-114.21977724999999, 39.0060744),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 5.8x3.4 m
   (frame u at 50 deg) + wings/roof per evidence.
2. Openings/features: 2 front / 1 side bays,
   1 story, principal entry.
3. Materials/refinement: clapboard texture, palette from text/photos,
   features: brackets; sign lettering not modelled.

Heights: eave 2.4 m, total 3.4 m (text/photos;
Overture height None). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 fix (2026-12-30, per JUDGE.md)

Low plank/sod roof (ridge 3.05 m, minimal overhang) on log beams; chinked log courses, saddle-notched corners, concrete footing; exact openings (front+side doors, 2 back/1 end/1 front small windows); invented brackets removed, proportions shrunk to 19x11 ft.

Same-agent regression/detail check (not independent, no new scores): stage-5 render compared with stage-3; window regularity/bay rhythm and silhouette details checked against nomination text; no generic all-elevation grid reintroduced, no regular windows made irregular. Status remains held pending independent re-judge.

## Judge reviews

# Judge review — 75000180 Rhodes Cabin

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.0, openings/bays 2.0, features 1.5, materials/color 2.0, footprint fit 3.5 (mean 2.20)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Roof is a steep, hugely overhanging gable; photo/text show low plank/sod roof on log beams. Openings are oversized generic windows, no log/chinking reading, invented eave brackets.

Fixes for next round:
- Flatten roof to low plank/sod profile with minimal overhang on log beams
- Log-wall texture with chinking, saddle-notched corners, concrete footing; exactly front+side doors, 2 back/1 end/1 front small windows
- Remove brackets; shrink window/door proportions to 19x11 ft cabin scale

## Stage-5 fix (2026-12-30)

Low plank/sod roof (ridge 3.05 m, minimal overhang) on log beams; chinked log courses, saddle-notched corners, concrete footing; exact openings (front+side doors, 2 back/1 end/1 front small windows); invented brackets removed, proportions shrunk to 19x11 ft.

Regression/detail pass by the fixing agent (same-agent, labelled as such; NOT an independent re-judge and no new scores claimed): stage-5 candidate rendered and compared with stage 3 for over-complication/regression, window regularity and silhouette details. Verdict remains **HELD** pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 2.5, footprint fit 3.5 (mean 3.00)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Low roof and log coursing improved, but roof is still a thick overhanging slab and pale walls do not read as chinked logs; proportions remain elongated.
