---
nrhp_ref: "86001580"
name: House at 185 Washington
state: arizona
county: maricopa
city: Wickenburg
address: 185 Washington
gers_id: 28a2af5f-6713-4faf-b5e8-72b412846c21
overture_version: 3
status: held
held_reason: "awaiting independent judge; identity_held name and dimension mismatch"
lon: -112.72919415
lat: 33.96617355
eave_height_m: 3.3
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001580.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001580.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001580
sculpt: sculpt.py
anchor:
  lon: -112.72919415
  lat: 33.96617355
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000072666089ac2e5cc07885f4caabfb404031c22511ab2e5cc056cfee35a9fb40402cf180b2a92e5cc025fd625babfb40406d95bb2aab2e5cc048b368f0adfb404072666089ac2e5cc07885f4caabfb4040
  bbox: [-112.7292808, 33.9661014, -112.7291075, 33.9662457]
---

# 86001580 — House at 185 Washington

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

c.1915 Transitional Bungalow 48x25ft, rusticated CMU walls, gable v-crimp metal roof, exposed rafters, 6/1 wood double-hung, offset-left 15-lite entry with sidelights, entry porch; photo shows front gable, recessed porch at right and chimney.

## Match decision

Chosen GERS `28a2af5f-6713-4faf-b5e8-72b412846c21` v3, score 21.3, dist 18.7 m,
area 127.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Score21.3 dist18.7m, candidate named The Henry Wickenburg House (127m2, 12.1x10.6m) vs documented 14.6x7.6m; nearest defensible, modelled 12.0x7.6m inside footprint. identity_held (name/dims).
Anchor = footprint ring vertex-mean (-112.72919415, 33.96617355), never the NRHP point [-112.72924549499999, 33.966409629000054].
Identity: identity_held name and dimension mismatch.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at -46.4°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): rusticated-CMU (ashlar) wall colour encoded; front cross-gable over recessed right porch, exposed rafter tails. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.62, 0.55, 0.47, 1] (ashlar), ROOF [0.55, 0.57, 0.58, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 3.3 m / total 5.7 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.
