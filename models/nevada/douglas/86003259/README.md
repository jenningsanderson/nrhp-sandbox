---
nrhp_ref: 86003259
name: Friday's Station
state: nevada
county: douglas
city: Stateline
address: US 50 between Kingsbury Grade and Loop Rd.
gers_id: 92a1e00e-6b91-4329-8337-87756ea04104
overture_version: 1
status: finished
held_reason: null
lon: -119.935805775
lat: 38.96566305
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003259.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003259.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003259
anchor:
  lon: -119.935805775
  lat: 38.96566305
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008cc11e6ee2fb5dc0e01115aa9b7b43400ef62686e4fb5dc0a30799bf9d7b4340c6127b0de6fb5dc0c3a27d079a7b43400e3edef5e3fb5dc000adf9f1977b43408cc11e6ee2fb5dc0e01115aa9b7b4340
  bbox:
  - -119.9359163
  - 38.9655745
  - -119.9356952
  - 38.9657516
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003259 — Friday's Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1860 Friday's Station 2.5-story frame Greek Revival inn, horizontal siding cornerboards, shingled gable boxed cornice eave returns, 2 interior wood chimneys, two-tier verandah shed roof full length square posts criss-cross balustrade 2nd, 6/6 sash shutters, central entry sidelights pilasters cornice. Log blacksmith/stable rear not modelled (Photo 1).

## Match decision

NAME-EXACT reassignment: 92a1e00e 'Friday's Station' 196.8m2 at 186.2m; NRHP point offset, all other candidates score 0. Chosen 92a1e00e-6b91-4329-8337-87756ea04104 v1, 196.8 m2, dist
186.2 m, score 25.0, sources ['OpenStreetMap'], evidence
["name-sim 1.00 'Friday's Station'"]. Anchor = footprint ring vertex-mean (-119.935805775, 38.96566305),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 13.8x12.1 m
   (frame u at 57 deg) + wings/roof per evidence.
2. Openings/features: 5 front / 3 side bays,
   2 stories, principal entry.
3. Materials/refinement: clapboard texture, palette from text/photos,
   features: porch, balcony, chimneys2, band; sign lettering not modelled.

Heights: eave 6.6 m, total 9.4 m (text/photos;
Overture height None). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: two-tier verandah with balcony-floor break, square posts both tiers, dense criss-cross balustrade, shutters, sidelights/pilasters/entry cornice, cornerboards, eave returns; 186 m NRHP-point offset documented. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 86003259 Friday's Station

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 3.5 (mean 3.20)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Closest of the set, but two-tier verandah reads as single tall porch; criss-cross balustrade, shutters and eave returns missing. Name-exact match 186 m from NRHP point needs anchor note.

Fixes for next round:
- Two-tier verandah: shed roof, square posts, criss-cross balustrade at 2nd tier
- 6/6 sash with shutters; central entry sidelights/pilasters/cornice; boxed cornice eave returns
- Document NRHP-point offset/anchor verification in README/index

Stage-5 fix applied (sculptor, not a re-judge): two-tier verandah with balcony-floor break, square posts both tiers, dense criss-cross balustrade, shutters, sidelights/pilasters/entry cornice, cornerboards, eave returns; 186 m NRHP-point offset documented. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.5 (mean 3.50)

footprintFit: 3.5
footprintProblem: false

Verdict: **PUBLISHABLE** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Two-tier verandah, balustrade, shutters and chimneys now read; remaining gap is simplified criss-cross balustrade/eave returns and the documented 186 m NRHP-point offset (name-exact footprint retained).
