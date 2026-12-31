---
nrhp_ref: 79001462
name: Carson Valley Hospital
state: nevada
county: douglas
city: Gardnerville
address: 1466 U.S. 395
gers_id: cce9ed14-87ad-4fc8-a1a3-0afbed6c29fa
overture_version: 3
status: finished
held_reason: null
lon: -119.751600375
lat: 38.94271105
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001462.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001462.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001462
anchor:
  lon: -119.751600375
  lat: 38.94271105
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000419c871318f05dc0de921cb0ab784340bd2a61b719f05dc00c25ee0cae7843400960144e1cf05dc068c416cca97843404622d9c81af05dc0872bb17ca7784340419c871318f05dc0de921cb0ab784340
  bbox:
  - -119.7517276
  - 38.9426113
  - -119.7514695
  - 38.9428116
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001462 — Carson Valley Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). Carson Valley Hospital: 2-story brick, hipped composition roof no dormers, boxed cornice ornamental bracket frieze, front porch flat roof balcony above solid brick parapet between columns, rear enclosed porch shed roof balcony, inside brick chimney SE, 8 windows front (Photo 1).

## Match decision

score 90 point-in-footprint (now Dickson Realty). Chosen cce9ed14-87ad-4fc8-a1a3-0afbed6c29fa v3, 230.8 m2, dist
0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean (-119.751600375, 38.94271105),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 18.3x10.6 m
   (frame u at 45 deg) + wings/roof per evidence.
2. Openings/features: 5 front / 4 side bays,
   2 stories, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: porch, balcony, chimney, brackets; sign lettering not modelled.

Heights: eave 6.8 m, total 9.2 m (text/photos;
Overture height 6.290150165557861). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: porch narrowed to central bays with flat roof and solid-brick-parapet balcony, true hip (inset 4.6), boxed cornice+bracket frieze, 8 front windows, rear enclosed porch/shed balcony, SE chimney. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 79001462 Carson Valley Hospital

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 4.0 (mean 3.10)

footprintFit: 4.0
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Porch spans full facade width with balcony missing; photo shows central flat-roof porch with balcony above solid brick parapet between columns. Roof reads gabled, not hipped.

Fixes for next round:
- Narrow porch to central bays; add balcony with solid brick parapet between columns
- True hipped composition roof, boxed cornice, ornamental bracket frieze
- 8 front windows arrangement; rear enclosed porch/shed balcony; SE interior chimney

Stage-5 fix applied (sculptor, not a re-judge): porch narrowed to central bays with flat roof and solid-brick-parapet balcony, true hip (inset 4.6), boxed cornice+bracket frieze, 8 front windows, rear enclosed porch/shed balcony, SE chimney. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.0, footprint fit 4.0 (mean 3.50)

footprintFit: 4.0
footprintProblem: false

Verdict: **PUBLISHABLE** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Central flat-roof porch, balcony, true hip and 8-window front now read; remaining gap is pale beige vs brick and thin balcony parapet/balustrade.
