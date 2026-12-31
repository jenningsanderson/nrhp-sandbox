---
nrhp_ref: '89001000'
name: Hagerman State Bank, Limited
state: idaho
county: gooding
city: Hagerman
address: 100 S. State St.
gers_id: 53e25c80-7531-4374-81cd-ed50cf8536ed
overture_version: 2
status: finished
held_reason: null
lon: -114.898880783
lat: 42.816271183
eave_height_m: 5.1
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001000.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001000.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001000
sculpt: sculpt.py
anchor:
  lon: -114.898880783
  lat: 42.816271183
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000090847d3b89b95cc0ca28e0e874684540577bd80b85b95cc0e26aaee474684540a45d3b0785b95cc024ab6c697f68454073fedc8687b95cc04e2a1a6b7f6845403e5e488787b95cc0132c0e677e684540de66e03689b95cc03cabbb687e68454090847d3b89b95cc0ca28e0e874684540
  bbox:
  - -114.899001
  - 42.8160673
  - -114.8987444
  - 42.8163885
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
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

# 89001000 — Hagerman State Bank, Limited

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-4.gltf` (= candidate, re-root fix).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

Romanesque Revival one-story brick bank, corner lot, recessed covered entrance in NE corner, stretcher bond with light-grey brick highlighting arched openings and impost/sill string courses, hipped roof (orig. wood shingles, brick chimney at ridge), 3ft parapet-like corner towers, north elevation two large round-arched openings (10x8ft window with semicircular panel; 8x12ft porch arch), east porch arch 8x14ft, diagonal door wall, four 6x8ft arched windows on east, plain south/west walls later covered by additions. Photos viewed NE and porch detail.

## Match decision

Chosen top candidate 53e25c80 (711.2 m2, 10.0 m): corner-lot merged envelope at State/Main with NE corner, matching recessed NE entrance, north two-arch elevation and long east elevation; historic bank modelled at evidence size 14.5x21.0 m in the north/east portion, south/west additions envelope left empty. Rejected 7f63ce1b (203.1 m2, 19.1 m, across State St) and 7b9d092f (424.1 m2, 30.4 m). Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `53e25c80-7531-4374-81cd-ed50cf8536ed` v2, score 30.0, dist 10.0 m, area 711.2 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.898880783, 42.816271183), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.5x21.0 m block on footprint axes (u at 0°, front at +v, centre offset OU=3.9 OV=2.5 in envelope), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.1 m / total 7.1 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.62, 0.42, 0.32, 1], roof [0.42, 0.36, 0.3, 1], accent [0.78, 0.74, 0.66, 1], texture brick.
Gaps: Addition extent inside outline approximate; tower caps simplified. Mapillary not used — NPS text/photos were sufficient.

## Fix note

Stage-6 fix (2026-12-30): north face = +v (two arches), east face = +u (porch arch + four arched windows), recessed NE diagonal-door entrance; corner towers rebuilt as flush parapet piers rising 3 ft above eave with light-brick band and cap (not protruding eave cubes); hip roof lightened — small overhang, thin fascia/string course, long ridge with cap; impost/sill string courses on north/east only, plain dark arched sash; historic bank inset in merged corner envelope with low demoted south/west additions.
Rounds now include `rounds/stage-6.gltf` (= candidate).

## Judge reviews

# Independent judge — 89001000

Independent critical judge (did not sculpt this model). Compared candidate render
(pipeline/render_gltf_png.py) and sculpt.py geometry/materials against nomination
Section 7 text and Photos PDF sheet in the tranche1-0 evidence cache, and the
match record in idaho-matches.json. Note: the renderer's painter ordering and
default wall colour obscure some openings; materials scored from sculpt.py
WALL/ROOF/ACCENT/TEXTURE constants, openings from geometry calls.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Outline (300.5m2, score 38.1, 1.9m) includes later south/west additions; historic bank modelled in the north/east portion, so addition extent is approximate.
footprintProblem: merged

Hipped roof, corner towers, large round-arched north/east openings, diagonal corner door, string courses, ridge chimney and brick/light-brick palette match Romanesque Revival text and NE photos; east arched-window count is compressed.

## Re-judge after re-root (independent)

Rendered latest rounds/stage-4.gltf at 4 rotations vs nomination Section 7 and
photos in cache-tranche1-0. Materials from sculpt.py constants (wall is
texture-based in glTF); renderer outlines/painter order obscure some openings.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Corner towers render as protruding cubes at all four eave corners rather than 3 ft parapet-like towers, hipped roof reads as a heavy slab, and historic bank extent inside the merged corner-lot envelope (later south/west additions) is approximate.
footprintProblem: merged

Re-judged after re-root on latest rounds/stage-4.gltf vs cache-tranche1-0 text/photos: round-arched north/east openings, diagonal corner door, string courses, ridge chimney and brick/light-brick palette match Romanesque Revival text and NE photos.
Final scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Flush parapet-pier corner towers fix the prior eave cubes, but the hipped roof still reads heavy/dark over the walls and historic bank extent inside the merged corner-lot envelope (later south/west additions) is approximate.
footprintProblem: merged
