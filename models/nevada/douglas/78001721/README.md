---
nrhp_ref: 78001721
name: Minden Flour Milling Company
state: nevada
county: douglas
city: Minden
address: 6th St. and U.S. 395
gers_id: 351bb2c8-411d-4178-b95f-b055945083d2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.76396455
lat: 38.9551071
eave_height_m: 11.0
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001721.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001721.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001721
anchor:
  lon: -119.76396455
  lat: 38.9551071
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005002f62ce3f05dc0a26f1cc2427a4340af3209cde4f05dc07289230f447a434084c42c6ae6f05dc0c83d02243f7a4340269419cae4f05dc0f823fbd63d7a43405002f62ce3f05dc0a26f1cc2427a4340
  bbox:
  - -119.7640634
  - 38.9550122
  - -119.7638657
  - 38.955202
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001721 — Minden Flour Milling Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). Flour mill: central 3-story brick 32x48ft full basement/attic, frame+corrugated sheds 1-3 stories 3 sides, four 45ft-high 23ft-dia steel silos sheet-metal roof connected by 3.5-story corrugated enclosure, overall 56x141ft, brick parapet end walls above roof (Photo 1).

## Match decision

ASSUMPTIVE <=25m: 351bb2c8 181m2 at 18.7m = central mill fragment; silos/sheds modelled from text extending beyond fragment, footprint fit low. Chosen 351bb2c8-411d-4178-b95f-b055945083d2 v1, 181.0 m2, dist
18.7 m, score 21.3, sources ['Esri Community Maps'], evidence
['dist 18.7m']. Anchor = footprint ring vertex-mean (-119.76396455, 38.9551071),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 14.6x9.8 m
   (frame u at 63 deg) + wings/roof per evidence.
2. Openings/features: 4 front / 3 side bays,
   3 stories, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: silos, shedwing; sign lettering not modelled.

Heights: eave 11.0 m, total 12.4 m (text/photos;
Overture height None). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: silos at true 13.7 m height / 7.0 m dia in row with sheet-metal cone roofs, 3.5-story corrugated enclosure, brick parapet end walls above roof, sheds on 3 sides with roofs; fragment-footprint/partial-complex flag retained. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 78001721 Minden Flour Milling Company

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 1.5 (mean 2.30)

footprintFit: 1.5
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Four 45 ft/23 ft-dia silos are scaled down and clustered at one corner on a fragment footprint; overall 56x141 ft complex, parapet end walls and 3-sided sheds are not represented.

Fixes for next round:
- Footprint problem: fragment-only match — rematch full mill complex or label partial; silos at true 13.7 m height/7 m dia in documented row
- Brick parapet end walls above roof; 3.5-story corrugated enclosure connecting silos
- Frame/corrugated sheds 1-3 stories on 3 sides instead of blank wedge

Stage-5 fix applied (sculptor, not a re-judge): silos at true 13.7 m height / 7.0 m dia in row with sheet-metal cone roofs, 3.5-story corrugated enclosure, brick parapet end walls above roof, sheds on 3 sides with roofs; fragment-footprint/partial-complex flag retained. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.5, openings/bays 3.0, features 3.5, materials/color 3.0, footprint fit 1.5 (mean 2.90)

footprintFit: 1.5
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Silos at true scale in a row with enclosure and sheds now read; controlling discrepancy is fragment footprint/partial complex, plus mill parapet end walls weakly modelled.
