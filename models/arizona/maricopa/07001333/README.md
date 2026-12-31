---
nrhp_ref: '07001333'
name: Frankenberg House
state: arizona
county: maricopa
city: Tempe
address: 2222 S Price Rd.
gers_id: e49dd04f-9d60-4ec4-9118-365cc24fc0b1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.89273894
lat: 33.40366371
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001333
sculpt: sculpt.py
anchor:
  lon: -111.89273894
  lat: 33.40366371
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003026a20422f95bc056fd005aa9b34040c5ff1d5121f95bc05c02f04fa9b3404007aa903c21f95bc06670ef75adb34040e1f2b3ec24f95bc0485744a8adb34040b26e17f524f95bc01378cce5abb340400cace3f821f95bc096ccb1bcabb340403026a20422f95bc056fd005aa9b34040
  bbox:
  - -111.8928807
  - 33.4036045
  - -111.8926536
  - 33.4037371
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001333 — Frankenberg House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting independent re-judge.

## Evidence (Section 7 read; photos viewed where digitized)

1915 one-story buff-brick bungalow, T-shaped plan, cross-hipped red clay tile roof, three hipped dormers (facade + side wings) with lapped siding/latticed vents, full-length enclosed front porch with brick pillars, double-hung wood windows, stepped-shoulder chimney on north elevation, concrete foundation. Photos PDF viewed (enclosed porch, tile hip, central dormer).

## Match decision

Chosen GERS `e49dd04f-9d60-4ec4-9118-365cc24fc0b1` v4, score 35.4, dist 4.6 m,
area 156.4 m², sources Microsoft ML Buildings, margin vs best other candidate -54.6.
REJECT point-in candidate 541.9m2 church complex west/rear; chosen candidate1 score35.4 dist4.6m area156.4m2 east toward Price Rd fits bungalow size/frontage. identity_held reassignment; footprint L (south rear wing merged/absent) vs documented T.
Anchor = footprint ring vertex-mean (-111.89273894, 33.40366371), never the NRHP point
(-111.89281999999997, 33.40363999900006).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.
5. Fix round (stage-5, regression-checked vs stage-3): enclosed porch range roofed with tile shed roof; facade dormer seated into main hip/porch roof; documented T plan expressed with wider south sleeping-porch wing, central rear stem, side dormers over each wing, second rear chimney. Reassigned-identity cap unchanged.

Palette wall [0.76, 0.62, 0.45] / roof [0.55, 0.28, 0.2] / dark glass [0.08, 0.11, 0.15],
texture brick. Heights eave 3.4 m / total 5.8 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 07001333 Frankenberg House (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read; Photos PDF digitized and viewed (enclosed porch, tile hip, central dormer). Identity held: reassigned.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 3.0/3.5/3.0/4.0/3.0 = 3.30
Verdict: HELD
Largest discrepancy: The full-length enclosed front porch range (u 6 to 8.6) has walls and brick pillars but no roof, leaving the defining porch roofless and the facade dormer floating over it
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

Cross-hipped red clay-tile massing, three hipped dormers, stepped chimney and regular double-hung rhythm match the buff-brick bungalow; brick TEXTURE (ignored by renderer) with buff palette and tile roof is right. But the documented T plan is modelled on an L footprint, and the porch roof omission is a first-order massing/feature defect. Openings otherwise sit on wall planes; no bowtie or accent-black geometry.

## Regression + detail check

Regression/detail: dormers/chimney/pillars are evidenced; porch is attached but unroofed, which also breaks the dormer-to-roof relationship. Reassignment from the point-in church complex to the east bungalow is defensible by size/frontage but caps footprint fit at 3. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.

## Re-judge (stage-5, separate agent, tranche az8-1)

Independent re-judge, separate from sculptor/judge/fixer. Candidate = stage-5 front + opposite renders (candidate.gltf hash equals rounds/stage-5.gltf) compared against Section 7/photos, README palette, and stage-3 front render for regression. Renderer ignores wall texture; painter shards on segmented caps/hips are renderer artifacts, not geometry.

Final scores: 2.5/3.0/3.0/3.5/3.0 = 3.00
Verdict: HELD
Largest discrepancy: T-plan fix reads as a large courtyard/U mass with overlapping hips; enclosed-porch front and facade dormer relationship from the photo are not legible and facade openings are sparse
footprintProblem: none

Critique + regression: Porch range is now roofed and dormers/chimneys are present, but front/opposite renders show the wider south wing plus rear stem creating an institutional courtyard mass far larger in feel than the one-story buff-brick bungalow in the digitized photo (enclosed porch, brick pillars, central hipped dormer under cross-hipped tile roof). Openings are sparse on the visible elevations and the facade dormer reads as a tower-like block. Buff-brick/tile palette correct, brick texture renderer-ignored. Regression vs stage 3: massing complexity added without legible evidence gain -- the L at stage 3 was closer in scale; reassigned identity (church complex rejected for east bungalow) caps footprint at 3.
