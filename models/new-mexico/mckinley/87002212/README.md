---
nrhp_ref: '87002212'
name: White Cafe
state: new-mexico
county: mckinley
city: Gallup
address: 100 W. Sixth-sixth Ave.
gers_id: 95ea333f-9dfd-4c30-b091-635ff2261286
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.7421255
lat: 35.52796922
eave_height_m: 8.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002212.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002212.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002212
sculpt: sculpt.py
anchor:
  lon: -108.7421255
  lat: 35.52796922
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000087e8c6aa772f5bc0796e46729ec341403da0c783882f5bc0f69a1e1494c34140031b214d862f5bc0b39cdf8b8ac341404d632074752f5bc0a2b030e994c3414087e8c6aa772f5bc0796e46729ec34140
  bbox:
  - -108.7427072
  - 35.5276656
  - -108.7415438
  - 35.5282729
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002212 — White Cafe

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

c.1928 two-story corner Decorative Brick, flat roof, blond brick with dark-red glazed brick parapet cap/dentil row/arches/soldier sills, geometric designs between floors, corner entrance, painted CAFE signs north/east. Photo viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `95ea333f-9dfd-4c30-b091-635ff2261286` v2, score 33.5, dist 6.5 m,
area 3491.7 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
nearest 6.5m (score 33.5) but footprint is merged downtown block (3492m2); cafe portion modelled at NRHP point end of block, flagged.
Anchor = footprint ring vertex-mean (-108.7421255, 35.52796922), never the NRHP point
(-108.74154583799998, 35.528139914000064).
Footprint problem: merged block footprint; building portion extent approximated.

## Model / stages / palette / heights

1. Massing: footprint-rooted 28×20 m main block on footprint axes
   (u at 20°, front at +v, centre offset 30,-2), roof flat, plus documented wings/towers where present.
2. Openings/features: 7 front bays, 5 side bays, 2 floor(s), arch openings, door at t=0.92.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 8.2 m / total 9.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: narrowed to corner cafe with chamfered corner entrance, dark windows (solid-red fixed), glazed-brick cap/dentils/geometric tiles in roof-red, CAFE painted panel + bracketed blade sign, party/rear rows removed. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
CAFE panel moved to storefront fascia (no longer overlaps upper window), blond brick + dark-red glazed brick via baseColorFactor+brick texture; merged-block extent unchanged/demoted. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
