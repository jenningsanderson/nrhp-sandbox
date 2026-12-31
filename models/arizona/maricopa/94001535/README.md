---
nrhp_ref: "94001535"
name: Sharp, M. J., House
state: arizona
county: maricopa
city: Phoenix
address: 1012 S. 1st Ave.
gers_id: c3c85aad-5f7e-4860-8012-d5d6e3ad4ec8
overture_version: 1
status: held
held_reason: "awaiting independent judge; identity_held: assumptive nearest 19.4m west of point (faces east), score 20.6, margin small over neighbours; shrunk to documented 15x25ft"
lon: -112.07535975
lat: 33.43754834
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001535.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001535.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001535
sculpt: sculpt.py
anchor:
  lon: -112.07535975
  lat: 33.43754834
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000e818eb76d1045cc064ed4a2602b84040479451c0d1045cc0a6aec62302b8404006d3d5c2d1045cc058f7d91203b840403be3fbe2d2045cc0f3bb9f0903b8404011644ee1d2045cc0f936589302b84040fff5c07dd3045cc01179268f02b84040d576137cd3045cc0f97e0f0302b84040bdec8d10d4045cc011c1ddfe01b840409f8ec70cd4045cc0f4ad6aa400b840403b843b61d3045cc0712b73a900b8404046a5225fd3045cc01e47bdf1ffb740402f698cd6d1045cc041c17bfdffb740402448a5d8d1045cc0ace7ffb000b84040005bb972d1045cc000e65ab400b84040e818eb76d1045cc064ed4a2602b84040
  bbox: [-112.0754434, 33.4374983, -112.0752837, 33.4375938]
---

# 94001535 — Sharp, M. J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

ca.1900 vernacular Victorian, rectangular 1-story brick 15x25ft, high-pitched gable asbestos-tile roof, stone foundation, pitched-roof veranda, two symmetric 1/1 windows about central entry, single window each gable wall, panel door with transom, pent roofs/decorative shingles/attic ventilators at gable heads, segmental-arch windows, early rear shed addition.

## Match decision

Chosen GERS `c3c85aad-5f7e-4860-8012-d5d6e3ad4ec8` v1, score 20.6, dist 19.4 m,
area 117.0 m². identity_held: assumptive nearest 19.4m west of point (faces east), score 20.6, margin small over neighbours; shrunk to documented 15x25ft
Anchor = footprint ring vertex-mean (-112.07535975, 33.43754834), never the NRHP point
(-112.07508056499995, 33.43760428000007). Model centre offset (-2.37, 0.91) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 4.6×7.6 m main range (u at -90°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.55, 0.24, 0.16, 1] texture `brick` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.38, 0.36, 0.34, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 3.4 m / total 6.2 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): symmetric front 1/1 pair 0.85m, sides single documented window each, rear pair; pent roof/brackets/transom emphasized; duplicate GERS identity cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.
