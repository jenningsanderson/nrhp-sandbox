---
nrhp_ref: 86002262
name: Minden Inn
state: nevada
county: douglas
city: Minden
address: 1594 Esmeralda Ave.
gers_id: 171eec1e-323c-4c6d-8c6c-33ef1dc729b0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.7635487
lat: 38.95298795
eave_height_m: 10.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002262
anchor:
  lon: -119.7635487
  lat: 38.95298795
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000069eed753e1f05dc04b0c5de4f97943406bd26d89dcf05dc01d380c8bf679434037c5e3a2daf05dc01faf5120fd79434034e14d6ddff05dc04d83a279007a434069eed753e1f05dc04b0c5de4f9794340
  bbox:
  - -119.7637529
  - 38.9528364
  - -119.7633445
  - 38.9531395
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002262 — Minden Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1912-16 Minden Inn 3-story beige brick N/E/W red rear, stylized quoins ornate bracketed cornice N/W, plate glass 1st 1/1 sash upper wood surrounds brick lug sills, wooden cornice between 1st/2nd, recessed central entry N, Minden Inn sign NW corner (Photo 1).

## Match decision

score 37.7 at 2.3m margin 19.6. Chosen 171eec1e-323c-4c6d-8c6c-33ef1dc729b0 v2, 679.8 m2, dist
2.3 m, score 37.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['dist 2.3m']. Anchor = footprint ring vertex-mean (-119.7635487, 38.95298795),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 25.6x22.4 m
   (frame u at -24 deg) + wings/roof per evidence.
2. Openings/features: 7 front / 5 side bays,
   3 stories, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: parapet, band, brackets, sign, storefront; sign lettering not modelled.

Heights: eave 10.2 m, total 10.8 m (text/photos;
Overture height 8.382186889648438). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: plate-glass storefronts + recessed central entry, wooden cornice band between floors, bracketed cornice N/W, quoins, vertical sign blade at corner, beige/red elevation split (red rear overlay), rear grid reduced. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 86002262 Minden Inn

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 2.5, footprint fit 3.5 (mean 2.90)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Square 3-story block loses street facade hierarchy: plate-glass first floor, wooden cornice between floors, bracketed cornice and vertical Minden Inn sign are token/absent; beige/red elevation split not shown.

Fixes for next round:
- Plate-glass storefronts + recessed central north entry; wooden cornice band 1st/2nd
- Ornate bracketed cornice N/W, stylized quoins; vertical sign blade NW corner
- Beige brick N/E/W, red rear; verify 25.6x22.4 m plan vs footprint

Stage-5 fix applied (sculptor, not a re-judge): plate-glass storefronts + recessed central entry, wooden cornice band between floors, bracketed cornice N/W, quoins, vertical sign blade at corner, beige/red elevation split (red rear overlay), rear grid reduced. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.0, openings/bays 3.0, features 3.5, materials/color 3.0, footprint fit 3.5 (mean 3.20)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Plate-glass storefronts, sign blade and inter-floor cornice improved, but upper sash are sparse and beige/red elevation split and bracketed cornice are weak.
