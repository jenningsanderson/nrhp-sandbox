---
nrhp_ref: '93001358'
name: Byrnside--Beirne--Johnson House
state: west-virginia
county: monroe
city: Union
address: Co. Rd. 13 S of Union
gers_id: f8988fd0-346a-4468-bd40-ec068b0b2c3e
overture_version: 4
status: finished
held_reason: null
lon: -80.53839832222222
lat: 37.575128388888885
eave_height_m: 7.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001358.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001358.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001358
anchor:
  lon: -80.53839832222222
  lat: 37.575128388888885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000bb6114f762254c00d28e5ff9fc94240292e7d9e752254c014a9d5fc9dc94240118dee20762254c02c616d8c9dc942407198c349752254c04b9af5189bc94240006d50a0742254c0e01115aa9bc9424077b7578b742254c00430af6d9bc942407e946cd0722254c0f7f186ea9cc94240be66b96c742254c0d798219fa1c942400bb6114f762254c00d28e5ff9fc94240
  bbox:
  - -80.538471
  - 37.5750457
  - -80.5382577
  - 37.5752448
publishable: true
footprint_problem: partial
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93001358 — Byrnside--Beirne--Johnson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (stage 4 = independent judge gate, no geometry change; stage-6 = candidate, held pending independent re-judge).

## Evidence

Section7: large 2.5-story five-bay front, two-story rear wing, T plan, cut limestone foundation + large limestone gable-end chimneys, south front two-story gable-end porch c.1900 shingled gable turned posts/balustrade, board-and-batten white siding decorative belt, standing-seam tin roof, 2/2 sash green louvered shutters, partial return cornice, rear wing porches. Footprint 236m2 T-ish; model main+rear wing.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/93001358-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 38.6, dist 1.4m, area 236.9m2, name None, evidence ['dist 1.4m']; flag: T-plan approximated in rotated frame.
Anchor = footprint ring vertex-mean (-80.53839832222222, 37.575128388888885), never the NRHP point [-80.53843061299995, 37.57505595400005].
Footprint 236.9 m2, dist 1.4 m, score 38.6, sources ['Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (clapboard), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 7.4 m, total 11.2 m. 2.5 stories + steep gable.
No Mapillary used. Fixer did not judge; held pending independent re-judge. `render.png` is a shaded front (south-porch) three-quarter view of the stage-6 candidate, so the porch and side-gable roof are legible; the default isometric view looks at the rear wing.

4. Judge gate: independent judge HELD, mean 3.20 (3.5/3.5/2.5/3.5/3.0); largest discrepancy: two-story south gable-end porch not readable - detached tall thin posts at left in render, no shingled gable/turned-post balustrade; large limestone end chimneys undersized/pale
5. Stage-5 fix: Two-story porch rebuilt attached at floor heights (upper posts no longer float to 12.58 m): lower+upper decks, turned posts with collars, balustrades both levels front+sides, shingled gable porch roof + entablature; large limestone end chimneys from the ground with stone banding; board-and-batten strips and green shutters on the front.

## Stage-5 fix (fixer did not judge)

Two-story porch rebuilt attached at floor heights (upper posts no longer float to 12.58 m): lower+upper decks, turned posts with collars, balustrades both levels front+sides, shingled gable porch roof + entablature; large limestone end chimneys from the ground with stone banding; board-and-batten strips and green shutters on the front.

`candidate.gltf` then equalled `rounds/stage-5.gltf` (hash-verified). Status remained **held** pending independent re-judge.

6. Re-judge gate: independent re-judge HELD, mean 3.40 (3.5/3.5/3.5/3.5/3.0); largest discrepancy: porch at render edge/not readable and steep main roof reads hip/pyramidal; rear wing elevations sparse.
7. Stage-6 fix: documented side-gable main roof made explicit - single-plane slopes (panelized quads fanned diagonally and read hip/pyramidal), full-length ridge cap, barge trim up both gable slopes, partial-return cornice at both gable ends (nomination: chimneys "centered on the gable ends", "partial return of the cornice"); porch shingle bands on the shingled gable, thicker turned posts, lower side balustrades, upper balcony door; rear-wing upper windows and brick chimney; front render.

## Stage-6 fix (fixer did not judge)

Documented side-gable main roof made explicit - single-plane slopes (panelized quads fanned diagonally and read hip/pyramidal), full-length ridge cap, barge trim up both gable slopes, partial-return cornice at both gable ends; porch shingle bands, thicker turned posts, lower side balustrades, upper balcony door; rear-wing upper windows and brick chimney. `render.png` rebuilt as a shaded front (south-porch) three-quarter view of the stage-6 candidate.

`candidate.gltf` = `rounds/stage-6.gltf` (hash-verified). Status remains **held** pending independent re-judge - no self-judge, no score claimed for the fix.

## Judge reviews

# Independent Judge — 93001358 Byrnside--Beirne--Johnson House

Independent judge (did not sculpt). Reviewed README evidence, render.png, sculpt.py and cache-wv8 specs.
Rubric: Massing / Openings / Features / Materials / Footprint, each /5. Pass: mean >= 3.5, no score < 3, footprint >= 3.

2.5-story five-bay white board-and-batten main block, rear wing (T plan approximated in rotated frame), green 2/2 sash read.

Final scores: 3.5/3.5/2.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: two-story south gable-end porch not readable - detached tall thin posts at left in render, no shingled gable/turned-post balustrade; large limestone end chimneys undersized/pale
footprintProblem: partial

## Independent Re-judge (stage-5)

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Two-story porch geometry attached with balustrades and limestone chimneys present, but porch is at render edge/not readable and steep main roof reads hip/pyramidal; rear wing elevations sparse.
footprintProblem: partial
