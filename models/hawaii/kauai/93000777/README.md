---
nrhp_ref: 93000777
name: Kilauea Plantation Manager's House
state: hawaii
county: Kauai
city: Kilauea
address: 4591 Kauwa Rd.
gers_id: 5cd69ebf-29bf-4278-a3d2-587ee72204e8
status: finished
held_reason: null
lon: -159.4096185
lat: 22.20223833333333
eave_height_m: 6.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000777.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000777.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000777
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: d1450ceb-3594-4fe6-a9ee-abc3c54b365c
  judge_agent: 7278b82d-11cd-421b-bfde-cd514a4d664b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -159.4096185
  lat: 22.20223833333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000abfd4cf1bed63c040f67af7c7333640e6ce4c301ced63c039b4c876be3336400a664cc11aed63c0b83d4162bb333640404e98301aed63c0b6f292ffc9333640c26b97361ced63c025cade52ce333640a452ec681ced63c02e573f36c93336400abfd4cf1bed63c040f67af7c7333640
  bbox:
  - -159.409718
  - 22.202078
  - -159.409447
  - 22.202367
publishable: true
---

# 93000777 — Kilauea Plantation Manager's House

Hand-sculpted individually from nomination Section 7 + photos (cached NPS
PDFs; no re-fetch). `sculpt.py` is clean and standalone: no arguments, no
stage parameter, writes `candidate.gltf` beside itself, footprint embedded
via `footprint_from_wkb` about the vertex-mean anchor (never the NRHP
locator point). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement);
final script builds stage 3 exactly (candidate 194124 bytes, sha256
`c9cefba0b617e5e7abff5880c7c6c1301af4b8b3134c0e533c65d534e742b28b`, verified equal to `rounds/stage-3.gltf`). Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination photos;
renderer painter-sorting artifacts on large quads are not geometry.

## Match decision

Top candidate 5cd69ebf, 2.2 m from NRHP point, score 37.8, 550.1 m2; next candidates 168 m+ away. Accepted. The polygon's north (26.5 m, 164 deg) and east (25.7 m, 74 deg) edges are the two butterfly wings meeting at the NE join; area exceeds the one-room-deep wings because the ML polygon also covers the inner court, so each wing is modelled as an ~8.5 m-deep band along its edge. Overture ML height 5.01 m is below a two-story eave and was not used.

## Evidence (Section 7)

- "The building is a two story structure. The ground story is of stone; the second floor is of wood frame construction with a wood shingle exterior."
- "low pitched hipped roof with wide overhangs and small gable projections at the extreme ends of the hip"
- "wide porch along the front of the house... supported by tapered stone columns and a low stone wall runs between the columns... At the center of the elevation is a porte cochere"
- "three projections interrupt the slope of the hipped roof, creating a lower pitched roof with large windows set in the higher exterior walls"
- "built in a \"butterfly plan,\" with the entry hall located at the joining of the two wings... only one room deep"
- "living area of the home, excluding the lanai, is 6114 square feet"

Photos PDF pp.1-2 viewed (pdftoppm): p.1 house from driveway - stone ground floor, shingled upper, stone chimney, wide eaves; p.2 stone cottage/wash house, a separate outbuilding, not modelled. Stone garage also excluded.

## Stages

1 massing: two butterfly wings (stone ground, shingle upper), low hips with wide overhangs, single-story kitchen wing. 2 openings/features: front porch + tapered stone columns + low stone wall, porte cochere, three roof-slope projections with large windows, French doors, wide upper windows, casements at back, arched entry at wing join. 3 materials/refinement: stone chimney at join, small gable projections at hip ends, lanai over porte cochere, story band.

## Palette / heights

Lava-stone ground story (dark accent), wood-shingle upper walls (clapboard texture, brown-grey), dark shingle hips, cream trim. Writer has wall/roof/trim/accent only; stone vs shingle split approximated by accent vs wall. Eave 6.2 m, total 8.0 m.

## Gaps / inference

Footprint/court mismatch flagged above; wing depth 8.5 m inferred from one-room-deep text + footprint edges; porch/porte-cochere projection beyond footprint south edge is per text, not footprint; heights from two-story proportion, no surveyed height in nomination; unseen elevations follow text rhythm (inference).

## Judge reviews

# Independent Judge — 93000777 Kilauea Plantation Manager's House

- Sculptor agent: d1450ceb-3594-4fe6-a9ee-abc3c54b365c
- Judge agent: 7278b82d-11cd-421b-bfde-cd514a4d664b (independent)
- Method: Section 7 read first (text PDF pp.3-4: two-story, stone ground /
  wood-shingle upper, low hipped roof wide overhangs, front porch on tapered
  stone columns + low stone wall, central porte cochere, three roof-slope
  projections, butterfly plan one room deep, 6,114 sq ft); photos PDF pp.1-2
  viewed (p.1 house from driveway, p.2 separate stone cottage — correctly not
  modelled); candidate.gltf rendered with pipeline/render_gltf_png.py and
  compared with photos; footprint fit checked against candidates.json
  (5cd69ebf, 2.2 m, 550.1 m2, extent 27.9x31.9 m, 6 verts); README read last.
  Renderer painter-sorting on large quads discounted.

## Assessment
- Massing: butterfly wings as bands along the polygon's north/east edges with
  the inner court left open reads correctly in render; two stories, single-story
  kitchen wing, low hips with wide overhangs. Wing depth ~8.5 m is deep for
  "one room deep" and total extent 34.0x34.7 m exceeds the footprint extent.
- Openings: French doors / wide upper windows / casements present but sparse
  and irregularly spaced in render vs the photo's regular upper rhythm; the
  three roof-slope projections with large windows are barely legible.
- Features: porch with tapered stone columns + low wall, porte cochere,
  arched entry at join, stone chimney, small gable projections at hip ends,
  lanai over porte cochere — all signature items present, porch largely
  hidden from the render angle.
- Materials: dark lava-stone ground vs shingle upper split is clear; stone
  reads near-black/uniform rather than variegated lava rock, upper walls pale.
- Footprint fit: bands follow the two wing edges and do not fill the court
  the ML polygon covers — correct response to a court-covering polygon, but
  porch/porte-cochere project beyond the south edge and wing depth is inferred.

## Regression / detail check
Window regularity is the weak point (sparse, uneven upper windows vs photo);
no false-front/balcony/rounded-corner elements apply; porch posts are tapered
stone columns per text (not thin wood posts — correct); stone/shingle/roof
palette plausible from B&W photo. No over-complication; roof slabs merge
visually at the wing join.

Final scores: 4.0/3.5/4.0/3.5/3.0 = 3.60
Largest discrepancy: wing depth/extent — 8.5 m-deep bands and 34 m model
extent overshoot a one-room-deep butterfly plan inside a 27.9x31.9 m footprint,
and upper-window rhythm is sparser than the photo.
Identity: strong — 5cd69ebf is 2.2 m from the NRHP point, next candidate
168 m+ away; court-covering ML polygon is a footprint-shape flaw, not an
identity doubt. Outbuildings (garage, wash house/cottage) correctly excluded.
Verdict: **PASS**
