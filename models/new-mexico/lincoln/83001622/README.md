---
nrhp_ref: '83001622'
name: New Mexico Military Institute Summer Camp, Main Building
state: new-mexico
county: lincoln
city: Ruidoso
address: Carrizo Canyon
gers_id: 13cdb790-1fb0-4b32-8b5b-9b60e8b91b72
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; fragment footprint only part of U-shaped building; wings separate
  footprints
lon: -105.66946675
lat: 33.3063464
eave_height_m: 6.4
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001622.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001622.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001622
sculpt: sculpt.py
anchor:
  lon: -105.66946675
  lat: 33.3063464
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000003d59a41d76a5ac07e62ae5637a740402ba798ded96a5ac096766a2e37a7404031ac87d4d96a5ac0d3dc0a6135a7404009da8937d76a5ac0bbc84e8935a7404003d59a41d76a5ac07e62ae5637a74040
  bbox:
  - -105.6695477
  - 33.3063165
  - -105.6693858
  - 33.3063763
publishable: false
footprint_problem: split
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
    iteration continues; fragment footprint only part of U-shaped building; wings
    separate footprints
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001622 — New Mexico Military Institute Summer Camp, Main Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1926-27 U-shaped Main Building: semi-basement rock first floor, plastered frame/stucco second floor, flat roof with regularly stepped (crenellated) parapet, single/paired double-hung windows flush in wood surrounds, 10-12in exposed vigas east/west and false vigas south, central front entrance with steps, igneous rock fireplace. Photos 1-4 viewed (front from north, wings extending north).
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `13cdb790-1fb0-4b32-8b5b-9b60e8b91b72` v4, score 36.1, dist 3.9 m,
area 89.7 m², name None, evidence ['dist 3.9m'].
Nearest score36.1 dist3.9 chosen but PROVISIONAL: footprint is only a 14.9x6.1m fragment of the U-shaped building (wings appear as separate footprints NW); larger 370m2 candidate 39m NW may be a wing. Modelled as documented two-story block on this fragment; identity/footprint need judge/coordinator check.
Anchor = footprint ring vertex-mean (-105.66946675, 33.3063464), never the NRHP point
(-105.66953725399998, 33.30627785100006).
Footprint problem: fragmented: U-plan wings not in footprint; provisional.

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.86×6.08 m plan on footprint axes
   (u at 2.0°, front at -v), flat roof, eave 6.4 m / total 7.3 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: rock base band, crenellated parapet, viga ends, rock chimney, entry steps.

Heights: Eave 6.4/total 7.3m stepped parapet from two-story form + photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Single block expanded to documented U: central block + two front wings with courtyard (footprint is a fragment, flagged); crenellated merlon boxes on parapets replace floating frames; rock first-floor bands with coursing, stucco upper, viga rows, central entry steps, paired windows on wings/courtyard faces.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

U wings drawn in from v=-11 to -8.5 and lowered so the model sits closer to the split/fragment footprint; zigzag rock-coursing bands removed (rock first floor now a solid stone factor with cap band); merlons/vigas enlarged; box openings; wood-surround trim factor explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
