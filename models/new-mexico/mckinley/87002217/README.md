---
nrhp_ref: '87002217'
name: Grand Hotel
state: new-mexico
county: mckinley
city: Gallup
address: 306 W. Coal Ave.
gers_id: cd08b2a5-1302-4cba-8bd8-7a257137fe8f
overture_version: 1
status: finished
held_reason: null
lon: -108.74461125
lat: 35.52684732
eave_height_m: 8.6
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002217.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002217.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002217
sculpt: sculpt.py
anchor:
  lon: -108.74461125
  lat: 35.52684732
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009d05eb49aa2f5bc0018a912573c34140aaa2d34ea82f5bc005662a696ac341404c78f821a52f5bc063f261516cc341403fdb0f1da72f5bc0f4d59f0e75c341409d05eb49aa2f5bc0018a912573c34140
  bbox:
  - -108.7447686
  - 35.5266849
  - -108.7444539
  - 35.5270098
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002217 — Grand Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

c.1925 Ricca's Mercantile/Grand Hotel, two-story Decorative Brick flat roof symmetrical south facade, center entry with sidelites/transom, storefronts either side, five paired upper windows asymmetrically spaced, brick coping/decorative coursework, perpendicular sign. Photo viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `cd08b2a5-1302-4cba-8bd8-7a257137fe8f` v1, score 90.0, dist 0.0 m,
area 599.6 m², sources OpenStreetMap, Overture name None.
score 90.0 point-in-footprint, 600m2; overlapping duplicate footprints nearby rejected.
Anchor = footprint ring vertex-mean (-108.74461125, 35.52684732), never the NRHP point
(-108.74461585099999, 35.52680017600005).
Footprint problem: duplicate overlapping footprints in area.

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.9×28 m main block on footprint axes
   (u at -160°, front at +v, centre offset -1.8,3.1), roof flat, plus documented wings/towers where present.
2. Openings/features: 5 front bays, 6 side bays, 2 floor(s), rect openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 8.6 m / total 9.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: five paired asymmetrically-spaced upper windows, blade sign offset from centre window with bracket/letter bars, light coping + decorative coursework, proper storefronts, party-wall windows removed. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.
