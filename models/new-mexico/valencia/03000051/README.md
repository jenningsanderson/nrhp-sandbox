---
nrhp_ref: '03000051'
name: Otero's 66 Service
state: new-mexico
county: valencia
city: Los Lunas
address: 100 Main St.
gers_id: e50c6a77-af73-43c4-934a-f8ba78028ab1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.73528658
lat: 34.8070579
eave_height_m: 3.4
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000051
sculpt: sculpt.py
anchor:
  lon: -106.73528658
  lat: 34.8070579
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000076d77ed70caf5ac04f3283424e674140455bdfd110af5ac0b4af3c484f6741407a408f0711af5ac02c4833164d674140e25cc30c0daf5ac0c7ca79104c67414076d77ed70caf5ac04f3283424e674140
  bbox:
  - -106.7354144
  - 34.8070088
  - -106.7351588
  - 34.807107
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000051 — Otero's 66 Service

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

One-story stucco former Phillips 66 station, steeply pitched gable roof, small gabled entry front center, wings flanking entry, restrooms side walls, exposed rafters/slight overhang, louvered vents in gable ends, wood casement + 4/4 double-hung windows, sited obliquely at Main St/NM314. Photo 1 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `e50c6a77-af73-43c4-934a-f8ba78028ab1` v2, score 38.8, dist 1.2 m,
area 170.2 m², name None, evidence ['dist 1.2m'].
Score38.8 dist1.2 at 100 Main St; duplicate overlapping footprint south rejected.
Anchor = footprint ring vertex-mean (-106.73528658, 34.8070579), never the NRHP point
(-106.73515889099997, 34.807012934000056).
Footprint problem: none.

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.48×7.5 m plan on footprint axes
   (u at -8.8°, front at +v), gable_u roof, eave 3.4 m / total 5.9 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: gabled entry porch, rafter tails, gable vents.

Heights: Eave 3.4/total 5.9m steep gable from photo. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Long barn split into steep-gable cottage center (ridge 6.2, front gable) + lower flanking wings; center entry gable with door and signage panel/letter bars; louvered vent disc, casement windows, exposed rafter brackets; white stucco/dark roof.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Entry gable enlarged (4.4m wide, ridge 4.95m) with 3.7m sign panel and larger letter bars; flanking wings demoted (eave 2.75/ridge 4.25m) so the cottage centre dominates the overstretched footprint; box openings on wall planes; white trim / green accent factors explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
