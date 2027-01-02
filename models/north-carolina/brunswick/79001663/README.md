---
nrhp_ref: '79001663'
name: Brunswick County Courthouse
state: north-carolina
county: brunswick
city: Southport
address: Davis and Moore Sts.
gers_id: 1a79e16f-68a5-4fc1-9d3e-e812118491e9
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: top-3 candidates within 0.5 score; chosen by
  3x7-bay size/orientation'
lon: -78.017703375
lat: 33.918831375
eave_height_m: 7.4
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001663.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001663.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001663
  substitute_source: https://catalog.archives.gov/medialz/electronic-records/rg-079/NPS_NC/79001663.pdf
sculpt: sculpt.py
anchor:
  lon: -78.017703375
  lat: 33.918831375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f47d82d5228153c02bb121eea0f54040059e2056248153c0268458479ff54040a2855f45218153c0f418e59997f54040c60556c41f8153c08e05854199f54040f47d82d5228153c02bb121eea0f54040
  bbox:
  - -78.0178428
  - 33.918689
  - -78.0175639
  - 33.9189737
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: top-3 candidates within 0.5 score;
    chosen by 3x7-bay size/orientation'
  sculptor_agent: 8c962bbc-4428-466e-94c7-b24c8625f7f5 S5
  judge_agent: 8852b1a1-a136-4222-8e6b-2f0130fe5da2 J5 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001663 — Brunswick County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS PDFs not-digitized placeholders. NARA nomination extract: c.1844 plain two-story stuccoed-brick courthouse, three bays wide by seven bays long, gable-roof rectangle with slightly parapetted front gable, one-story flat-roof porch over main entrance, double doors below fanlight, mousetooth cornice, 8/8 sash with stone sills, simple board belfry on ridge behind front parapet with flat roof, hemispherical dome and metal finial; 1960s wings flank rear half (outside chosen footprint, not modelled). Front faces SE to Moore St/water (+v in frame).

NPS Text and Photos PDFs were fetched cache-first and are not-digitized
placeholders for this record; no NPS photos were viewed and none are claimed.
Mapillary was not used.

## Match decision

Chosen candidate 0: score 30.8, dist 9.2 m, area 317.6 m2, 10.2x31.2 m rectangle matching 3x7-bay main block and NW-SE street grid. Candidate 1 (480 m2, west) read as wings/adjacent mass and candidate 2 (878 m2 merged, east) rejected; scores of top three are within 0.5, hence identity held.
Anchor = footprint ring vertex-mean (-78.017703375, 33.918831375), never the NRHP point
(-78.01776870699996, 33.91905511700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.2x31.2 m form on footprint axes
   (u at -146.3 degrees), roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: cornice/bands, porch/portico/belfry/steps and other documented
   features as specified in `sculpt.py`; lettering/signage not modelled.

Heights eave 7.4 m / total 12.8 m. Palette wall [0.86, 0.82, 0.74, 1],
roof [0.38, 0.37, 0.36, 1], accent [0.3, 0.32, 0.34, 1], texture stucco.
Gaps/inference are flagged in the evidence and match sections; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — 79001663 (NC tranche-3, independent judge J5)

Scores: 3.5/4.0/3.0/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Identity/footprint is unresolved: chosen 317.6 m2 block scored 30.8 with the next candidates within 0.5, and the 1960s rear wings are omitted
footprintProblem: unsure-match

Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Evidence: NPS Text/Photos PDFs in sculptor cache-t3-s5 are 22,151-byte
not-digitized placeholders for this record; judged against the substitute
extract and match evidence in README.md plus inspection of sculpt.py /
candidate.gltf dimensions. No NPS photos were viewed.

## Critique

3-bay front x 7-bay sides, two storeys, gable roof, flat porch, fanlight, cornice band and ridge belfry with dome/finial all follow the extract, and openings are regular 8/8-type sash. Critically, the parapetted front gable is a solid slab masking the gable, the belfry dome is a flat-topped cylinder not hemispherical, porch has only two columns and no side returns, and the fanlight sits above the porch roof rather than reading with the double doors. Cream stucco/grey roof are plausible but unverified by photo. The rectangle fits the chosen footprint exactly, but that footprint's identity is not established against the near-tied candidates.

## Regression / detail check

Windows regular on all elevations; no irregular overlap. Silhouette: belfry/dome/finial present but dome form wrong; parapet slab overcomplicates the front gable. Complexity is evidence-led except the slab.
