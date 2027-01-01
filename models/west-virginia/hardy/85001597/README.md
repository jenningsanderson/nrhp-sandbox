---
nrhp_ref: '85001597'
name: Inskeep, P. W., House
state: west-virginia
county: hardy
city: Moorefield
address: W.VA 55
gers_id: e53fea8e-f139-4983-957f-6600d73268ca
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -78.95651772222222
lat: 39.0704026
eave_height_m: 7.0
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001597.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001597.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001597
anchor:
  lon: -78.95651772222222
  lat: 39.0704026
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004e65ac9138bd53c0b8bd930502894340a74e513f39bd53c09aa4e8370289434036374b6e39bd53c06b2684b300894340a9fe9cdd35bd53c01eeb98a9ff8843405015f82f35bd53c0b6df3543058943403d8dc58036bd53c0bc6e5ba5058943404ff8b6aa36bd53c00a9c114a0489434096cff23c38bd53c06f6182bf048943404e65ac9138bd53c0b8bd930502894340
  bbox:
  - -78.9566303
  - 39.0703022
  - -78.9563713
  - 39.0704848
publishable: false
footprint_problem: assumptive
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001597 — Inskeep, P. W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage 4 = independent judge gate, no geometry change; stage-5 = candidate, held pending independent re-judge).

## Evidence

Inventory Section7/10: 1876 brick common bond, stone foundation, standing-seam metal, Gothic steep front-facing gable + Italianate label mouldings + Greek Revival trabeated entrance entablature/pilasters/over-sidelights, prosperous farmhouse. Plan sketch OCR illegible; bay/story count inferred 2-story 3-bay front-gable wing + side block from footprint/photo, labelled inference. Footprint 277m2 complex.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/85001597-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 39.7, dist 0.3m, area 277.5m2, name None, evidence ['dist 0.3m']; flag: plan/bays inferred; complex footprint.
Anchor = footprint ring vertex-mean (-78.95651772222222, 39.0704026), never the NRHP point [-78.95656460799995, 39.07043782900007].
Footprint 277.5 m2, dist 0.3 m, score 39.7, sources ['Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (brick), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 7.0 m, total 10.9 m. 2 stories + steep front gable (Gothic).
No Mapillary used. Fixer did not judge; held pending independent re-judge.

4. Judge gate: independent judge HELD, mean 3.10 (3.0/3.0/3.0/4.0/2.5); largest discrepancy: plan/bays inferred from illegible sketch; steep Gothic front gable and side block roofs intersect chaotically, Italianate label mouldings/Greek Revival entablature not readable
5. Stage-5 fix: Plan re-read from the nomination photo: steep Gothic front-gable wing (gable to front, Gothic attic window) beside a lower side block with porch across its front only; stepped eaves/ridges and junction pier end the chaotic roof intersection; Italianate label mouldings over front sash; Greek Revival entablature + pilasters at the trabeated entrance. Bays still inferred from illegible sketch - held.

## Stage-5 fix (fixer did not judge)

Plan re-read from the nomination photo: steep Gothic front-gable wing (gable to front, Gothic attic window) beside a lower side block with porch across its front only; stepped eaves/ridges and junction pier end the chaotic roof intersection; Italianate label mouldings over front sash; Greek Revival entablature + pilasters at the trabeated entrance. Bays still inferred from illegible sketch - held.

`candidate.gltf` = `rounds/stage-5.gltf` (hash-verified); `render.png` rebuilt from the stage-5 candidate. Status remains **held** pending independent re-judge - no self-judge, no score claimed for the fix.

## Judge reviews

# Independent Judge — 85001597 Inskeep, P. W., House

Independent judge (did not sculpt). Reviewed README evidence, render.png, sculpt.py and cache-wv8 specs.
Rubric: Massing / Openings / Features / Materials / Footprint, each /5. Pass: mean >= 3.5, no score < 3, footprint >= 3.

Brick massing and steep front gable present, but complex footprint and inferred plan are not convincingly resolved.

Final scores: 3/3/3/4/2.5 = 3.10
Verdict: HELD
Largest discrepancy: plan/bays inferred from illegible sketch; steep Gothic front gable and side block roofs intersect chaotically, Italianate label mouldings/Greek Revival entablature not readable
footprintProblem: assumptive
