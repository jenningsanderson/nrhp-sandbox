---
nrhp_ref: 93000773
name: Camp Sloggett
state: hawaii
county: Kauai
city: Kokee
address: SW of HI 550
gers_id: 944e15ee-1f15-4ed3-aa8e-71ebb161034f
status: finished
held_reason: null
lon: -159.65031016666669
lat: 22.1235705
eave_height_m: 3.1
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000773.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000773.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000773
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a570287c-9c84-4002-8a5a-a0f400d3b173
  judge_agent: 285a1c70-6c1e-4d53-8ab8-94f674fa5657
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -159.65031016666669
  lat: 22.1235705
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000090d959f4cef463c061a5828aaa1f3640e3a6069acff463c0bec0ac50a41f36409696917acff463c0d61c2098a31f36405ad76839d0f463c069ad68739c1f3640efc7ed97cff463c04182e2c7981f3640e4da5031cef463c0f2cd3637a61f364090d959f4cef463c061a5828aaa1f3640
  bbox:
  - -159.650418
  - 22.123425
  - -159.65017
  - 22.123696
publishable: true
---

# 93000773 - Camp Sloggett

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here.

## Evidence (nomination Section 7, read; Photos pp.1-2, viewed)

- "The main building, the lodge, was built in 1921... single story, board and batten building with a corrugated metal hip roof"
- "The kitchen forms a wing off of the main lodge building. Likewise, a portion of the bathroom projects beyond the main wall"
- "All of the window openings have shutters"
- "Running along the entire length of the building, and facing the forest, is a covered porch. The balustrade is a simple [X] pattern. There are steps to the lawn in the center of the porch and the roof is supported by four square posts"
- "green and white... balcony, shutter, and window frames are painted white, while the main building is painted green"
- Photo p.1: long low lodge under broad light metal hip roof, porch left/center, shuttered window, end door with small awning, lower kitchen roof at far end. Photo p.2: enclosed fire pit in foreground, lodge behind.

## Match decision

Top candidate `944e15ee` (1.2 m from NRHP point, 315.2 m2, score 38.8) accepted as the lodge: elongated 28.7 x 12.1 m footprint matches the long lodge + full-length porch (footprint step at mid-length read as porch widening). Complex flagged: enclosed fire pit (contributing structure), 1960s caretaker cabin, bunk house and pavilion are NOT modelled; only the matched lodge ships. Next candidate 45 m NW (240 m2) is presumably another camp building, rejected for this ref.

## Stages

1. Massing: lodge body + kitchen wing + bathroom projection, hip roofs, porch decks/roofs inside footprint NW strip.
2. Openings/features: shuttered porch-wall windows, center entry, four square posts, balustrade, center steps, back/end windows, kitchen-end door.
3. Materials/refinement: white shutters, foundation band, door awning, roof vent, chimney. Candidate = stage 3.

## Palette / heights

Green board-and-batten (clapboard texture approx.), light galvanized corrugated hip roof, white trim/shutters. Eave 3.1 m, ridge 5.7 m (Photo p.1 proportion; no Overture height), chimney 6.0 m.

## Gaps

- X-pattern balustrade approximated with rail + balusters (no diagonal geometry).
- Porch depth split (2.1 m SW / 4.1 m NE) inferred from footprint step; kitchen/bathroom wing positions inferred.
- Fire pit and noncontributing buildings excluded (complex flag above); unseen elevations inferred.

## Judge reviews

# Judge — 93000773

Sculptor: a570287c-9c84-4002-8a5a-a0f400d3b173
Judge agent: 285a1c70-6c1e-4d53-8ab8-94f674fa5657 (independent)
Method: Section 7 read first from cached nomination text, nomination photos viewed, candidate.gltf rendered with pipeline/render_gltf_png.py plus an opposite isometric view, footprint fit checked against kauai-work/candidates.json, wall texture extracted (render tool ignores textures and shows walls beige — not scored as beige), README claims checked last. No OSM Overpass used.
Pages: Text Section 7 (form p.3 + continuation p.1); Photos pp.1-2 (lodge front/side looking south; fire pit with lodge behind).

Assessment: Long single-story lodge under broad light metal hip roof, kitchen wing at one end, bathroom projection on rear wall, full-length covered porch with center steps and four square posts, six shuttered porch-wall windows and regular rear windows all present and match Section 7/photo p.1. Green wall texture (mean RGB ~38,76,52), light roof and pale trim approximate the documented green-and-white scheme. Footprint 944e15ee is 1.2 m from the NRHP point, 315.2 m2, and model bounds (~26.6 x 31.2 m incl. overhangs) sit close to the 25.6 x 29.9 m footprint extent; fire pit/noncontributing buildings correctly flagged as not modelled rather than silently omitted. Weaknesses: balustrade is vertical balusters, not the documented simple X pattern (admitted in README); porch posts are thin (0.22 m) and the stepped porch roof reads fragmented; trim is cream rather than white; chimney/vent are weakly evidenced (photo shows only a small roof vent/skylight).

Regression/detail: Window regularity good (evenly spaced shuttered porch windows, regular rear row); silhouette low and elongated as photographed; no porte cochere/lanai-pier issue applies; X-balustrade is the one named feature not actually built.

Final scores: 3.5/3.5/3/4/4 = 3.60
Largest discrepancy: X-pattern balustrade replaced by plain vertical balusters, contrary to Section 7's named detail.
Identity: Confirmed as the lodge — nearest candidate by a wide margin (next 45 m away), elongated footprint matches lodge+porch; complex scope (fire pit etc. excluded) is flagged, not an identity doubt.
Verdict: **PASS**
Fix instructions: None required. Optional: diagonal X balustrade members, whiter trim, stouter porch posts.
