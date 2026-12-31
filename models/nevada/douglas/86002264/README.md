---
nrhp_ref: 86002264
name: Farmers Bank of Carson Valley
state: nevada
county: douglas
city: Minden
address: 1597 Esmeralda Ave.
gers_id: 7fb37111-6d34-4181-95e8-dabdf4c89b86
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.76377497499999
lat: 38.953608875
eave_height_m: 8.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002264.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002264.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002264
anchor:
  lon: -119.76377497499999
  lat: 38.953608875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ce88d2dee0f05dc0665e58480a7a4340b2eec451def05dc0fd321823127a434080b74082e2f05dc0b48e4f6d157a4340d2f1e20ee5f05dc0b27966930d7a4340ce88d2dee0f05dc0665e58480a7a4340
  bbox:
  - -119.7639806
  - 38.9534388
  - -119.7635693
  - 38.9537789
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
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002264 — Farmers Bank of Carson Valley

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1916-18 Farmers Bank (successor) 2-story beige brick S/E red N/W, flat roof low parapet, soldier-course cornice terra-cotta Greek fret + garlands, monumental engaged portico piers+Ionic columns principal elevations, recessed central entry S terra-cotta surround, diamond-light transoms 1st (Photo 1).

## Match decision

score 39.3 at 0.7m margin 19.2. Chosen 7fb37111-6d34-4181-95e8-dabdf4c89b86 v2, 740.5 m2, dist
0.7 m, score 39.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['dist 0.7m']. Anchor = footprint ring vertex-mean (-119.76377497499999, 38.953608875),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 26.9x22.3 m
   (frame u at 63 deg) + wings/roof per evidence.
2. Openings/features: 5 front / 5 side bays,
   2 stories, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: parapet, portico4, band, steps; sign lettering not modelled.

Heights: eave 8.4 m, total 9.2 m (text/photos;
Overture height 9.559706687927246). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: engaged piers+Ionic columns integral to S/E facades with entablatures (floating porch removed), recessed entry with terra-cotta surround, fret/garland band+medallions, diamond-transom cues, beige S/E vs red N/W split. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 86002264 Farmers Bank of Carson Valley

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 3.0, features 2.0, materials/color 2.5, footprint fit 3.5 (mean 2.70)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Monumental engaged portico (piers+Ionic columns on principal elevations) is replaced by a floating porch roof on thin posts; terra-cotta fret/garlands and diamond-light transoms absent.

Fixes for next round:
- Engaged piers+Ionic columns integral to S/E facades, recessed central entry with terra-cotta surround
- Soldier-course cornice with Greek fret/garland band; low parapet
- Beige S/E vs red N/W brick; diamond-light first-floor transoms

Stage-5 fix applied (sculptor, not a re-judge): engaged piers+Ionic columns integral to S/E facades with entablatures (floating porch removed), recessed entry with terra-cotta surround, fret/garland band+medallions, diamond-transom cues, beige S/E vs red N/W split. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 3.5 (mean 3.10)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Engaged piers/Ionic columns now integral but front reads hollow/recessed; terra-cotta fret/garlands, medallions and diamond transoms are not legible.
