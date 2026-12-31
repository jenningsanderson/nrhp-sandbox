---
nrhp_ref: '85000157'
name: Townsend, Henry, Building
state: delaware
county: new_castle
city: Wilmington
address: 709 N. Market St.
gers_id: a21afbb9-d204-4a46-96c9-caca45141a9e
overture_version: 1
status: finished
lon: -75.54989897142856
lat: 39.74309297142857
eave_height_m: 15.2
total_height_m: 15.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000157.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000157.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000157
anchor:
  lon: -75.54989897142856
  lat: 39.74309297142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000e5d76a6a34e352c06da983bc1edf4340d0c4854d2ee352c0ffebdcb419df434018d3a7b02de352c05d4a02791bdf4340a1b6b2e92de352c0ec32fca71bdf43403f236cd333e352c0b4c5da8420df4340b6c9970634e352c0c630ccae20df4340381be1a334e352c0fc917deb1edf4340e5d76a6a34e352c06da983bc1edf4340
  bbox:
  - -75.5500879
  - 39.742972
  - -75.5496637
  - 39.7431849
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000157 — Townsend, Henry, Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 byte-equal to candidate (`cmp` verified), pending judge. Status held.

## Evidence (Section 7, quoted)

"Four-story, five-bay commercial apartment building with rectangular plan... Second to fourth floors is a limestone Beaux-Arts facade featuring ornate panels between second and third, and third and fourth floors. One-over-one double hung recessed windows with three central windows grouped together and one window on either side... Flat roof with ornate denticulated cornice, supported by four large brackets." Rear: "Second through fourth floor windows on large octagnol copper bay supported by four large copper 'beams'... Pressed copper cornice with finials." Lot 20.3 ft x 117.6 ft, "92.5 feet north of the northwest corner of North Market Street and West Seventh Street".

Townsend, Henry, Building (709 N. Market St., Wilmington).
Evidence: NPS Text Sec.7 + Photos p.1 viewed (709 sign visible). 1913 four-story five-bay bearing-wall masonry; Market facade flat concrete panels + smoked-glass display/doors at 1st (1982 reface), limestone Beaux-Arts floors 2-4, ornate panels between floors, 1/1 recessed windows with three central grouped + one each side, 4th-floor segmental-arch lintels, flat roof, ornate denticulated cornice on four large brackets. Shipley (rear) red brick: tall doors with transoms flanking large central wood window, octagonal copper bay floors 2-4 on four copper beams (3 grouped centre + side windows), pressed-copper cornice with finials.
MATCH DECISION (shared-footprint trap): top candidate 405e012d Braunstein's (652.5 m2, score 42.1, 13.8 m) REJECTED - east-side 704-706 across Market. Chosen a21afbb9 named 'Henry Townsend Building' (score 41.8, dist 16.6 m, 256.4 m2): west-side, 6.8 m frontage x 36 m depth vs lot 20.3 ft x 117.6 ft beginning 92.5 ft north of NW corner Market/W.7th, filling entire lot Market-to-Shipley; rear notch in outline is the copper bay zone. Frame u S->N (62 deg), v west into building; Market facade v=-21.2, Shipley v=+15.0 (bay to 16.2). Anchor = footprint ring vertex-mean, unverified.
No procedural generator; explicit dimensions from evidence above.

Identity confidence: confident (reassigned; exact name + lot dims). Chosen GERS a21afbb9-d204-4a46-96c9-caca45141a9e v1,
score 41.8, dist 16.6 m, area 256.4 m2,
Overture height None, name 'Henry Townsend Building', evidence ['dist 16.6m', "name-sim 0.74 'Henry Townsend Building'"].
NRHP point [-75.54947222299995, 39.743038013000046] (never the anchor).
Anchor = footprint ring vertex-mean (-75.54989897142856, 39.74309297142857), unverified.
No Mapillary used; NPS photos sufficient. Render checked vs nomination photo(s).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/canopy/bay/chimneys/dormers as documented; lettering not modelled.

Heights: eave 15.2 m, total 15.8 m. 4-story 1913 limestone Beaux-Arts; eave 15.2/cornice 15.8 m from Photo p.1 proportions; no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

Storefront is 1982 reface per text, modelled generically; copper bay approximated as trapezoidal prism; anchor unverified (offset by bay-notch vertices).

## Judge reviews

# Judge NJ36 (independent; did not sculpt) — 85000157 Townsend, Henry, Building

Final scores: 4.0/4.0/3.5/3.5/4.0 = 3.80
Verdict: PASS
Largest discrepancy: Rear octagonal bay is built in the limestone wall material with no side windows, where the nomination describes a copper bay with windows on its sides.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Massing is the documented 4-story flat-roof rectangular block filling the Market-to-Shipley lot, with rear bay projection. Openings match Section 7 and Photo p.1 (709 sign visible): smoked-glass storefront, five bays on floors 2-4 as one window plus grouped central three plus one, segmental arches on the 4th floor, rear tall doors flanking a large central window, grouped bay windows. Features present: ornate spandrel panels between floors, denticulated cornice on four large brackets, pressed-copper bay cornice with finials and bay support posts; spandrel ornament is plain boxes. Materials scored from sculpt.py/glTF palette, not the flat render: stone texture, wall [0.82,0.78,0.68] suits the limestone Beaux-Arts facade but also wraps the red-brick Shipley rear and copper bay. Footprint fit is good: exact-name footprint, 6.75 x 36.2 m against the 20.3 ft x 117.6 ft lot, rear notch simplified. Renderer painter-sorting triangles partly cover the narrow facade in the cache render; geometry was checked in sculpt.py.
Identity: confident — reassigned away from Braunstein's across Market St.; exact name match plus lot dimensions converge on 709 N. Market St.
