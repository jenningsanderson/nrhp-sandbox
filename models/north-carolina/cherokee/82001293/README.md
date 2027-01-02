---
nrhp_ref: '82001293'
name: Cover, Franklin Pierce, House
state: north-carolina
county: cherokee
city: Andrews
address: SR 1388
gers_id: a4f91682-24f9-44e4-9e69-21286682252e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -83.826976225
lat: 35.20193295
eave_height_m: 7.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001293
sculpt: sculpt.py
anchor:
  lon: -83.826976225
  lat: 35.20193295
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000934b885eebf454c0e6a7829bd69941405156c2c9ecf454c00ce13dacdc994140fdc45cadeef454c00139bc7bdb994140ec8a19e1edf454c046b6f3fdd4994140934b885eebf454c0e6a7829bd6994140
  bbox:
  - -83.8270677
  - 35.2018125
  - -83.8268658
  - 35.2020469
publishable: false
footprint_problem: one-of-several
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
  sculptor_agent: 133097a7-0288-4fa5-a26a-ad4dbf7b8fd7 ncF
  judge_agent: b574e50a-6aa2-4739-944a-6d04b67ccd6c J4 independent (did not sculpt)
  fix_agent: 74979849-9390-4a43-953b-70648e84b267 F1
  rejudge_agent: 37b9b51a-47dd-486c-a4d7-53647e27f81f RJ independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001293 — Cover, Franklin Pierce, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round awaiting re-judge).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1900 Franklin Pierce Cover House: 2.5-story brick Queen Anne, complex massing, multiple gables/projections, massive three-story octagonal tower on southwest corner, main block five bays wide two deep without tower, interior chimney corbeled stack west gable, later Colonial Revival porch with heavy Tuscan columns, faces south. NPS PDFs placeholders; NC HPO/NARA nomination extract read, no photos viewed.

## Match decision

Chosen GERS `a4f91682-24f9-44e4-9e69-21286682252e` v2. score 38.0, dist 2.0m, area 289.4m2, margin 13.8; NumCBldg 5 - main house only, outbuildings not modelled, one-of-several context.
Anchor = footprint ring vertex-mean (-83.826976225, 35.20193295), never the NRHP point [-83.82706824899998, 35.201919479000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.0x15.0 m frame (u at -68.9 deg), roof/massing per evidence.
2. Openings/features: bay rhythm, doors/windows per evidence; unseen elevations follow documented rhythm.
3. Refinement: porch/tower/cupola/chimneys/cornice as documented; ornament simplified.
5. Fix round (stage-5, judge largest discrepancy): complex Queen Anne massing — south-east projecting bay with cross gable plus north cross gable added to main gable (documented multiple gables/projections; positions inferred), five-bay south rhythm laid out east of the tower with centre-bay door under porch, two-deep side bays on actual wall planes, unverified dormer removed, porch shortened to end at projection. Tower/porch columns/chimney/band/steps retained from stage-3.

Eave 7.4m, ridge 11.2m, tower cap ~12.4m inferred 2.5 stories + 3-story tower; Overture height 3.59m rejected. Gaps/inference flagged above. Mapillary not used.

## Judge reviews

# Independent judge review — cherokee/82001293

Judge: NC independent judge J4 (did not sculpt this model). Local only; no GitHub.
Method: read SKILL.md judge loop and NC BRIEF judge section, README.md and sculpt.py, rendered candidate.gltf and rounds/stage-1.gltf with pipeline/render_gltf_png.py, and compared against the evidence stated in the README (real NPS text+photos only for hyde/77000110, viewed in cache-ncF; others text-only/substitute extracts, no nomination photos). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Complex Queen Anne massing is flattened to one rectangular gabled block plus tower: multiple gables/projections and the five-bay/two-deep main block are not modeled, despite the strong octagonal SW tower.
footprintProblem: one-of-several

## Critique

Evidence: NPS PDFs placeholders; NC HPO/NARA nomination extract only, no photos. Brick palette, 2.5-story height, three-story octagonal tower with conical cap, Colonial Revival porch with heavy columns, corbeled-stack chimney indication and regular sash windows are credible. Front has four windows plus offset door rather than a clear five-bay rhythm; side elevations are generic pairs; added dormer is not in cited evidence. Footprint score 38.0 at 2.0 m and plan roughly fills 289.4 m2, but it is one of several buildings on the property and outbuildings are omitted.

## Regression and detail check

Regression/detail: stage-1 block+tower retained; porch, chimney and windows add identity without irregular window regression. Silhouette tower cap is correct in kind; dormer is unverified detail and Queen Anne gable/projection silhouette remains missing.

Independence: J4 did not sculpt this building and made no sculpt.py edits; this JUDGE.md is the only file written for this ref.

## Independent re-judge (RJ, stage-5 fix round)

Judge: NC independent re-judge RJ (did not sculpt/fix this model; no sculpt.py edits). Local only, no GitHub. Method: read README.md, JUDGE.md and sculpt.py; rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf with pipeline/render_gltf_png.py; regression-checked stage-5 against stage-3. Evidence text-only (NC HPO/NARA extract; NPS PDFs placeholders, no photos). Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Fix works in kind (SE projecting bay with cross gable, north cross gable, five-bay south rhythm east of tower with centre door, dormer removed), but projection/gable positions are inferred, roof intersections read crude in render, the massive octagonal tower is windowless, and the porch is only three columns with no deck/railing.
footprintProblem: one-of-several

Critique: Massing improved from single gabled block to a genuinely multi-gable Queen Anne composition retaining the strong SW octagonal tower and conical cap; north cross gable is roof-only over the main block. Openings now clear five-bay/two-deep with regular sash and no irregular overlap. Brick palette, corbeled west chimney, band and steps credible. Footprint unchanged: score 38.0 at 2.0 m, main house only of several buildings, outbuildings omitted, so footprint fit stays 3 and the mean falls short.
Regression vs stage-3: no regression — tower/porch columns/chimney/band/steps retained, unverified dormer removed, porch shortened to the projection; silhouette detail (tower cap, not spire/statue) correct.
