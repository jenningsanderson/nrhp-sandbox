---
nrhp_ref: 73000175
name: Gov. John Wentworth House
state: new-hampshire
county: rockingham
city: Portsmouth
address: 346 Pleasant St.
gers_id: dbd1030f-d6dd-439d-9512-cebc1006a104
overture_version: 2
status: held
lon: -70.753012496
lat: 43.073364902
eave_height_m: 7.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000175
sculpt: sculpt.py
anchor:
  lon: -70.753012496
  lat: 43.073364902
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000300000003c084b862db051c0675b728170894540a0c4e74e30b051c05aa7806a728945404c05700e32b051c069ddabfb6c8945404c080c4831b051c0a5e1ef726c8945402e628ed431b051c0bdfbe3bd6a8945405d9e735c32b051c0460d011b6b8945406de0b31a37b051c0dde9735a5c89454091e744cc36b051c0a704c4245c894540c099f3e736b051c05aaf33cf5b894540798e6dbe36b051c0ef12e6875b894540618e1ebf37b051c055de8e705a89454061d6d52e37b051c09186ae9f59894540326cde8236b051c0af15230159894540856dd5bf35b051c0c1c8cb9a588945404ab4e4f134b051c0971b0c755889454044aff5fb34b051c019f4ef445a8945409e561bad34b051c0d83274475a8945406255736f34b051c0fb928d075b8945404ba0771934b051c04930d5cc5a89454021df4a1b33b051c0f4250ae35d894540f8bbc16133b051c0ac8db1135e894540c2ed1a3e33b051c06a566c825e8945408101295632b051c0f4250ae35d894540cffd309d31b051c07041b62c5f894540762b950131b051c004cd429660894540bd67c98830b051c0ce0f6d1162894540e773493030b051c062c90b9f63894540b84bd18030b051c0c12d69d6638945409ad6016b30b051c0f69c4f7864894540647b88a130b051c08b8a389d64894540edeb658030b051c04fb4064a65894540edeb658030b051c0d82148ef658945405ebe501b30b051c09604a8a965894540cad067f62fb051c0d24a6b1d66894540facd69bb2eb051c067f6d445658945408f311c742eb051c078472124668945403c9281f22db051c0d8f335cb65894540c54a16412db051c0fa1f05f4678945406026e5492db051c00c5de4f967894540619f4a172cb051c01641adb36b894540138fd5f72bb051c0f9cbdd9d6b8945402b0252512bb051c0454948a46d894540dd4a65402cb051c0a437dc476e894540bad0a6342cb051c00fa6176b6e8945400668b6862db051c01af274536f894540608209922db051c0af8339306f894540d13a4fe12db051c07a28c0666f8945403c084b862db051c0675b728170894540
  bbox:
  - -70.7534025
  - 43.073012
  - -70.7526439
  - 43.0738042
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (rockingham-5): assumptive merged 1872.1m2 house+1927
  nursing-home complex footprint, historic block vs nursing-home sub-footprint unverified
  (JUDGE, mean 3.40 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (rockingham-5): assumptive merged 1872.1m2
    house+1927 nursing-home complex footprint, historic block vs nursing-home sub-footprint
    unverified (JUDGE, mean 3.40 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000175 — Gov. John Wentworth House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1763 2.5-story wooden dwelling, central hall, three main chimneys, hip roof, symmetric 5-bay front, Federal doorway, modillioned portico (enclosed vestibule) on two Tuscan columns, quoined corners, seven dormers segmental/triangular pediments, roof balustrade, modillioned cornice; kitchen wing along Wentworth St; large brick nursing home added south side/rear 1927. Photos: white clapboard, dark shutters, oval window and bay on right/side elevation, dormers, fence with urn posts.

## Match decision

identity_held/assumptive merged: top dbd1030f 'Mark Wentworth House' 1872.1m2 score34.4 dist22.7 is the whole house+nursing-home complex (text: brick nursing home attached south/rear 1927), not the historic house alone; REJECTED 2a3c0554 185.1m2 NW across street (front faces NW toward Pleasant, house SE of street) and Wentworth-Gardner/Joshua Wentworth name-similar houses. Model only historic NE block+kitchen wing inside merged footprint; rest of complex not modelled, footprint fit poor/held.
Chosen GERS `dbd1030f-d6dd-439d-9512-cebc1006a104` v2, score 34.4, dist 22.7 m, area 1872.1 m².
Identity: assumptive identity_held (merged complex).
Anchor = footprint ring vertex-mean (-70.753012496, 43.073364902), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs/tower per nomination (u at 65°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Materials/refinement: bands/cornices, chimneys, dormers, portico/steps,
   balustrade/lantern as documented; lettering not modelled.
5. Fix round: attached 1927 brick nursing home modelled explicitly as subordinate flat-roofed brick masses (accent=brick, historic windows/shutters dark) filling the merged footprint S/SW of the historic block — height inferred, flagged; historic block gains seven dormers (3 front/2 rear/1 each side), quoined corners, dark shutters both floors, and side bay window. Awaiting re-judge; held, merged-footprint identity still flagged.

Heights eave 7.2 m / total 10.0 m from nomination form/storeys and
photo proportion; no Overture height used.
Unseen elevations follow the documented rhythm; inference flagged above.

## Judge reviews

# Judge review — 73000175 Gov. John Wentworth House
Judge agent: 19617e68-2d07-4263-b3ad-713e4eb43603
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Model occupies only the NE historic block of the 1,872 m2 merged house+nursing-home footprint; split/verify sub-footprint or model/flag the attached brick nursing home explicitly
footprintProblem: merged
Historic block itself: 2.5-story white clapboard, hip roof, symmetric 5-bay front, portico, three chimneys, front dormers and oval side window are recognisable.
Only 3 of seven dormers, no quoined corners, no dark shutters, and the documented side bay window is absent (disc window only).
Identity scrutiny: assumptive merged match at 22.7 m; kitchen wing plus main block leave most of the GERS footprint unmodelled, so footprint fit fails the bar.
Materials/colour are right; placement within the merged outline remains unverified.

## Re-judge after stage 5
Re-judge scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: 1927 nursing home is two rectangular brick fills with invented regular 3-storey fenestration that swamp the historic block; verify its true sub-footprint shape/height and subordinate it
footprintProblem: merged
Historic block improves materially: seven dormers, quoined corners, dark shutters both floors and side bay window now present, and the merged footprint is filled rather than mostly empty.
Regression/detail defect: nursing-home height and dense regular windows are complexity without evidence, and in render the historic house reads as a small appendage — openings/massing stay at 3.
Improvement 3.00→3.40, but below the 3.5 bar; merged identity still flagged.
