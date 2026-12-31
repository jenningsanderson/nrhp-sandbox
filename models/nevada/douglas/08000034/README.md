---
nrhp_ref: 08000034
name: Minden Elementary School
state: nevada
county: douglas
city: Minden
address: 1638 Mono Ave.
gers_id: 3e2da93e-f241-40ce-ae1e-1f995337a807
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.7678936375
lat: 38.9537470625
eave_height_m: 5.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000034.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000034.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000034
anchor:
  lon: -119.7678936375
  lat: 38.9537470625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000075502e3226f15dc076dabf57197a43400a698d4127f15dc08ffaeb15167a4340bd89c67f26f15dc0bfc63f7d157a4340335b689d27f15dc0093df60e127a4340524fd5f324f15dc0f24817f60f7a4340713d0ad723f15dc055d40561137a4340d664d70723f15dc08ba548be127a4340e32c36f721f15dc030c4a002167a434075502e3226f15dc076dabf57197a4340
  bbox:
  - -119.7680429
  - 38.9536121
  - -119.7676981
  - 38.9538984
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000034 — Minden Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1918 Renaissance Revival T-shaped 1-story+basement red-brick elementary, raised 3-4ft, belt course, 8/8 sash, central projecting facade 3 arched openings fanlights, parapet cornice 4 medallions, white trim (description in 08000033 PDF; sheets cross-swapped).

## Match decision

score 39.0 at 1.0m, margin 30.3. Chosen 3e2da93e-f241-40ce-ae1e-1f995337a807 v2, 516.5 m2, dist
1.0 m, score 39.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['dist 1.0m']. Anchor = footprint ring vertex-mean (-119.7678936375, 38.9537470625),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 22.0x22.4 m
   (frame u at 153 deg) + wings/roof per evidence.
2. Openings/features: 5 front / 4 side bays,
   1 story, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: parapet, steps, band, arch; sign lettering not modelled.

Heights: eave 5.4 m, total 6.0 m (text/photos;
Overture height 6.943708419799805). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: central projecting pavilion with 3 full-height arched fanlight openings, 4 parapet medallions, belt course, raised basement+windows, 8/8 sash flanks, T-stem windows; generic arch grid removed. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 08000034 Minden Elementary School

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.0, materials/color 3.0, footprint fit 3.5 (mean 2.70)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: T-plan wing is a blank side box and central projecting facade with 3 arched fanlight openings is miniature; parapet medallions/belt course absent.

Fixes for next round:
- Centre projecting pavilion with 3 full-height arched openings+fanlights on principal facade
- Parapet cornice with 4 medallions, belt course, white trim; raised 3-4 ft basement
- 8/8 sash rhythm from photo; verify T orientation vs footprint

Stage-5 fix applied (sculptor, not a re-judge): central projecting pavilion with 3 full-height arched fanlight openings, 4 parapet medallions, belt course, raised basement+windows, 8/8 sash flanks, T-stem windows; generic arch grid removed. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 2.5, openings/bays 2.5, features 3.0, materials/color 3.0, footprint fit 3.5 (mean 2.90)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Central pavilion/medallions/belt course remain weak and dark hip-like roof contradicts parapet form; T-wing is a blank side box with sparse sash.
