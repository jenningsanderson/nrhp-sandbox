---
nrhp_ref: '90000619'
name: Moose Entrance Kiosk
state: wyoming
county: Teton
city: Moose
address: Teton Park Rd.
gers_id: 1effce28-35ef-4ee5-b6d4-1421ae6d5e49
status: finished
held_reason: null
footprint_problem: none
lon: -110.721402025
lat: 43.660341825
eave_height_m: 2.6
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000619.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000619.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000619
sculpt: sculpt.py
anchor:
  lon: -110.721402025
  lat: 43.660341825
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (wyoming-matches.json)
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000500000090f5d4ea2bae5bc0b566d07586d44540f6bde1992bae5bc02137685485d44540a90c2dfc2aae5bc0fd46e0b485d4454079e4b44c2bae5bc0d337c4d386d4454090f5d4ea2bae5bc0b566d07586d44540
  bbox:
  - -110.7214305
  - 43.6603189
  - -110.7213736
  - 43.6603646
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 90000619 - Moose Entrance Kiosk

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256 `111fff8b753200bfae9122f971e7c9af9141a7f24f347e37280ac7deb512f39b`). Rendered with `pipeline/manual/render_fit.py` (`render.png`) from the nomination-photo viewpoint and visually compared. No generic generator, no photo textures, no Mapillary, never Overpass. NPS Text+Photos fetched cache-first sequentially with pauses (all 200, no 429) into the shared Wyoming NPS cache; Section 7 read, photos viewed. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence

Section 7: small one-storey log kiosk, steeply pitched gable roof, very high window-to-wall ratio, brown stained log walls, green wood shingles, rough millwaste trim, board-and-batten doors, concrete foundation; built 1934-1939 to NPS standard plans, moved early 1960s to the NE edge of the scenic highway NW of HQ, near two modern kiosks in the roadway; no contributing outbuildings. Photo KIK-1 (front 3/4 looking NW): gable front with sign board and two tall multi-pane windows, side with three tall windows, stone chimney on the ridge toward the rear, stop sign/road in front.

## Match decision / footprintProblem

Top candidate `1effce28-35ef-4ee5-b6d4-1421ae6d5e49` 'Moose Entrance Station' v1 (OSM, 13.6 m2, 4.1x3.3 m) is 267.5 m from the NRHP point in `wyoming-matches.json` -- scrutinized, not forced: its centroid (-110.721402, 43.660342) matches the published coordinates 43.660347,-110.721411 essentially exactly, so the match-file NRHP point is the erroneous locator, not the footprint. The two narrow 4.7x1.9 m 'Kiosk West'/'Kiosk East' candidates are the two modern roadway kiosks Section 7 places beside the historic kiosk; 'Entrance Office' (55.0 m2, 9.7x5.6 m) is far too large. Identity firm by name, size, published coordinates and elimination. footprintProblem: `none` (single allowed value). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: log box on concrete plinth, steep gable ridge along the 4.1 m axis, stone chimney. 2 Openings/features: two tall front windows, three tall windows per side, board-and-batten rear door, gable sign board. 3 Materials: log courses, corner notching, eave/millwaste trim, sign face. Render (SE, front+side, matching KIK-1) viewed: steep green-shingled gable, sign, tall glazing and chimney read against the photo.

## Palette / heights

Brown stained log walls (clapboard texture for log courses), green wood-shingle roof per Section 7, dark glazing, pale trim/sign. Eave 2.6 m, ridge 4.7 m, chimney 5.5 m -- photo proportion on the footprint; no documented dimensions.

## Gaps / unmodelled complex members

Sign lettering/portrait abstracted (panel + dark face); rear elevation undocumented (door placement inferred); interior unmodelled. Single-building listing; modern kiosks/office not modelled (non-contributing neighbours).

## Judge reviews

# Judge review — 90000619 Moose Entrance Kiosk (stage 3)

Independent judge (did not sculpt this model). Render compared against
nomination photo KIK-1 and Section 7 in the shared Wyoming NPS cache;
README/sculpt.py read. Verified `candidate.gltf` == `rounds/stage-3.gltf`
(sha256 `111fff8b753200bfae9122f971e7c9af9141a7f24f347e37280ac7deb512f39b`).

Scores: massing/roof 4.0, openings/bays 4.0, features 3.0,
materials/color 3.0, footprint fit 4.5 (mean 3.70)

Verdict: **PASS** (bar: mean ≥3.5, no category <3, footprint ≥3; ship
everything with quality noted either way).

Footprint scrutiny (267.5 m from the match-file NRHP point): accepted,
`footprint_problem: none` stands. The NRHP point is an arbitrary/
unspecified locator, while the candidate `1effce28-35ef-4ee5-b6d4-1421ae6d5e49`
"Moose Entrance Station" (13.6 m², 4.1×3.3 m) sits ~0.9 m from the
published coordinates 43.660347,-110.721411 cited in the README, and the
candidate cluster corroborates Section 7 independently: the two narrow
"Kiosk West"/"Kiosk East" footprints (the modern roadway kiosks) lie just
southwest of it, with the too-large "Entrance Office" to the north — the
historic kiosk northeast of the roadway kiosks, as described. Name, size,
published coordinates and elimination converge; the 267 m is the locator's
error, not a wrong building. Anchor remains the footprint ring
vertex-mean, unverified.

What reads well: steep gable on the long axis, tall front pair + three
tall side windows giving the documented very high window-to-wall ratio,
ridge chimney toward the rear, brown log walls with green wood-shingle
roof per Section 7, concrete plinth.

Largest fixes (next round, in order):
1. Gable sign is an oversized blank black billboard spanning most of the
   front gable; KIK-1 shows a much smaller portrait-and-text sign board.
   Shrink it and lighten/segment the face so it reads as a sign, not a
   window.
2. Pale stacked corner blocks and pale horizontal log-course bands are
   far too light and regular — photo corners are dark protruding log ends
   and the walls read as dark logs. Darken trim toward the wall color;
   keep notching subtle.
3. Chimney is chunky and pale versus the slimmer stone stack in KIK-1;
   slim and darken it. Rear door placement remains inferred (undocumented
   elevation) — keep flagged.
