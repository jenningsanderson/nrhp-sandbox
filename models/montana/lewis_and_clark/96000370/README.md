---
nrhp_ref: '96000370'
name: Stedman Foundry and Machine Company
state: montana
county: Lewis and Clark
city: Helena
address: 2650 Euclid Ave.
gers_id: d0c074b4-41f7-437e-a5ed-36a3afe3ef90
status: finished
publishable: true
held_reason: null
lon: -112.0761182142857
lat: 46.60879714285714
eave_height_m: 6.18
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000370
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.0761182142857
  lat: 46.60879714285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000007000000e37ed12fdb045cc05bd82ec8f14d47408c4b55dae2045cc0ec2ef598ed4d4740bce9961de2045cc09af4520ceb4d474074f27dcce2045cc0e76388adea4d474009b5f006e2045cc07db90501e84d4740a8df85add9045cc034b3e08fec4d4740e37ed12fdb045cc05bd82ec8f14d4740
  bbox:
  - -112.076346
  - 46.6086427
  - -112.075786
  - 46.6089411
  index_anchor_offset_m: 3.99
---

# Stedman Foundry and Machine Company — NRHP 96000370 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `d0c074b4-41f7-437e-a5ed-36a3afe3ef90`
- Anchor (sculpt origin): lon -112.0761182142857, lat 46.60879714285714 — verified
  footprint-ring vertex mean from `county index.yaml anchor`
  (footprint source: cache:overture-montana.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 5.2 m, total 7.0 m. Central eave 5.2m/ridge 7.0m, shed eave 3.4m by photo proportion; Overture ML 6.18m is not a ridge measurement.
- Materials: Rough limestone walls (stone texture), corrugated steel roofs, dark divided-light openings, pale cornice trim.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000370.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000370.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000370

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "three large stone buildings"
> "thick random pattern, rough quarried limestone bearing walls"
> "Tall story center gable masses with full-length, lower shed appendages"
> "series of 11 large openings alternating with stone piers"
> "primary entrance covered by a projecting gable, supported on knee braces"
> "clerestory above the shed roof is boarded over"
> "anchored with decorative, starshaped fittings"
> "pattern house is three stories high"

## Improvements by stage

Stage 1 two gabled mill masses + shed appendages + link. Stage 2 11 south openings, clerestories, loading doors, entrance gable/knee braces, chimney remnant. Stage 3 star tie-rod discs, cornice bands.

## Gaps / labelled inference

- FOOTPRINT MISMATCH: 3-story pattern house outside 42x19m polygon, not modeled; which two buildings the polygon covers is inference.
- Heights by photo proportion; entrance gable depth approximate.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Primary elevation restored: 11 large openings with alternating stone piers and star tie-rod anchors on the machine-shop south face, boarded clerestory band with mullions above the shed roof, enlarged knee-braced projecting gable entrance with double doors and posts, shed eave course and recessed concrete link for three-building separation (pattern house still outside footprint, flagged). Wall baseColorFactor added. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.

## Round 6 improvement (sculptor, not judge — 2026-12-29)

Held fix (re-judge: limestone flat, complex separation weak, pattern house outside footprint): all large planes panelized (<=2.4 m), limestone coursing on shed walls and tall central bays of both mills, 11 primary openings enlarged with wider stone piers and larger star tie-rod anchors (two rows), boarded clerestories + shed-opening rhythms on both foundry sides, end-gable loading doors/windows/star anchors at both ends, dark separation slots + link coping + shed eave courses for three-building separation, corrugated roof ribs, ridge caps, bolder knee-braced entrance with bargeboards/steps, chimney brick courses. Pattern house remains outside the matched footprint polygon (flagged in Gaps; not modelled rather than inventing a footprint). `candidate.gltf` is now stage 6 (8,578 tris; bounds x -18.9..28.1, h -0.0..8.0, z -14.7..19.3); `iteration-6.png` rendered.

## Judge reviews

# 96000370 Stedman Foundry and Machine Company — independent blind critical judge (stage 4)

- Sculptor: d17596af-251b-4edc-a79d-4338d74b9f23
- Judge: 188c6d7c-979f-44d1-ae55-f89a9674aee7 (different agent; blind — sculptor README/self-assessment not read)
- Evidence: nomination text/photo where digitized (labelled text-only/not-digitized where not), county index evidence, candidate.gltf bounds (46.7x33.7m rotated bbox, h8.0m; 700 tris), sculptor iteration-3.png, judge-rendered iteration-4-judge.png (4 views).
- Rubric (each /5): Footprint fit, Massing/form, Roof, Facade/openings, Identity/materials/detail.
- Pass bar: footprint >= 3, no category < 3, mean >= 3.5.

| Footprint | Massing | Roof | Facade | Identity | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.0 | 3.0 | 3.0 | 2.5 | 2.5 | 2.80 | **FAIL** |

Long parallel stone industrial masses with centre-gable/shed-appendage section read in plan. The documented primary elevation rhythm is absent: far fewer than the series of 11 large openings alternating with stone piers, no legible clerestory, projecting gabled entrance on knee braces is token, and rough limestone/star-anchor identity is flat tan. Three-building complex is merged without clear separation.

**Largest fix:** Restore the 11-opening stone-pier rhythm on the primary elevation with clerestory above the shed roof and the knee-braced projecting gable entrance.

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.5 / 3.5 / 3.0 / 3.0 (mean 3.30)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: 11-opening pier rhythm/clerestory/gable entrance now legible; limestone identity flat, pattern house outside footprint, complex separation weak.
- Verdict: **HELD**

## REJUDGE — round 6 (independent judge round6, 2026-12-29)

- Re-judge agent: independent judge round6 (session unknown; did not sculpt this building)
- Viewed: `iteration-6.png` + README evidence/round-6 fix + prior JUDGE verdicts + candidate.gltf bounds/materials. No sculpt/index edits.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 4.0 / 3.5 / 3.5 / 3.0 (mean 3.50)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Largest discrepancy: Three-building separation remains weak and the three-story pattern house is absent (outside matched footprint, flagged in README, so footprintFit capped at 3.0); complex reads as one long shed-roofed range and tall centre-gable masses are not distinct. The 11-opening stone-pier rhythm, star anchors, clerestory/shed section and knee-braced gable entrance are now legible.
- Verdict: **PASS**
