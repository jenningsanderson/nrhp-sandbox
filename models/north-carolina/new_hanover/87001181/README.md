---
nrhp_ref: '87001181'
name: Bradley--Latimer Summer House
state: north-carolina
county: new_hanover
city: Wrightsville Beach
address: S side SR 1411 E of jct. with US 76
gers_id: 0571f2db-1af0-48f1-9c33-dc73a0a4bda9
overture_version: 4
status: finished
held_reason: null
lon: -77.830529075
lat: 34.21543735
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001181.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001181.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001181
  substitute_source: https://files.nc.gov/historic-preservation/nr/NH0581.pdf
sculpt: sculpt.py
anchor:
  lon: -77.830529075
  lat: 34.21543735
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bb7d5699297553c02c3e4f4d931b4140c3a5be87267553c016dade13901b4140a6924b2d257553c01458a599931b414068ca4e3f287553c02abc15d3961b4140bb7d5699297553c02c3e4f4d931b4140
  bbox:
  - -77.830664
  - 34.2153344
  - -77.8303941
  - 34.2155403
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8c962bbc-4428-466e-94c7-b24c8625f7f5 S5
  judge_agent: 8852b1a1-a136-4222-8e6b-2f0130fe5da2 J5 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001181 — Bradley--Latimer Summer House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS PDFs not-digitized placeholders. NC HPO nomination extract (files.nc.gov NH0581): c.1855 two-story hipped-roof dwelling, three bays wide by two bays deep, broad one-story veranda encompassing entire structure, square porch posts and balustrades, plain corner boards, boxed eaves, 6/6 sash with simple surrounds, originally open central breezeway (enclosed c.1860-70 with French doors south, panel door+sidelights north). Colour inferred pale weatherboard; no photo viewed.

NPS Text and Photos PDFs were fetched cache-first and are not-digitized
placeholders for this record; no NPS photos were viewed and none are claimed.
Mapillary was not used.

## Match decision

Chosen candidate 0: score 34.0, dist 6.0 m, area 289.3 m2; next candidate 160 m away score 0. Footprint 20.5x14.1 m read as house+encompassing veranda; main block modelled inset.
Anchor = footprint ring vertex-mean (-77.830529075, 34.21543735), never the NRHP point
(-77.83070046499995, 34.21548537600006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.5x14.1 m form on footprint axes
   (u at 147.8 degrees), roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: cornice/bands, porch/portico/belfry/steps and other documented
   features as specified in `sculpt.py`; lettering/signage not modelled.

Heights eave 6.4 m / total 9.0 m. Palette wall [0.92, 0.9, 0.84, 1],
roof [0.42, 0.4, 0.38, 1], accent [0.3, 0.34, 0.36, 1], texture weatherboard.
Gaps/inference are flagged in the evidence and match sections; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — 87001181 (NC tranche-3, independent judge J5)

Scores: 3.5/4.0/3.0/3.0/4.0 = 3.5
Verdict: PASS
Largest discrepancy: Encompassing veranda is a flat solid roof slab with balustrade rails only front/back, not a sloped veranda roof with rails all round
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Evidence: NPS Text/Photos PDFs in sculptor cache-t3-s5 are 22,151-byte
not-digitized placeholders for this record; judged against the substitute
extract and match evidence in README.md plus inspection of sculpt.py /
candidate.gltf dimensions. No NPS photos were viewed.

## Critique

Two-storey hipped main block inset within the footprint, 3-bay front/back and 2-bay sides, central breezeway doors, boxed eaves and a post-supported veranda on the full 20.5x14.1 m footprint match the extract and the confident match. Veranda roof should slope and rails should continue on the sides; posts read as round columns rather than square posts; French doors/sidelights and corner boards are not differentiated; pale weatherboard colour is inferred with no photo viewed.

## Regression / detail check

Windows regular 6/6-type rhythm on all sides. Silhouette: hip roof and veranda read well; flat veranda slab is the main detail simplification, no unsupported ornament.
