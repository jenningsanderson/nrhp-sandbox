---
nrhp_ref: 86002263
name: Minden Butter Manufacturing Company
state: nevada
county: douglas
city: Minden
address: 1617 Water St.
gers_id: add8987b-534b-4949-b58c-b1da0a4b4a95
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.76407219545455
lat: 38.95564404090909
eave_height_m: 7.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002263
anchor:
  lon: -119.76407219545455
  lat: 38.95564404090909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000a68e9fd7e9f05dc0cc8179234e7a4340a05b9ebde9f05dc0d88b570f4e7a4340f22213f0ebf05dc041cb040d477a434069b23511ecf05dc0b23e2f26477a4340e055c50aedf05dc0f50b1b0a447a4340f295404aecf05dc0ccd42478437a4340f8b13852ecf05dc05b61fa5e437a43401e0a5520e9f05dc0209738f2407a434086b9933ee3f05dc094fab2b4537a434026b15a4fe3f05dc04c3448c1537a434016aefd53e0f05dc012b57e445d7a4340d51d30b4dff05dc0c531dcca5c7a4340d6541685ddf05dc0cd3747c2637a4340ff40b96ddff05dc0313f3734657a43406284f068e3f05dc0bb95ca80587a434067cb5e5be4f05dc00e7a8038597a4340ba22426de5f05dc03d128a085a7a43402b20a3f2e5f05dc001e0336d5a7a434084aa871ee7f05dc039bde6b0567a4340369a12ffe6f05dc05d099398567a4340897b2c7de8f05dc09ba9b5d5517a4340716770a5e8f05dc0899ae8f3517a4340a68e9fd7e9f05dc0cc8179234e7a4340
  bbox:
  - -119.7644679
  - 38.955107
  - -119.7635205
  - 38.9562135
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002263 — Minden Butter Manufacturing Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). Minden Butter Co: red-brick masonry flat roof low parapet concrete cap molded cornice decorative brickwork, principal S elevation 2-story gable parapet, entries either side double brick pilasters molded cornice, 1/1 sash (plate glass c.1970 same openings), belt course; 2-story corrugated metal industrial rear attachment c.1970 not modelled as historic (Photo 1).

## Match decision

score 54.0 name exact dist 11m BUT merged plant footprint 2378.9m2 132m long; masonry front block modelled near point, fit low. Duplicate add8987b also top for 86002266 (wrong point there) and 78001721 namesake. Chosen add8987b-534b-4949-b58c-b1da0a4b4a95 v1, 2378.9 m2, dist
11.0 m, score 54.0, sources ['OpenStreetMap'], evidence
['dist 11.0m', "name-sim 1.00 'Minden Butter Manufacturing Company'"]. Anchor = footprint ring vertex-mean (-119.76407219545455, 38.95564404090909),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 26.0x16.0 m
   (frame u at 64 deg) + wings/roof per evidence.
2. Openings/features: 6 front / 3 side bays,
   2 stories, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: parapet, pilasters, band, gableparapet; sign lettering not modelled.

Heights: eave 7.2 m, total 8.4 m (text/photos;
Overture height None). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: full-width 2-story gable parapet on principal elevation, paired entries with double pilasters+capitals, belt course/molded cornice/concrete cap, side/rear grids reduced; duplicate/merged GERS flag retained prominently. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 86002263 Minden Butter Manufacturing Company

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.0, materials/color 3.0, footprint fit 1.5 (mean 2.30)

footprintFit: 1.5
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Merged 2,378.9 m2/132 m plant footprint (also claimed for courthouse/mill namesakes); gable parapet is a token bump, paired entries with double pilasters absent.

Fixes for next round:
- Footprint problem: duplicate/merged GERS — resolve identity vs 86002266/78001721 before shipping as located model
- Principal south elevation: 2-story gable parapet full width, entries either side, double brick pilasters, molded cornice
- Belt course, decorative brickwork, concrete parapet cap; 1/1 sash

Stage-5 fix applied (sculptor, not a re-judge): full-width 2-story gable parapet on principal elevation, paired entries with double pilasters+capitals, belt course/molded cornice/concrete cap, side/rear grids reduced; duplicate/merged GERS flag retained prominently. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 2.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 1.5 (mean 2.60)

footprintFit: 1.5
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Paired entries present but sloped dark roof contradicts flat roof/low parapet and gable parapet/pilasters are weak; merged/duplicate 2,378.9 m2 plant footprint remains controlling.
