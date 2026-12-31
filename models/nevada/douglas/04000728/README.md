---
nrhp_ref: 04000728
name: Reese--Johnson--Virgin House
state: nevada
county: douglas
city: Genoa
address: 193 Genoa Ln.
gers_id: 5e97614e-229a-4785-b0dd-0485691643f6
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.84532555
lat: 39.003261775
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000728.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000728.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000728
anchor:
  lon: -119.84532555
  lat: 39.003261775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d65b5e1418f65dc0346ec5596c8043405215aea21af65dc02d077aa86d804340e6fffa8d1bf65dc0c4622f6f69804340174850fc18f65dc03c0f931568804340d65b5e1418f65dc0346ec5596c804340
  bbox:
  - -119.8454318
  - 39.0031764
  - -119.8452197
  - 39.0033465
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000728 — Reese--Johnson--Virgin House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1855 Carpenter Gothic 2-story clapboard house (Pink House), high cross-gabled wood-shake roof, jig-cut bargeboards/pendants/finials, brick chimney with Gothic insets, wrap-around porch c.1904 turned balusters/Doric columns, Gothic-arched floor-to-ceiling upstairs windows, additions E/S (Photo 1).

## Match decision

score 37.9 at 2.1m, margin 7.6; OSM name The Pink House. Chosen 5e97614e-229a-4785-b0dd-0485691643f6 v3, 216.7 m2, dist
2.1 m, score 37.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['dist 2.1m']. Anchor = footprint ring vertex-mean (-119.84532555, 39.003261775),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 14.0x13.3 m
   (frame u at 72 deg) + wings/roof per evidence.
2. Openings/features: 4 front / 3 side bays,
   2 stories, principal entry.
3. Materials/refinement: clapboard texture, palette from text/photos,
   features: porch, balcony, chimney, gothic, crossgable; sign lettering not modelled.

Heights: eave 6.2 m, total 9.0 m (text/photos;
Overture height 5.031696319580078). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: tall Gothic upper windows on front/cross-gable/gable ends, stepped jig-cut bargeboards + pendant/finials, wrap-around porch with west return + balustrade, stronger pink, rear grid reduced. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 04000728 Reese--Johnson--Virgin House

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

Largest discrepancy: Cross-gabled pink house massing is close, but jig-cut bargeboards/pendants/finials, Gothic-arched floor-to-ceiling upper windows and wrap-around porch are only token.

Fixes for next round:
- Gothic-arched tall upper windows on gable ends; bargeboard/pendant/finial silhouettes
- Wrap porch around corner with Doric columns/turned balusters (not single straight run)
- Stronger pink clapboard; brick chimney with Gothic insets; additions E/S subordinate

Stage-5 fix applied (sculptor, not a re-judge): tall Gothic upper windows on front/cross-gable/gable ends, stepped jig-cut bargeboards + pendant/finials, wrap-around porch with west return + balustrade, stronger pink, rear grid reduced. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.0, footprint fit 3.5 (mean 3.40)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Cross-gable, wrap porch, Gothic windows and bargeboard detail now read; largest gap is pale beige colour vs documented pink clapboard and heavy dark roof.
