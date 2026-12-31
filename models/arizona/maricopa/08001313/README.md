---
nrhp_ref: 08001313
name: Bragg's Pies Building
state: arizona
county: maricopa
city: Phoenix
address: 1301 Grand Ave.
gers_id: f68edab1-74aa-4816-b0ac-a6374486ac4e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.09103162
lat: 33.45897399
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001313.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001313.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001313
sculpt: sculpt.py
anchor:
  lon: -112.09103162
  lat: 33.45897399
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000ed5cbd2fd3055cc08f577b33c5ba4040c8354fbfd5055cc0fa97a432c5ba404051d43ec2d5055cc0190a33c8b8ba4040ce0c2c91d5055cc0241411b4b8ba404000304388d0055cc0241411b4b8ba404000304388d0055cc032d17bbec1ba4040ed5cbd2fd3055cc032d17bbec1ba4040ed5cbd2fd3055cc08f577b33c5ba4040
  bbox:
  - -112.0911718
  - 33.4587617
  - -112.0908528
  - 33.4591431
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08001313 — Bragg's Pies Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting independent re-judge.

## Evidence (Section 7 read; photos viewed where digitized)

1946 International/Streamline Moderne concrete bakery on triangular flat-iron lot at Grand/McKinley (45deg), 15ft Grand facade in six bays with 16ft pilasters and 11x5ft glass-block clerestories, curved corner display retail with floor-to-ceiling glass under cast-concrete eyebrow wrapping 30ft each facade, chamfered entry, McKinley office/loading facade stepping 15 to 12ft with 20ft loading door, 1952 30x140ft masonry addition NW lengthening facades, freestanding sign letters originally on eyebrow (blank band modelled, no lettering). Text read; Photos PDF not digitized.

## Match decision

Chosen GERS `f68edab1-74aa-4816-b0ac-a6374486ac4e` v1, score 12.6, dist 27.4 m,
area 1072.0 m², sources OpenStreetMap, USGS Lidar, margin vs best other candidate -21.9.
REJECT nearest 117.4m2 fragment across Grand; chosen candidate4 area1072m2 dist27.4m L-shaped wedge+addition fits documented original+1952 addition, apex toward NRHP point at Grand/McKinley corner. identity_held reassignment/merged.
Anchor = footprint ring vertex-mean (-112.09103162, 33.45897399), never the NRHP point
(-112.09055782899998, 33.45885351900006).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.
5. Fix round (stage-5, regression-checked vs stage-3): rectangular L replaced by triangular flat-iron wedge with 45-degree Grand Ave diagonal facade and chamfered apex; accent-black cylinder replaced by curved dark-glass corner panels with trim mullions and low wall; eyebrow wraps both facades (~30 ft each) under blank pale sign panels; pale flat roof cap with exterior parapet. Merged/reassigned identity cap unchanged.

Palette wall [0.8, 0.78, 0.72] / roof [0.72, 0.7, 0.66] / dark glass [0.08, 0.11, 0.15],
texture stucco. Heights eave 4.6 m / total 5.4 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 08001313 Bragg's Pies Building (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read; Photos PDF not digitized, text-only judgement. Identity held: reassigned to merged wedge+addition.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 2.5/3.0/2.5/3.0/2.5 = 2.70
Verdict: HELD
Largest discrepancy: The triangular flat-iron wedge plan is modelled as a rectangular L, losing the 45-degree Grand/McKinley apex; the curved corner is an accent-black cylinder rather than curved display glass under a wrapping eyebrow
footprintProblem: merged

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

Pilaster bays, glass-block clerestory band over lower glazing, loading door and pale flat roof cap are present, and modelled area matches the merged wedge-plus-1952-addition footprint. But the eyebrow/sign band runs on only one facade segment, the chamfered entry is absent, and the black corner cylinder reads as an accent-black mass in render. Stucco TEXTURE is renderer-ignored; concrete palette is plausible.

## Regression + detail check

Regression/detail: openings are regular and on wall planes, but the defining curved corner/eyebrow wrap and wedge silhouette are not achieved; pale flat-roof cap shows painter fan shards in render, which is a renderer artifact over segmented cap boxes, not extra geometry. Reassignment to the merged footprint caps footprint fit. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.

## Re-judge (stage-5, separate agent, tranche az8-1)

Independent re-judge, separate from sculptor/judge/fixer. Candidate = stage-5 front + opposite renders (candidate.gltf hash equals rounds/stage-5.gltf) compared against Section 7/photos, README palette, and stage-3 front render for regression. Renderer ignores wall texture; painter shards on segmented caps/hips are renderer artifacts, not geometry.

Final scores: 3.5/3.0/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Merged wedge+1952-addition reassigned footprint caps footprint fit; pilaster/clerestory bay rhythm on the diagonal Grand facade is sparse and model bbox exceeds the footprint bbox
footprintProblem: merged

Critique + regression: Stage-5 fix is real: rectangular L replaced by triangular flat-iron wedge with 45-degree diagonal facade and chamfered apex, accent-black cylinder replaced by curved dark-glass corner panels with mullions/low wall, eyebrow/sign band wraps both facades. Pale flat roof cap fan shards are renderer artifacts over segmented caps, not geometry; stucco texture renderer-ignored, concrete palette plausible. Regression: wedge silhouette is a clear improvement over stage 3, but bbox grew to 40.0x49.6 m and glass-block clerestory/pilaster rhythm reads weakly, so openings stay 3.0 and merged identity caps footprint at 2.5.
