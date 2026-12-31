---
nrhp_ref: 89000450
name: Lower Warner Meetinghouse
state: new-hampshire
county: merrimack
city: Lower Warner
address: NH 103
gers_id: dd35d0e6-2c4d-4363-a6a5-8a1812971a0e
overture_version: 1
status: finished
lon: -71.7987704
lat: 43.27459416000001
eave_height_m: 5.6
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000450.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000450.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000450
sculpt: sculpt.py
anchor:
  lon: -71.7987704
  lat: 43.27459416000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000031b9ac1d20f351c0a0a4654925a34540d89e591220f351c0dc3818a023a34540bbd639611df351c02f6585c723a345409ea685811df351c00f0c207c28a34540ba6ea53220f351c0bcdfb25428a3454031b9ac1d20f351c0a0a4654925a34540
  bbox:
  - -71.7988402
  - 43.2745247
  - -71.7986682
  - 43.274673
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 2036db1e-91d2-4ca3-8af1-cdb243a89aed
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000450 — Lower Warner Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1844-45 Greek Revival frame meetinghouse, faces south to NH103, rectangular gable asphalt roof, white 4in clapboard, granite block base no cellar. South 3 bays: outer 20/20 sash split blinds, center deeply recessed paired doors, granite steps, pediment return cornice triangular louver, broad frieze, paneled cornerboards. East/west identical three near-full-height 20/20 sash. North plain, one gable window. Two-stage flush-board tower from gallery/front, rectangular louvers (not north), cavetto cornices; steeple lost 1893/94 so flat cap, NOT rebuilt. Two slender brick chimneys arched caps SE/SW roof corners. Photo1 south+east viewed.

## Match decision

Confident: score37.0 dist3.0m area210.2m2 13.3x15.9m, nearest with margin over 73.7m2 house candidate; size/orientation south front on NH103 converge. Chosen GERS `dd35d0e6-2c4d-4363-a6a5-8a1812971a0e` v1, score 37.0,
dist 3.0 m, area 210.2 m². Anchor = footprint ring
vertex-mean (-71.7987704, 43.27459416000001), never the NRHP point [-71.79864321799994, 43.27468586600003].

## Model / stages / palette / heights

Frame: u 13.34m east along south front at 2.2deg (u -5.34..8.0, centre 1.33), v 15.89m north depth, front v=-7.48.

1. Massing: footprint-rooted main block/roof/tower forms per nomination.
2. Openings/features: doors/windows/bays per Section 7 and photo.
3. Refinement: cornices/bands/chimneys/steps/porch/tower detail as documented;
   lettering not modelled.

Eave 5.6m/ridge 8.7m/tower total 12.6m from photo proportion vs 13.3m front; steeple absent since 1893/94. Gaps/inference flagged in match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 89000450 Lower Warner Meetinghouse
Judge agent: 139fbed8-256d-4b27-929e-574032580e0c
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Replace the disc in the pediment with a triangular louver and slim/recolor the black corner chimneys to slender brick; add side-elevation shutters.
footprintProblem: none
Section 7/photos: Greek Revival meetinghouse, south 3 bays with recessed paired doors and split blinds, east/west three near-full-height 20/20 sash, two-stage flush-board tower with rectangular louvers (none north), steeple lost 1893/94 so flat cap, two slender brick chimneys at SE/SW roof corners.
Model correctly omits the steeple (key silhouette call), keeps tower stages/louver placement, tall side windows, frieze, granite base and white/dark palette.
Pediment louver is a disc approximation, chimneys are oversized black, side shutters missing.
Footprint size/orientation converge with south front on NH 103; identity confident.
