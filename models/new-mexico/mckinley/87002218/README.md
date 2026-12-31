---
nrhp_ref: '87002218'
name: Drake Hotel
state: new-mexico
county: mckinley
city: Gallup
address: 216 E. Sixty-sixth Ave.
gers_id: 9ca2dd4f-968c-4e18-81d0-b3b30713af95
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.73943698
lat: 35.52878438
eave_height_m: 9.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002218.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002218.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002218
sculpt: sculpt.py
anchor:
  lon: -108.73943698
  lat: 35.52878438
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000081b4ff01562f5bc0fe367aebb2c341400557d4bb532f5bc0e55bc41ca9c341409c25b7dc4f2f5bc0906b9e7eabc34140e2e24d23522f5bc014877d4cb5c3414081b4ff01562f5bc0fe367aebb2c34140
  bbox:
  - -108.7396245
  - 35.5285984
  - -108.7392494
  - 35.5289703
publishable: false
footprint_problem: none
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
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002218 — Drake Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1919 two-story Decorative Brick blond brick, flat roof, concrete-capped pedimented parapet, stepped cornice/dentils, 1/1 windows segmental arches dark highlights concrete lug sills, north entry arched transom/sidelites, corner entrance. Photo viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `9ca2dd4f-968c-4e18-81d0-b3b30713af95` v2, score 90.0, dist 0.0 m,
area 825.0 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
score 90.0 point-in-footprint, 825m2.
Anchor = footprint ring vertex-mean (-108.73943698, 35.52878438), never the NRHP point
(-108.73937768799999, 35.52877534100003).
Footprint problem: footprint may include rear annex.

## Model / stages / palette / heights

1. Massing: footprint-rooted 23×32 m main block on footprint axes
   (u at 20°, front at +v, centre offset 2.3,-3.5), roof flat, plus documented wings/towers where present.
2. Openings/features: 7 front bays, 8 side bays, 2 floor(s), arch openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 9.0 m / total 10.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: triangular pedimented parapet replacing flat slab, dentil stepped cornice, larger/fewer arch windows with lug sills, corner entrance, dark storefronts, party-wall rows removed. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
pediment taller/wider, invented side arch row removed, blond brick via baseColorFactor+brick texture, concrete trim unchanged. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
