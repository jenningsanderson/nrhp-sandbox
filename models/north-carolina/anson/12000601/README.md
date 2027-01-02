---
nrhp_ref: '12000601'
name: Barrett--Faulkner House
state: north-carolina
county: anson
city: Peachland
address: 2063 Monroe-White Store Rd.
gers_id: 49bdeb43-c882-4afb-ad80-ca94d10e8e64
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held assumptive <=25m score 18.6<34
lon: -80.307059375
lat: 34.905302175
eave_height_m: 3.7
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000601.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000601.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000601
sculpt: sculpt.py
anchor:
  lon: -80.307059375
  lat: 34.905302175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000028716770a51354c05d5727c2e1734140fd2d01f8a71354c01baa189de273414003a61d48a81354c0d5a76620e0734140f948efc0a51354c082959e44df73414028716770a51354c05d5727c2e1734140
  bbox:
  - -80.3071461
  - 34.9052511
  - -80.3069726
  - 34.9053532
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; identity_held assumptive <=25m score 18.6<34
  sculptor_agent: acf7dc7d-ab04-419a-8bf0-6a58a346a142 ncC
  judge_agent: 9a8ff4e0-6d29-4971-95e7-76c0ebfe3479 J2 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000601 — Barrett--Faulkner House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS cache-shared Text/Photos identical 22151-byte placeholders; substitute nomination summary (Mattson/Alexander Apr 2012, AN0090) via web extract, no photos viewed. Early-19th-c. house remodelled 1847 Greek Revival: 1.5-story dogtrot-plan frame dwelling, five bays wide, single-pile main block. Weatherboard colour, porch, chimneys, sash pattern and front orientation are inference flagged in held_reason (typical form, not documented in extract read).

## Match decision

Chosen GERS `49bdeb43-c882-4afb-ad80-ca94d10e8e64` v4, score 18.6, dist 21.4 m,
area 123.8 m², sources Microsoft ML Buildings. score 18.6 (<34) nearest 21.4m <=25m on Monroe-White Store Rd address, margin 18.6 over next at 128.2m, area 123.8m2 fits 14.4x8.6m five-bay single-pile block, Overture height 5.87m fits 1.5-story ridge; identity_held assumptive road match.
Anchor = footprint ring vertex-mean (-80.307059375, 34.905302175), never the NRHP point
(-80.30692204099995, 34.90506648400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.4×8.6 m block on footprint axes (u at -11.6°), roof massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: cornice/bands, chimneys/porch/portico/steps as documented or flagged inference; ornament simplified.

Eave 3.7m ridge 6.3m for 1.5 stories; Overture height 5.87m corroborates ridge approx. Gaps/inference flagged in held_reason and above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review - 12000601 Barrett--Faulkner House

Scores: 3/3/2/2/2 = 2.4
Verdict: HELD
Largest discrepancy: identity is unverified (score 18.6, 21.4m, no name/address in footprint) and porch, twin end chimneys, colour and front orientation are invented, with no dogtrot plan expressed
footprintProblem: unsure-match

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category <3, footprint>=3.

## Critique
Massing: 1.5-storey five-bay single-pile gabled block fits footprint area and Overture height, but a plain rectangular block does not show the documented dogtrot plan. Openings: regular five-bay front with centre door and rear row are plausible but sash pattern/orientation undocumented; gable windows assumed. Features: entry porch on two posts and twin end chimneys are typical-form inference, not evidence - complexity without documentation. Materials: cream weatherboard/clapboard assumed, no colour evidence. Footprint/identity: nearest footprint within 25m on the road with size/height convergence, but score 18.6 is the weakest in this tranche and nothing ties this footprint to the house by name/address/photo; cannot pass identity/footprint on this record.

## Regression / detail check
Stage-3 candidate judged as-is (rounds stage-1/2/3 present; no prior judge round, so no inter-round regression to score). Window/opening regularity checked in sculpt.py and render: bays are evenly spaced with no irregular overlapping shapes except where noted above. Silhouette details checked against text: chimneys, dormers, porch/portico, steeple/spire/cross, signage (none documented/modelled) and ornament as noted above; no statue-vs-spire confusion. Rendered candidate.gltf with pipeline/render_gltf_png.py and viewed it; diagonal wall triangulation/bowtie window shading in that renderer was not counted against the model where sculpt.py shows regular openings.

## Evidence quality
Nomination summary extract only (AN0090); NPS placeholders, no photos, no Section 7 detail - weakest evidence in tranche, text-only judging. NPS nomination PDFs were not-digitized placeholders per README; substitute HPO/summary text in README + sculpt.py docstring was the evidence base. No Mapillary used.

## Independence
Independent judge J2: did not sculpt this building, did not edit sculpt.py or README.md. Local only, no GitHub.
