---
nrhp_ref: '87001601'
name: Power County Courthouse
state: idaho
county: power
city: American Falls
address: Bannock Ave.
gers_id: 1d46bdb7-54a9-4919-9f75-4e3c71086d2a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.84959309
lat: 42.78280459
eave_height_m: 8.5
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001601.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001601.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001601
sculpt: sculpt.py
anchor:
  lon: -112.84959309
  lat: 42.78280459
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000001c6b35da60365cc04d2ec6c03a644540a35c757863365cc00459aa6631644540c8c8fe1e61365cc0474e70fb2f6445408735954561365cc0ee92dd712f644540463536855f365cc0b999c0632e644540f3f1bf4b5f365cc029f345312f64454029081edf5e365cc0d093d7ef2e644540839e72f15c365cc0e4a320d3356445403571bc4c5e365cc03dbbd7a436644540b21f73af5d365cc0c522e1d6386445401c6b35da60365cc04d2ec6c03a644540
  bbox:
  - -112.8498212
  - 42.7826657
  - -112.8494228
  - 42.783043
publishable: false
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: too-big
---

# 87001601 — Power County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge; L footprint includes additions, bay spacing inferred from photo. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

Two-story Neoclassical/Prairie courthouse, dark red-brown pressed brick, flat roof, white concrete cornice/capping/sills/lintels/inset entrance surround, outset corner pilasters concrete capitals, soldier/rowlock courses, original 5-bay front centered entrance plus setback 6th-bay north addition, L plan with side/rear additions, 4/1+fixed windows over entrance. Photo 1 viewed (view from west).

## Match decision

Corrected rematch score115 point-in-footprint name-sim1.00 'Power County Courthouse' area789.7m2 L-shaped; sheriff candidate rejected by name. Original matcher scored named footprint 112m away (bug) - rejected east ML fragments.
Chosen GERS `1d46bdb7-54a9-4919-9f75-4e3c71086d2a` v1, corrected score 115.0, dist 0.0 m,
area 789.7 m², sources OpenStreetMap, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-112.849593090, 42.782804590), never the NRHP point
(-112.84952639099998, 42.78290767100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 36.1×24.3 m frame at 67.5°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 8.5 m / total 9.2 m from nomination form, stories and
photo proportion (Overture height None). Palette/texture `brick` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Stage 5 fix (2026-12-30)
Regular 5-bay front rebuilt (equal bays, centred entrance, triple fixed lights above, pilasters at bay divisions, stronger white cornice/capping); 6th-bay addition set back and lowered, recessed from front plane. L-footprint additions remain flagged.
Regression check: window regularity/bay rhythm and silhouette (roof form, spire/cross, dormers, chimneys) re-checked against nomination text/photos; no over-complication added. Held verdict and identity/footprint caps above remain honest — awaiting independent re-judge, no pass claimed. `candidate.gltf` = `rounds/stage-5.gltf`, built by clean `sculpt.py` (no arguments).

## Stage 6 fix (2026-12-30)
Solid entrance-surround slab replaced with jambs+lintel so centred door reads; west side bays added both floors in front rhythm (side walls blank, photo from west) + rear-addition side sash. Cap: L footprint includes side/rear additions (merged). `candidate.gltf` = `rounds/stage-6.gltf`, built by clean `sculpt.py` (no arguments), verified run. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Judge review — 87001601 Power County Courthouse

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: L footprint (789.7 m2) includes side/rear additions; front bay rhythm/centered entrance read uneven vs the regular 5-bay + setback 6th-bay photo facade
footprintProblem: merged

Point-in-footprint, name-sim 1.00, dist 0.0 m, identity certain. Flat roof, dark brick, white trim/cornice and corner pilasters present; cornice/capping and inset entrance surround weak, side walls blank, window sizes irregular. Photo 1 (from west) is the identity check.

## Independent re-judge — stage-5 (2026-12-30)
Rendered candidate.gltf (= rounds/stage-5.gltf) in four azimuths and compared against Section 7 text and digitized photos in cache-tranche1-2; regression/detail pass on identity, window regularity/bay rhythm, and silhouette details. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Pilasters/capitals and white cornice strengthened; window rhythm regular, entrance regression noted above.
Final scores: 3/3/4/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Regular 5-bay front and setback 6th bay now read, but solid entrance-surround slab hides the centred door and main-block side walls are blank; L footprint includes side/rear additions
footprintProblem: merged

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3.5/3.5/4/4/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Centred door and west bays now read with regular five-bay front, but L footprint includes side/rear additions as blank slabs (merged cap)
footprintProblem: merged
