---
nrhp_ref: '97000256'
name: Joy Lee Apartment Building and Annex
state: north-carolina
county: new_hanover
city: Carolina Beach
address: 317 Carolina Beach Ave., N.
gers_id: cabe2631-5791-4d1b-949c-99ab5412d12c
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held: main+annex pair beyond 25m chosen by size/address'
lon: -77.8909876
lat: 34.0376773
eave_height_m: 6.3
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000256.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000256.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000256
  substitute_source: https://files.nc.gov/historic-preservation/nr/NH0628.pdf
sculpt: sculpt.py
anchor:
  lon: -77.8909876
  lat: 34.0376773
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009d24027a067953c0d470db08d504414032ca332f077953c0712da40dd1044140806db367057953c060dc572fd0044140ecc781b2047953c0c31f8f2ad40441409d24027a067953c0d470db08d5044140
  bbox:
  - -77.8910635
  - 34.0376033
  - -77.8909117
  - 34.0377513
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held: main+annex pair beyond 25m chosen by
    size/address'
  sculptor_agent: 8c962bbc-4428-466e-94c7-b24c8625f7f5 S5
  judge_agent: 8852b1a1-a136-4222-8e6b-2f0130fe5da2 J5 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000256 — Joy Lee Apartment Building and Annex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS PDFs not-digitized placeholders. NC HPO nomination extract (NH0628) + current description: 1945 two-story double-pile stuccoed concrete-block apartment building, east-facing (+v), fanciful concrete balustrades/walls, Art Deco centred portico over front entry added 1957, parapeted roof; 1948 two-story double-pile Modern Movement annex of four apartments with cantilevered roof; today bright yellow with aqua/white accents, seahorse sign (lettering/sign not modelled). Both contributing buildings modelled; annex orientation approximated in main frame.

NPS Text and Photos PDFs were fetched cache-first and are not-digitized
placeholders for this record; no NPS photos were viewed and none are claimed.
Mapillary was not used.

## Match decision

No candidate within 25 m. Chosen pair by address/size convergence: main candidate 1 (score 7.8, dist 32.2 m, 147.1 m2, long facade facing avenue) as primary GERS, annex candidate 2 (score 3.6, dist 36.4 m, 116.5 m2) SE of main; small 52.1 m2 candidate 0 rejected as pool/auxiliary structure. Identity held.
Anchor = footprint ring vertex-mean (-77.8909876, 34.0376773), never the NRHP point
(-77.89125169599998, 34.03738587000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.7x10.0 m form on footprint axes
   (u at -73.5 degrees), roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: cornice/bands, porch/portico/belfry/steps and other documented
   features as specified in `sculpt.py`; lettering/signage not modelled.

Heights eave 6.3 m / total 7.1 m. Palette wall [0.95, 0.78, 0.28, 1],
roof [0.55, 0.72, 0.7, 1], accent [0.96, 0.96, 0.94, 1], texture stucco.
Gaps/inference are flagged in the evidence and match sections; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — 97000256 (NC tranche-3, independent judge J5)

Scores: 3.0/3.0/3.0/3.5/2.5 = 3.0
Verdict: HELD
Largest discrepancy: Two contributing buildings are modelled from one primary footprint with the annex as a rotated prism outside it, and identity is held (no candidate within 25 m)
footprintProblem: one-of-several

Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Evidence: NPS Text/Photos PDFs in sculptor cache-t3-s5 are 22,151-byte
not-digitized placeholders for this record; judged against the substitute
extract and match evidence in README.md plus inspection of sculpt.py /
candidate.gltf dimensions. No NPS photos were viewed.

## Critique

Two-storey main block with parapet, centred Deco portico with stepped crest, balustrade rail, annex block and bright yellow/aqua/white current palette capture the identity in outline. Critically, bay rhythm is invented, the balustrade floats with no balcony slab, the spiral-stair drum is not in the evidence summary, annex has no cantilevered roof and windows on one face only, seahorse sign is missing, and current paint may not be the nomination-period appearance. Address/size convergence for the pair is plausible but not a footprint-locked match.

## Regression / detail check

Windows regular but invented; floating rail and unsupported drum are regression-type additions. Silhouette: Deco crest present, sign absent; annex roof form wrong.
