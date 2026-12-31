---
nrhp_ref: '85002155'
name: Kelly's Hotel
state: idaho
county: gooding
city: Gooding
address: 112 Main
gers_id: 39d25079-047b-4200-91bb-672edf6dc5a2
overture_version: 4
status: finished
held_reason: null
lon: -114.71262165
lat: 42.944588675
eave_height_m: 6.5
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002155
sculpt: sculpt.py
anchor:
  lon: -114.71262165
  lat: 42.944588675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a90c88b59dad5cc0ac79e981ea784540fdf3d9a69dad5cc0cc0061f1e57845404c89247a99ad5cc09072e60de6784540f9a1d28899ad5cc005ab459fea784540a90c88b59dad5cc0ac79e981ea784540
  bbox:
  - -114.7127508
  - 42.9445173
  - -114.7124925
  - 42.9446601
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002155 — Kelly's Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: assumptive/merged match flagged; awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

c.1907-08 two-story hotel of frame/brick sections, square plan: left two-bay brick section (common bond, flat roof, denticulated cornice, segmental arches), centre three-bay frame section (shiplap, gabled roof, false front, two-story frame porch c.1981 approximating original), right one-third one-story frame section; 2/1 double-hung sash, transomed front doors. Photo viewed from southwest.

## Match decision

Chosen 040b6242 v2 score21.8 dist18.2m area792.4m2, nearest <=25m assumptive flagged; outline is merged block larger than hotel, modelled at photo scale inside it, placement approximate. Rejected 27ce158c (782m2 north block), 3c927273 (198m2 fragment), 3d68181d.
Anchor = footprint ring vertex-mean (-114.710690025, 42.944023200000004), never the NRHP point
(-114.71248348799998, 42.944604662000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.0x17.0 m block on footprint axes
   (u at 90°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.5 m / total 7.9 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.82, 0.78, 0.7, 1], roof [0.4, 0.36, 0.32, 1], accent [0.55, 0.3, 0.24, 1], texture clapboard.
Gaps: Merged footprint; section widths from photo proportion, brick/frame left-right as viewed from SW. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix + re-root (2026-12-30)
Match-bug correction: re-rooted to corrected top candidate 39d25079 v4
(score 39.1, dist 0.9m, area 319.9m2); 20.8x15.4m outline fits square-plan
hotel, model rescaled W15.4/D20.8. Two-bay brick section walls now brick
(accent) with dark segmental-arch windows and flat roof slab in roof material;
frame centre/one-story sections stay light clapboard — brick-vs-frame identity
restored. Cap remains: section split from photo proportion; outline is a
plain rectangle, section depths not outline-verified.

## Judge reviews

# Independent judge — 85002155

Independent critical judge (did not sculpt this model). Compared candidate render
(pipeline/render_gltf_png.py) and sculpt.py geometry/materials against nomination
Section 7 text and Photos PDF sheet in the tranche1-0 evidence cache, and the
match record in idaho-matches.json. Note: the renderer's painter ordering and
default wall colour obscure some openings; materials scored from sculpt.py
WALL/ROOF/ACCENT/TEXTURE constants, openings from geometry calls.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/4/2/2 = 2.80
Verdict: HELD
Largest discrepancy: 792.4m2 merged block is ~2.6x the 18x17m hotel modelled inside it; placement approximate and section left-right order depends on SW photo reading.
footprintProblem: merged

Three-section massing, false front/gable, two-story porch with rail and one-story section are present, but the two-bay brick section's walls are modelled in light clapboard (red-brown only as a roof/parapet slab), so brick-vs-frame identity is lost.

## Independent re-judge — stage-5 (2026-12-30)

Independent judge (did not sculpt/fix). Rendered stage-3 vs stage-5
(pipeline/render_gltf_png.py; painter ordering obscures some openings, so
geometry/materials also read from sculpt.py) and compared against Section 7
text + Photos sheet in cache-tranche1-0 and corrected idaho-matches.json.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.
Regression check: brick two-bay section now brick-walled with segmental arches vs light frame centre/one-story sections, two-story porch/false front/gable silhouette matches SW photo, front sash regular; chimney and side pairs are the only weakly evidenced additions.
Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: All three sections modelled full 20.8m depth though text says square plan and section depths are not outline-verified; side window pairs inferred.
footprintProblem: none — 20.8x15.4m/319.9m2 outline at 0.9m, score 39.1, verifies placement/frontage; plain rectangle does not verify section split
