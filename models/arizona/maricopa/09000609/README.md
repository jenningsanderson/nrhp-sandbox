---
nrhp_ref: 09000609
name: Bennitt Mansion
state: arizona
county: maricopa
city: Phoenix
address: 126 E. County Club Dr.
gers_id: f2a54675-aa64-45c2-bf30-0aecbffe1400
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.05871627
lat: 33.48061473
eave_height_m: 6.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000609.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000609.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000609
sculpt: sculpt.py
anchor:
  lon: -112.05871627
  lat: 33.48061473
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000084674293c4035cc0a9fa95ce87bd4040b3ebde8ac4035cc00bd3f71a82bd40406d59be2ec3035cc00bd3f71a82bd40405517f032c3035cc04b5af10d85bd40405665df15c1035cc01bd6541685bd40406ea7ad11c1035cc087c0914083bd40409e5f94a0bf035cc087c0914083bd40409e5f94a0bf035cc081cf0f2384bd4040e50b5a48c0035cc081cf0f2384bd4040b587bd50c0035cc049f25cdf87bd404084674293c4035cc0a9fa95ce87bd4040
  bbox:
  - -112.058873
  - 33.480533
  - -112.058571
  - 33.480709
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000609 — Bennitt Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting independent re-judge.

## Evidence (Section 7 read; photos viewed where digitized)

1928 Spanish Colonial Revival two-story adobe mansion 5084sqft, low-pitched hip clay tile roof, dark shallow overhangs/heavy rafters, plastered adobe with art-stone trim, arched front doorway with stone jambs/voussoirs, paired French doors above entry, narrow arched stained-glass windows by door, paired casements, solarium east with arched windows, wrought-iron balconet, sketch plan in text viewed (garage/guest west separate, not modelled). Photos in text.

## Match decision

Chosen GERS `f2a54675-aa64-45c2-bf30-0aecbffe1400` v2, score 22.8, dist 17.2 m,
area 341.5 m², sources OpenStreetMap, Microsoft ML Buildings, margin vs best other candidate -1.6.
Chosen candidate1 score22.8 dist17.2m area341.5m2 U/L shape matches sketch-plan mansion around terrace; nearer candidate0 362.9m2 long L west rejected as neighbour/garage-side mass by plan convergence. identity_held (score<34, nearest<=25 assumptive).
Anchor = footprint ring vertex-mean (-112.05871627, 33.48061473), never the NRHP point
(-112.05893223499999, 33.48085486900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.
5. Fix round (stage-5, regression-checked vs stage-3): balconet moved from entry to SE bedroom front window; solarium lowered to one story (3.4 m eave); chimney, heavy rafter tails, and narrow arched stained-glass windows by the entry added as documented. Plan-convergence identity cap unchanged.

Palette wall [0.86, 0.8, 0.7] / roof [0.6, 0.34, 0.24] / dark glass [0.08, 0.11, 0.15],
texture stucco. Heights eave 6.2 m / total 8.4 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 09000609 Bennitt Mansion (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read including sketch plan; Photos PDF placeholder, photos/figures in text only. Identity held: plan-convergence reassignment.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 3.5/3.5/3.0/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: Plan-convergence identity (score 22.8, nearer footprint rejected) caps the verdict; the balconet is placed over the entry instead of the southeast bedroom window, and the one-story solarium is modelled as a 5.2 m two-story block
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

Two-story U-plan adobe mansion, low-pitched clay-tile hips, arched entry with French doors above, arched solarium windows, corner art-stone trim boxes and regular paired casements match the Spanish Colonial Revival description in broad form. Missing: chimney, dark shallow overhangs/heavy rafters, and narrow arched stained-glass windows flanking the door. Stucco palette/TEXTURE (renderer-ignored) and tile roof are correct.

## Regression + detail check

Regression/detail: balconet/solarium/arches are evidenced features but balconet placement and solarium height are wrong; openings otherwise regular/on-plane, no bowtie geometry. Render painter shards on hip roofs are renderer artifacts, not geometry. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.

## Re-judge (stage-5, separate agent, tranche az8-1)

Independent re-judge, separate from sculptor/judge/fixer. Candidate = stage-5 front + opposite renders (candidate.gltf hash equals rounds/stage-5.gltf) compared against Section 7/photos, README palette, and stage-3 front render for regression. Renderer ignores wall texture; painter shards on segmented caps/hips are renderer artifacts, not geometry.

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Plan-convergence identity (score 22.8, nearer footprint rejected) caps the verdict; solarium reads as a detached pavilion and balconet/rafter tails are barely legible
footprintProblem: none

Critique + regression: Stage-5 fixes present: balconet moved to the southeast bedroom front window, solarium lowered to one story with arched windows, chimney, heavy rafter tails and narrow arched stained-glass windows flanking the entry added. Two-story U-plan adobe mansion, low clay-tile hips, arched entry/French doors and paired casements match the Spanish Colonial Revival description; stucco palette/texture (renderer-ignored) and tile correct. Regression: no floating/bowtie openings, but solarium separation and a notched hip junction keep massing at 3.5; identity cap holds footprint at 3.
