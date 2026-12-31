---
nrhp_ref: '91000602'
name: Santa Clara Hotel
state: new-mexico
county: mora
city: Wagon Mound
address: 111 Railroad Ave.
gers_id: 3e89b8e5-7221-478e-92af-8a3ab0c9afe3
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.70685108
lat: 36.00838275
eave_height_m: 7.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000602.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000602.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000602
sculpt: sculpt.py
anchor:
  lon: -104.70685108
  lat: 36.00838275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ac9223f83a2d5ac0986da7ad11014240b015d9733e2d5ac0a8565f5d15014240753fa7203f2d5ac026ac8db113014240a65c86a43b2d5ac016c3d50110014240ac9223f83a2d5ac0986da7ad11014240
  bbox:
  - -104.706978
  - 36.008301
  - -104.7067242
  - 36.0084645
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000602 — Santa Clara Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

Two adjacent two-story flat-roofed adobe commercial buildings facing NW on Railroad Ave: lower wider brick-facade building (corner pilasters, segmental-arch lintels, two first-story bays, canopy on 4 metal posts, 3 long 2/2 upper windows + door) and taller narrower cast-concrete-block facade SW (recessed double door, display windows, 2 large upper casements, metal cornice with corner finials); both facades painted light brown. Photos 1-4 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `3e89b8e5-7221-478e-92af-8a3ab0c9afe3` v1, score 33.8, dist 6.2 m,
area 158.0 m², name None, evidence ['dist 6.2m'].
Nearest score33.8 dist6.2 on Railroad Ave (road evidence) chosen; overlapping duplicate footprints adjacent (164/257m2) are same complex from other sources. PROVISIONAL footprint is front strip only.
Anchor = footprint ring vertex-mean (-104.70685108, 36.00838275), never the NRHP point
(-104.70671838999999, 36.00825993700005).
Footprint problem: fragmented/overlapping duplicates; chosen footprint depth 6.8m understates building depth.

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.87×6.76 m plan on footprint axes
   (u at -33.0°, front at -v), flat roof, eave 7.0 m / total 7.9 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: taller SW block, canopy + posts, cornice, finials.

Heights: Eave 7.0/taller block 7.9m two-story from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Two-block split legible: red-brick block (pilasters, segmental lintels, 3 upper 2/2 + upper door, display bays, canopy on 4 posts) vs taller pale cast-concrete block (large casements, recessed double door, display windows, dark metal cornice + corner finials); flat parapet caps replace blank facades.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Facade identity strengthened within the front-strip footprint: pilasters/caps, segmental lintels, canopy posts, metal cornice and finials enlarged; cast-concrete-block coursing on the east block vs brick storey band west; both facades in documented light-brown paint factors; box openings throughout.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
