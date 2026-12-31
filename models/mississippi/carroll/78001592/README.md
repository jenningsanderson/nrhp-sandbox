---
nrhp_ref: '78001592'
name: Cotesworth
state: mississippi
county: carroll
city: North Carrollton
address: N of North Carrollton on Old Grenada Rd.
gers_id: 984f6b78-ce54-40cf-b080-baaefb102aa2
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.908996
lat: 33.5370327
eave_height_m: 7.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001592.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001592.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001592
sculpt: sculpt.py
anchor:
  lon: -89.908996
  lat: 33.5370327
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ac167daa2f7a56c0e068c70dbfc44040d6f4ea2d2f7a56c03018b72cbac440404375ceaa2a7a56c0b238526cbbc44040c04efbf72a7a56c051f69672bec44040ae39f6a22c7a56c0ec3026fdbdc440403c22f0d12c7a56c068041bd7bfc44040ac167daa2f7a56c0e068c70dbfc44040
  bbox:
  - -89.9091593
  - 33.5369316
  - -89.9088542
  - 33.5371045
publishable: false
footprint_problem: none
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
  sculptor_agent: 60ea0aee-f6e9-49e4-a44f-a7582ef0252f
  judge_agent: 971fcd15-1400-4d33-8ab3-f410b13b5b2a
  fix_agent: 1a78643c-29fe-4844-896e-a7d66cc4d6eb
  rejudge_agent: 31b52b17-f9a3-48c0-95a6-f7add1207046
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001592 — Cotesworth

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; NRHP point wrong, rematched at corrected coordinates, complex wings simplified. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

1840s/1861 Greek Revival 2-story frame house, gable roof, 5-bay south principal elevation rusticated siding, flat-roofed portico with giant-order square columns + simple entablature across facade, central double-leaf doors with sidelights and pedimented cornice, cantilevered balcony with iron balustrade above, paired full-length 6/6 windows flanking, large fixed louvered panels at portico ends upper story; clapboard secondary elevations; stuccoed end chimneys E/W; inset rear gallery with giant square columns connecting to 2-story kitchen quarters NW; 1-story 2-bay library wing east via breezeway; detached hexagonal library SE not modeled. Text+Photos PDF read/viewed.

## Match decision

NRHP longitude -89.290 is ~57 km wrong; corrected point 33.537028,-89.909028 (Wikipedia/Wikidata) gives 984f6b78 (372 m2) 2 m away in latest Overture; nearby 162 m2 footprint may be library/kitchen, main house modeled, anchor unverified. Chosen GERS `984f6b78-ce54-40cf-b080-baaefb102aa2` v4 (Overture 2026-12-16.0,
sources ['Microsoft ML Buildings'], footprint area 372 m2). Anchor is the
footprint ring vertex-mean (-89.908996, 33.5370327),
verified: false.

## Model

Frame u 17 m at 189 deg, v depth 12 m, principal facade
at +v. Eave 7.8 m, total 10.2 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.95, 0.94, 0.9, 1],
roof [0.48, 0.48, 0.5, 1], accent [0.25, 0.3, 0.26, 1], texture weatherboard.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: six giant-order square columns across 5-bay facade, flat portico roof/entablature, cantilevered balcony with iron balustrade on brackets, louvered end panels retained; library wing connected via breezeway; inset rear gallery with columns to kitchen quarters; stuccoed end chimneys; detached hexagonal library excluded. Reassigned footprint/anchor unverified. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 78001592 Cotesworth (Carroll County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Portico has 4 giant columns reading vs 6 in photo across 5-bay facade; east library wing is a plain detached-looking box and rear gallery roof a tan slab. Reassigned footprint at corrected coordinates, anchor unverified.
footprintProblem: reassigned

## Fixes required
1. Six giant-order square columns, flat portico roof/entablature, cantilevered balcony with iron balustrade, louvered end panels.
2. Connect 1-story library wing via breezeway; inset rear gallery with columns to kitchen quarters; stuccoed end chimneys. Detached hexagonal library correctly excluded.

## Regression / detail pass
Paired full-length windows/shutters regular. Stage tris 42/458/730, candidate=stage-3.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Reassigned footprint/anchor unverified caps fit; six giant-order columns, flat portico entablature, cantilevered balcony and breezeway-connected library wing now read, but portico roof is a plain slab and library wing plain.
footprintProblem: reassigned

Regression / detail pass: No regression: paired full-length windows/shutters regular, louvered end panels and stuccoed chimneys present, hexagonal library correctly excluded.
