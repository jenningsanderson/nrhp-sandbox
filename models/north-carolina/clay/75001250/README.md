---
nrhp_ref: '75001250'
name: Clay County Courthouse
state: north-carolina
county: clay
city: Hayesville
address: Main St.
gers_id: 615f8daf-703e-4274-b2da-91d9224b374b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -83.81773499285714
lat: 35.04584771428571
eave_height_m: 7.8
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001250.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001250.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001250
sculpt: sculpt.py
anchor:
  lon: -83.81773499285714
  lat: 35.04584771428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000d08bc9d152f454c0458b225ae1854140b1f61cfd54f454c0c74961dee38541405738ee3955f454c0af4f4a52e385414021d73cfd56f454c07058bf3edf854140e58ddd4f57f454c0b7a8609edf85414044c18c2958f454c0e2a30fa7dd85414098ab7a5457f454c0f49e6fb0dc85414044db317557f454c0a144f064dc854140bce3b96356f454c0dd62d927db854140577a6d3656f454c08aeeb490db854140574ff74b55f454c02b76ea80da854140992a189554f454c030a3b327dc8541405de1b8e754f454c077f35487dc854140c4c6061c53f454c016212baee0854140d08bc9d152f454c0458b225ae1854140
  bbox:
  - -83.817881
  - 35.0457307
  - -83.8175549
  - 35.0460165
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 69132d1d-7844-4baf-9406-ce5164b00781 ncB3 (clay partial from 8492d9ef
    ncB)
  judge_agent: dd416701-3708-4e80-8337-67aa9f04ec3c J1 independent (did not sculpt)
  fix_agent: 54bfc7ea-965b-4f53-8d69-8676377926ca F2
  rejudge_agent: 37b9b51a-47dd-486c-a4d7-53647e27f81f RJ independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001250 — Clay County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate; stage 4 is the judge gate).
Status held: independent judge scores 3.5/3.5/3.5/3.5/2 = 3.2 HELD (see JUDGE.md); stage-5 fix applied, awaiting re-judge.

## Evidence

NPS cache-shared Text/Photos are identical 22151-byte not-digitized placeholders; NC HPO nomination CY0001 text read via search extract, no photos viewed. 1887-89 two-story T-plan vernacular Italianate brick courthouse, cross-gable roof, front central square tower projecting half its width with entry through it; five-bay main facade, double door with three-light fanlight, flanking first-level bays blank, segmental-arched end-bay windows (2/2 first, taller 4/2 second), sawtooth brick band + dentil course between floors, stuccoed scored water table; wooden tower stages above gable with scalloped shingles, pent roofs on brackets/pendants, louvered vents, sharply pitched cross-gable cap with circular vents; wide molded cornice/frieze on scallop brackets with pierced circles/acorn pendants; T crosspiece ends two bays, stem five bays long x three wide, circular louvered gable ventilators. Front taken as SE (-v in 55-degree footprint frame, facing town square/Main St) - flagged inference. Footprint 445m2 is larger than historic T alone (later addition/merged area at NE in footprint frame); historic block modelled in SW portion, footprint too-big flagged.

## Match decision

score>=34 with margin; nearest candidate, no name in Overture. Identity strong by 3.6m proximity on courthouse square, but footprint includes more than 1888 T-plan block.
Chosen GERS `615f8daf-703e-4274-b2da-91d9224b374b` v2, score 36.4, dist 3.6 m,
area 445.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-83.81773499285714, 35.04584771428571), never the NRHP point
(-83.81783380399997, 35.04574673900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s)/roof form per evidence above (u at 55°).
2. Openings/features: documented bay rhythm, doors/windows, porch/tower/portico as applicable.
3. Refinement: bands/cornice/steps/columns/chimneys as documented; ornament simplified.
5. Judge fix (largest discrepancy only): 445.3m2 footprint much larger than modelled historic T-plan, later/merged NE area unmodelled (too-big). Fix: added plain footprint-rooted later/merged mass filling the NE footprint (east block u7..17.7/v-7.5..7.1 + block u2..7/v-1.5..7.1, walls to 6.0m, low gables to 6.7m, below historic eave; height/roof inferred, no openings/detail invented); removed crosspiece-east and stem-east windows now internal to that mass. Historic T unchanged otherwise. Regression check vs stage-3: no other massing/openings changed except as stated; undocumented additions flagged by the judge removed where listed.

Eave 7.8m inferred from two tall stories (second taller than first); tower cap 14.6m inferred from three-story tower description; Overture height 8.08m not used as total. Gaps/inference flagged in held_reason and above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — clay/75001250

Scores: 3.5/3.5/3.5/3.5/2 = 3.2
Verdict: HELD
Largest discrepancy: 445.3m2 footprint is much larger than the modelled historic T-plan, leaving later/merged NE area unmodelled
footprintProblem: too-big

Massing/roof: T-plan cross-gables and central front tower with two wood stages, pent roofs and cap match text in kind; cap is single gable not sharply pitched cross-gable, front orientation inferred. Openings/bays: five-bay facade with blank flanking first-level bays, end-bay and stem windows, circular gable vents and tower vents follow text; some stem/rear counts inferred. Features: water table, sawtooth/dentil band, cornice brackets and steps present; scalloped shingles, pendants and pierced brackets not readable. Materials/color: brick palette and dark roof plausible, tower wood stages only trim-colored. Footprint fit: proximity identity strong but footprint explicitly too big for historic block; modelled T occupies only part, so fit <3.

Evidence quality: text-only for this judge (README/sculpt.py evidence summary from substitute nomination text; NPS photos not digitized/not viewed, no real photos, no Mapillary). Confidence is therefore capped; unseen elevations, exact colors, heights and some bay counts are inference. Render viewed: render.png via pipeline/render_gltf_png.py (isometric painter render; wall texture not shown, some openings occluded by sorting, so code was checked alongside render).
Judge independence: NC independent judge J1, did not sculpt this model; local only, no GitHub. Sculpt.py/README/index not edited.
Regression/detail check: arched windows regular, blank bays preserved; tower silhouette is staged with pent roofs (not a spire/statue), circular vents present, no chimneys/signage documented or added.

## Independent re-judge (RJ, stage-5 fix round)

Judge: NC independent re-judge RJ (did not sculpt/fix this model; no sculpt.py edits). Local only, no GitHub. Method: read README.md, JUDGE.md and sculpt.py; rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf with pipeline/render_gltf_png.py; regression-checked stage-5 against stage-3. Evidence text-only (substitute nomination text; NPS PDFs placeholders, no photos, front orientation inferred). Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/3.5/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: The later/merged NE footprint area is now filled, but only by a plain blank-walled mass with inferred height/roof and no openings or detail, which dominates the east side in render and is undocumented as modelled; tower cap is still a single gable, not the documented sharply pitched cross-gable.
footprintProblem: too-big

Critique: Footprint fit improves from stage-3: east block plus block north of the crosspiece fill the 445.3 m2 polygon below the historic eave, and crosspiece-east/stem-east windows now internal to that mass were removed. Historic T-plan cross-gables, central front tower with two wood stages/pent roofs, five-bay facade with blank flanking first-level bays, segmental-arched end/stem windows, circular gable vents, water table, sawtooth/dentil band and cornice brackets retained. But the merged mass is a crude placeholder in massing/materials terms (same brick palette assumed, blank elevations), so massing drops and the mean stays below the bar despite the footprint gain.
Regression vs stage-3: historic block unchanged otherwise; arched windows regular, blank bays preserved, tower silhouette staged with pent roofs (not spire/statue), no chimneys/signage added; new blank merged mass is the regression to detail or document next.
