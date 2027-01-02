---
nrhp_ref: '75001242'
name: Bald Head Island Lighthouse
state: north-carolina
county: brunswick
city: Southport
address: S of Southport on Smith Island at Bald Head
gers_id: 9c31cdc9-58bf-4042-be85-82062af40bc9
overture_version: 3
status: finished
held_reason: null
lon: -78.00035548888889
lat: 33.87353091111111
eave_height_m: 27.0
total_height_m: 33.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001242.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001242.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001242
  substitute_source: https://en.wikipedia.org/wiki/Bald_Head_Light
sculpt: sculpt.py
anchor:
  lon: -78.00035548888889
  lat: 33.87353091111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000e6d99bce048053c0efc4515ed0ef4040c8331e5b058053c0778eb74bd1ef4040f1af2f23068053c0e2cee04ad1ef404009652b79068053c08f183db7d0ef404074ea6fae068053c03086cd5bd0ef4040df2a99ad068053c0e921bf23cfef4040c7308221068053c061585936ceef40409eb47059058053c0f6173037ceef40401b7a30ce048053c0a8604326cfef4040e6d99bce048053c0efc4515ed0ef4040
  bbox:
  - -78.0004078
  - 33.8734806
  - -78.0002933
  - 33.8735747
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8c962bbc-4428-466e-94c7-b24c8625f7f5 S5
  judge_agent: 8852b1a1-a136-4222-8e6b-2f0130fe5da2 J5 independent (did not sculpt)
  fix_agent: cbe3c195-d8e2-49ac-89f8-336634efa8ba F4
  rejudge_agent: 5f984d42-1e68-470d-830c-0070d81bf465 RJ4 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001242 — Bald Head Island Lighthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS Text/Photos PDFs are not-digitized placeholders (22151 B). Substitute web extract (Wikipedia/USCG via search): 1817 octagonal stuccoed-brick tower, 110 ft (33.5 m), 36 ft (11 m) wide at base tapering to 14.25 ft at top, mottled stucco originally whitewashed, stone plaque over entrance, lantern room offset, six windows spiralling up (nomination summary). Keeper's quarters are a separate footprint and are not modelled.

NPS Text and Photos PDFs were fetched cache-first and are not-digitized
placeholders for this record; no NPS photos were viewed and none are claimed.
Mapillary was not used.

## Match decision

Chosen candidate 0: score 48.0, dist 13.3 m, area 91.0 m2, name 'Bald Head Lighthouse' (name-sim 0.85); margin 7.0 over Keeper's Quarters (41.0, rejected: separate building). 10.6x10.4 m footprint matches documented 11 m base diameter.
Anchor = footprint ring vertex-mean (-78.00035548888889, 33.87353091111111), never the NRHP point
(-78.00055072699996, 33.87350117300008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.6x10.4 m form on footprint axes
   (u at 0 degrees), roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: cornice/bands, porch/portico/belfry/steps and other documented
   features as specified in `sculpt.py`; lettering/signage not modelled.
5. Fix round (stage 5): Shaft is now a continuous octagonal taper from 10.6 m at the base to the documented 14.25 ft (4.34 m) across at the gallery, with a smaller offset lantern, cone and finial finishing at exactly the documented 33.5 m total; spiral windows are flush sash on the tapered faces, entrance/plaque sit on the octagon face, gallery rail runs all round, base course is octagonal, and the stucco is lightened toward whitewashed. Judge stage-3 largest discrepancy addressed; awaiting re-judge.

Heights eave 27.0 m / total 33.5 m. Palette wall [0.86, 0.82, 0.74, 1],
roof [0.16, 0.17, 0.19, 1], accent [0.25, 0.27, 0.3, 1], texture stucco.
Gaps/inference are flagged in the evidence and match sections; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — 75001242 (NC tranche-3, independent judge J5)

Scores: 3.0/2.5/3.0/3.5/4.0 = 3.2
Verdict: HELD
Largest discrepancy: Stepped octagonal shaft is too fat at the top (6.1 m across vs documented 14.25 ft/4.34 m) and the lantern/cone/finial overshoots the 33.5 m total (finial to 34.1 m)
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Evidence: NPS Text/Photos PDFs in sculptor cache-t3-s5 are 22,151-byte
not-digitized placeholders for this record; judged against the substitute
extract and match evidence in README.md plus inspection of sculpt.py /
candidate.gltf dimensions. No NPS photos were viewed.

## Critique

Recognisable octagonal tapered tower, gallery, offset lantern, plaque and six spiral windows, and base diameter matches the 10.6x10.4 m footprint. But taper is four crude steps rather than a continuous taper, top shaft and 4.1 m lantern are overscale, door/plaque sit on a flat segment at v=D2 rather than clearly on the octagon face, spiral windows are protruding accent cubes, gallery rail is only on one side, and the square base band fights the octagon. Mottled tan stucco is plausible for the present mottled surface but darker/more uniform than whitewashed stucco evidence. Keeper's quarters correctly omitted as a separate footprint.

## Regression / detail check

Windows: six spiral openings are regular in count but boxy/protruding, not flush sash. Silhouette detail: lantern offset and plaque present; finial is an invented-looking stem and exceeds total height; no statue/spire confusion. No regression beyond added crude window cubes.

## Re-judge — stage 5 (NC tranche-3, independent re-judge RJ4)

Final scores: 4.0/3.5/3.5/3.5/4.0 = 3.7
Verdict: PASS
Largest discrepancy: The lantern is a solid dark drum with only glazing bars (no glazed panes), and the stucco is still a uniform tan rather than mottled/whitewashed; taper across-flats is slightly under the documented top width
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Evidence: README substitute extract (NPS PDFs not-digitized placeholders, no NPS photos viewed), sculpt.py inspection, candidate.gltf bounds (10.68 m span, 33.5 m total height), and a render of candidate.gltf. Stage-5 fixes verified in code: shaft is a continuous octagonal taper from the 10.6 m base to 4.34 m across at the gallery, smaller offset lantern with cone and finial finishing at exactly the documented 33.5 m, six spiral windows flush on the tapered faces, entrance and stone plaque on the octagon face, gallery rail all round, octagonal base course, stucco lightened toward whitewashed. Keeper's quarters correctly omitted as a separate footprint.

Regression / detail check: No regression versus stage 3 — stepped shaft, overscale top/lantern and 34.1 m height overshoot all fixed, spiral windows are flush regular sash rather than protruding cubes, rail completed. Silhouette: offset lantern, cone and finial read correctly; no statue/spire confusion.
