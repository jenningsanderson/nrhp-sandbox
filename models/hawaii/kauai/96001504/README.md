---
nrhp_ref: 96001504
name: Civilian Conservation Corps Camp in Kok'e State Park
state: hawaii
county: Kauai
city: Koke'e
address: HI 550 at Kok'e State Park Headquarters
gers_id: b525cb86-14b0-4b2c-bc6a-6d5cab40b9ab
status: held
held_reason: 'camp identity confident but matched building provisionally identified
  as Building #2 Administration; rest of camp unmodelled'
lon: -159.6593795
lat: 22.129855
eave_height_m: 3.4
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001504.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001504.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001504
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: 'camp identity confident but matched building provisionally identified
    as Building #2 Administration; rest of camp unmodelled'
  sculptor_agent: d1450ceb-3594-4fe6-a9ee-abc3c54b365c
  judge_agent: 7278b82d-11cd-421b-bfde-cd514a4d664b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -159.6593795
  lat: 22.129855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ff78af5a19f563c07f85cc954121364070d234281af563c086aa984a3f213640c99063eb19f563c035ecf7c43a2136405837de1d19f563c02ec72b103d213640ff78af5a19f563c07f85cc9541213640
  bbox:
  - -159.659443
  - 22.129803
  - -159.659316
  - 22.129907
publishable: false
---

# 96001504 — Civilian Conservation Corps Camp in Kok'e State Park

Hand-sculpted individually from nomination Section 7 + photos (cached NPS
PDFs; no re-fetch). `sculpt.py` is clean and standalone: no arguments, no
stage parameter, writes `candidate.gltf` beside itself, footprint embedded
via `footprint_from_wkb` about the vertex-mean anchor (never the NRHP
locator point). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement);
final script builds stage 3 exactly (candidate 160827 bytes, sha256
`48bf327d6d37c9c7d4f05358cbb3f387c7ed267677fef27530fc99758fa1fe7b`, verified equal to `rounds/stage-3.gltf`). Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination photos;
renderer painter-sorting artifacts on large quads are not geometry.

## Match decision

Top candidate b525cb86, point-in-footprint + polygon-overlap 1.00, score 120, 88.8 m2 (956 sq ft) 10.8x8.2 m ML rectangle; second candidate 4ab7d616 also overlaps (197.5 m2, barracks-scale). Area converges with Building #2 Camp Administration (812 sq ft + long courtyard porch) and the NRHP point falls in it, so modelled as Building #2; the near-square ML shape alone does not confirm this, hence provisional. Rest of the 11-building camp is unmodelled.

## Evidence (Section 7)

- "complex of eleven wood frame buildings surrounding an open grassed quadrangle measuring 126 by 114 feet"
- "single story, elevated, wood frame, mostly board and batten buildings with corrugated metal gable roofs... single-wall construction"
- "Building #2, used for \"Camp Administration\" ... long, narrow, four rooms in a row building of 812 square feet with a long porch that faces the central courtyard... Evenly spaced six-over-six double-hung windows and original paneled doors"
- "exterior paint scheme, Park Green walls, Spanish White trim, and red roof"

Photos PDF 7 photos viewed (Cooler #11, Mess Hall/Supply #3/#10, courtyard #4/#5/#6/#8, Executive #1, gas house #13, generator #14, Ranger's Cabin #17); site plan Text PDF p.18 and Table 1 p.19 viewed. No dedicated Building #2 photo; form from Section 7 + camp vernacular in photos.

## Stages

1 massing: elevated block on piers, corrugated gable roof, courtyard porch deck + shed roof. 2 openings/features: porch posts + railing, evenly spaced 6/6 windows, paneled doors, rear door + concrete stairs, gable-end windows. 3 materials/refinement: board-and-batten battens, eave trim band, gable vents, Park Green/white/red palette.

## Palette / heights

Park Green board-and-batten walls (clapboard texture), Spanish White trim/porch, red corrugated roof, white-framed glazing - all per nomination paint scheme. Eave 3.4 m, total 5.0 m.

## Gaps / inference

Identification provisional (above); porch side chosen as +v long side facing courtyard per text, orientation from footprint axis; no Building #2 photo, so bay count inferred from four-rooms-in-a-row; heights from single-story camp proportion; other 10 camp buildings unmodelled.

## Judge reviews

# Independent Judge — 96001504 CCC Camp in Kok'e State Park

- Sculptor agent: d1450ceb-3594-4fe6-a9ee-abc3c54b365c
- Judge agent: 7278b82d-11cd-421b-bfde-cd514a4d664b (independent)
- Method: Section 7 read first (text PDF continuation pp.1-4: eleven
  single-story elevated board-and-batten buildings around a 126x114 ft
  quadrangle, corrugated gable roofs, single-wall construction; Building #2
  Camp Administration 812 sq ft, long narrow four rooms in a row, long porch
  facing courtyard, evenly spaced 6/6 double-hung windows, paneled doors;
  Park Green walls / Spanish White trim / red roof); photos PDF 7 photos
  viewed (Cooler #11, Mess Hall #3/#10, courtyard, Executive #1, gas house
  #13, generator #14, Ranger's Cabin #17 — no dedicated Building #2 photo);
  candidate rendered with pipeline/render_gltf_png.py vs camp vernacular in
  photos; footprint vs candidates.json (b525cb86, point-in-footprint +
  polygon-overlap 1.00, 88.8 m2, extent 13.1x11.5 m); README read last.

## Assessment
- Massing: single-story elevated block on piers with corrugated gable roof
  and long courtyard porch — correct camp vernacular; main block aspect
  (~10.8x6.4 m + porch) is only moderately "long, narrow" for four rooms in
  a row, and model extent 14.1x12.7 m exceeds the footprint extent.
- Openings: evenly spaced 6/6 windows and paneled doors per text; muntin
  crosses read oversized/X-braced in render, bay count inferred (no photo).
- Features: porch posts + railing, rear door + concrete stairs, gable
  vents, board-and-batten battens present; porch on the courtyard long side.
- Materials: Park Green walls / Spanish White trim / red corrugated roof
  exactly per the documented paint scheme (wall colour is in the texture
  spec; the flat renderer shows it pale — not counted against the model).
- Footprint fit: 88.8 m2 (956 sq ft) converges with 812 sq ft + porch;
  model sits on the footprint with porch/roof overhang beyond it.

## Regression / detail check
Window regularity good (even spacing per text) though sash detail is
over-drawn; porch posts present and correctly spaced; no false-front/
balcony/rounded-corner elements apply; Park Green/white/red palette is a
documented match, the strongest materials evidence of this tranche.

Final scores: 3.5/3.5/3.5/4.0/3.5 = 3.60
Largest discrepancy: no Building #2 photograph exists in the nomination, so
bay count, porch detail and the only moderately elongated plan are inferred
from text + camp vernacular rather than verified against the building.
Identity: provisional — b525cb86 contains the NRHP point with full polygon
overlap and area converging on Building #2, but a near-square ML rectangle
cannot by itself confirm it is Building #2 rather than another camp
building; the other 10 camp buildings are unmodelled. This identity
uncertainty is separate from the model-quality scores above.
Verdict: **PASS**
