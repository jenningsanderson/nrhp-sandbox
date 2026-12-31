---
nrhp_ref: 08000123
name: Bunch, E.C., House
state: arizona
county: maricopa
city: Glendale
address: 5602 W. Lamar Rd.
gers_id: 4b5cad48-399b-429f-90c9-7b27f568e82c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.18023444
lat: 33.53702695
eave_height_m: 3.2
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000123
sculpt: sculpt.py
anchor:
  lon: -112.18023444
  lat: 33.53702695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000002710d22880b5cc09fad8383bdc4404020cfd325880b5cc06eade584bfc440403df94f92890b5cc033f1587dbfc44040137aa290890b5cc0cea1b19bbec44040d73043e3890b5cc039e2da9abec44040ef7211df890b5cc08ed20039bcc44040f560f7c2890b5cc08ed20039bcc440409641b5c1890b5cc0f327e08dbbc44040aee5df78880b5cc00565bf93bbc440400e05227a880b5cc0dbcb6c46bcc44040c0f4ac5a880b5cc0708b4347bcc44040b4d3c55c880b5cc00aeeac82bdc4404002710d22880b5cc09fad8383bdc44040
  bbox:
  - -112.180291
  - 33.5369737
  - -112.1801839
  - 33.5370947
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

# 08000123 — Bunch, E.C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting independent re-judge.

## Evidence (Section 7 read; photos viewed where digitized)

1898 Folk Victorian one-story wood cottage, hall-and-parlor plan with centered rear bedroom wing, steep gabled asphalt roof, full front veranda with shed roof on wood posts and jigsaw trim, painted wood siding, double-hung wood windows, shed-roofed kitchen (E) and bathroom additions flanking rear wing. Text Section 7 read; Photos PDF not digitized.

## Match decision

Chosen GERS `4b5cad48-399b-429f-90c9-7b27f568e82c` v2, score 29.8, dist 10.2 m,
area 114.3 m², sources OpenStreetMap, Microsoft ML Buildings, margin vs best other candidate 12.5.
nearest candidate score29.8 dist10.2m area114.3m2 bbox9.9x13.4 fits cottage+rear wing; assumptive <=25m, identity_held. Next 241m2 too large.
Anchor = footprint ring vertex-mean (-112.18023444, 33.53702695), never the NRHP point
(-112.18040047499994, 33.53700976400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.
5. Fix round (stage-5, regression-checked vs stage-3): ranges compressed so house + full front veranda fit within the 13.4 m footprint depth (veranda front v=-6.2, rear wing v=6.6); openings remain on wall planes. Assumptive-identity cap unchanged.

Palette wall [0.82, 0.78, 0.68] / roof [0.35, 0.33, 0.32] / dark glass [0.08, 0.11, 0.15],
texture clapboard. Heights eave 3.2 m / total 5.8 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 08000123 Bunch, E.C., House (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read; Photos PDF not digitized, text-only judgement. Identity held: assumptive nearest.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Assumptive nearest-footprint identity (score 29.8, 10.2 m) caps the verdict, and the full front veranda extends beyond the footprint depth
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

Steep gabled Folk Victorian cottage, centered rear wing with cross-gable, flanking shed additions, shed-roof veranda on posts with trim band, and regular double-hung openings match Section 7 well. Painted-wood palette with clapboard TEXTURE (renderer-ignored) and dark asphalt roof is correct; accent is dark glass only. Jigsaw trim is reduced to a plain band and no chimney is modelled.

## Regression + detail check

Regression/detail: veranda is attached and roofed, cross-gable is present, openings are regular and on wall planes, no bowtie/floating openings or unevidenced features. The model is good; the hold is identity, not geometry. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.

## Re-judge (stage-5, separate agent, tranche az8-1)

Independent re-judge, separate from sculptor/judge/fixer. Candidate = stage-5 front + opposite renders (candidate.gltf hash equals rounds/stage-5.gltf) compared against Section 7/photos, README palette, and stage-3 front render for regression. Renderer ignores wall texture; painter shards on segmented caps/hips are renderer artifacts, not geometry.

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Assumptive nearest-footprint identity (score 29.8, 10.2 m) caps the verdict; jigsaw veranda trim reduced to a plain band and no chimney
footprintProblem: none

Critique + regression: Stage-5 compression verified: house plus full front shed-roof veranda on posts now fits within the 13.4 m footprint depth (bbox depth 15.5 to 13.7 m vs stage 3), openings on wall planes, steep gabled Folk Victorian cottage with centered rear cross-gable wing and flanking shed additions legible front and opposite. Painted-wood palette/clapboard texture (renderer-ignored) and dark asphalt roof correct. Regression: none; openings regular, no floating/bowtie geometry. Hold is identity, not geometry.
