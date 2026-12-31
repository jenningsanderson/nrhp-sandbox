---
nrhp_ref: 09000953
name: Hubbard, L. Ron, House
state: arizona
county: maricopa
city: Phoenix
address: 5501 N. 44th St.
gers_id: 9cbfbc37-0109-4c8e-b940-a76876fcb616
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.98603183
lat: 33.51694759
eave_height_m: 2.9
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000953.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000953.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000953
sculpt: sculpt.py
anchor:
  lon: -111.98603183
  lat: 33.51694759
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004508347d1bff5bc0556af6402bc24040574513831bff5bc00801f9122ac24040c94b48b519ff5bc02c4da5fa29c240407c52dca719ff5bc0ba71e6b22cc24040631e43111cff5bc0d1e1c6d22cc240409edacf181cff5bc025e659492bc240404508347d1bff5bc0556af6402bc24040
  bbox:
  - -111.9860899
  - 33.5169061
  - -111.9859409
  - 33.5169929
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

# 09000953 — Hubbard, L. Ron, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting independent re-judge.

## Evidence (Section 7 read; photos viewed where digitized)

1950 Transitional Ranch one-story L-plan, painted concrete-brick walls, low-pitched side-gable asphalt shingle roof with wide overhangs/exposed rafters, west-facing front porch as roof extension on wood columns, picture window to street, steel casements, off-centre wood front door, secondary south-wing door, utility ell NE extended 1969. Photos in text viewed (low ranch, chimney, picture window, carport).

## Match decision

Chosen GERS `9cbfbc37-0109-4c8e-b940-a76876fcb616` v2, score 29.0, dist 11.0 m,
area 111.7 m², sources OpenStreetMap, Microsoft ML Buildings, margin vs best other candidate 10.3.
nearest score29.0 dist11.0m area111.7m2 L footprint; assumptive <=25m identity_held. Larger 263m2 north candidate rejected as merged guest/pool-side mass.
Anchor = footprint ring vertex-mean (-111.98603183, 33.51694759), never the NRHP point
(-111.98619561199996, 33.516900587000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.
5. Fix round (stage-5, regression-checked vs stage-3): documented open carport added as freestanding post-and-shed-roof structure off the southeast side; wide eave overhangs (0.7 m) with exposed rafter tails. Assumptive-identity cap unchanged.

Palette wall [0.8, 0.74, 0.66] / roof [0.4, 0.36, 0.32] / dark glass [0.08, 0.11, 0.15],
texture brick. Heights eave 2.9 m / total 5.2 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 09000953 Hubbard, L. Ron, House (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read; Photos PDF placeholder, photos in text viewed. Identity held: assumptive nearest.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 3.5/3.5/3.0/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: Assumptive nearest-footprint identity (score 29.0, 11.0 m) caps the verdict; the documented carport and wide overhangs/exposed rafters are absent
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

One-story L-plan Transitional Ranch, low-pitched side gables, west front porch as roof extension on columns, picture window, off-centre door, secondary south door and modelled area matching the footprint all fit Section 7. Painted concrete-brick palette with brick TEXTURE (renderer-ignored) and asphalt roof is correct. Chimney is photo-evidenced in the text figures, not in Section 7 text.

## Regression + detail check

Regression/detail: porch attached and roofed, openings regular/on-plane, no bowtie/floating openings. Parallel gable ridges over the L ranges are a simplification of the side-gable roof. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.

## Re-judge (stage-5, separate agent, tranche az8-1)

Independent re-judge, separate from sculptor/judge/fixer. Candidate = stage-5 front + opposite renders (candidate.gltf hash equals rounds/stage-5.gltf) compared against Section 7/photos, README palette, and stage-3 front render for regression. Renderer ignores wall texture; painter shards on segmented caps/hips are renderer artifacts, not geometry.

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Assumptive nearest-footprint identity (score 29.0, 11.0 m) caps the verdict; added carport extends the model bbox well beyond the matched footprint
footprintProblem: none

Critique + regression: Stage-5 fix verified: documented open carport added as post-and-shed-roof structure and wide 0.7 m eave overhangs with exposed rafter tails are legible front/opposite. One-story L-plan Transitional Ranch, low side gables, west porch roof extension, picture window and off-centre door fit Section 7/photos; painted concrete-brick palette/brick texture (renderer-ignored) and asphalt roof correct. Regression: carport roof intersects the house gable and bbox width grew 15.5 to 21.0 m beyond the footprint, so footprint stays capped at 3 with the assumptive identity.
