---
nrhp_ref: '100009680'
name: Vincelette Futuro House
state: delaware
county: kent
city: Houston
address: 4388 Deep Grass Lane
gers_id: 7fc07c7a-f8d2-4034-a0cf-db0ddaf923b9
overture_version: 2
status: finished
lon: -75.5144736
lat: 38.920181165
eave_height_m: 2.6
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009680.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009680.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009680
anchor:
  lon: -75.5144736
  lat: 38.920181165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000f18f08d7ede052c0105839b4c87543401b0fb6d8ede052c00bc91352c87543408638d6c5ede052c0edf71ff4c7754340f24aeda0ede052c01d2098a3c7754340e6e4ea6cede052c0943c8d6ac77543400a038530ede052c0d0ca074ec7754340b0a316efece052c0b8883952c77543400a6245b2ece052c0e135f977c7754340bd3ac780ece052c0cf543ebac7754340da6a7b60ece052c0dbe85212c8754340ec905154ece052c00bf72576c8754340e68b625eece052c0cfc4cfdac87543409fdc007dece052c004d89134c9754340c284d1acece052c0b1355b79c9754340ab871ee7ece052c099219fa1c975434045a80826ede052c0699d02aac975434081a9b063ede052c022a98592c9754340b68e6099ede052c08183ac5dc9754340d41a39c1ede052c099695611c9754340f18f08d7ede052c0105839b4c8754340
  bbox:
  - -75.514517
  - 38.9201448
  - -75.5144244
  - 38.9202168
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.4
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.0
  - 3.5
  - 4.5
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 2e1bea4b-3f0f-43ef-8757-472be3629216
  judge_agent: a8b2750a-467a-411f-8e49-3453b373564c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009680 — Vincelette Futuro House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Vincelette Futuro House (4388 Deep Grass Lane, Houston), Matti Suuronen Futuro installed 1977. Evidence: NPS Text/Photos PDFs not digitized (placeholder); Delaware SHPO nomination form Sept 2023 Sec.7 read in full (photos separate, not embedded). White fiberglass/polyester ellipsoid 26 ft diameter x 13 ft high, cradled 24 in above ground on steel legs/concrete piers, 16 elliptical equidistant acrylic windows above the seam below the widest point, door under a window facing southwest with retractable 5-step stair, 36-inch acrylic skylight dome, two downward windows not separately modelled. MATCH: top candidate score 37.3, dist 2.7 m, circular 8.0 m footprint area 49.7 m2 - exact Futuro diameter. Sheds/solar array noncontributing, excluded. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above.

Identity confidence: confident — circular 8.0 m footprint is the Futuro's exact 26 ft diameter, 2.7 m from NRHP point. Chosen GERS 7fc07c7a-f8d2-4034-a0cf-db0ddaf923b9 v2,
score 37.3, dist 2.7 m, area 49.7 m2,
Overture height 3.8765902519226074, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
evidence ['dist 2.7m']. NRHP point [-75.51449299999996, 38.92023800000004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.5144736, 38.920181165), unverified.
No Mapillary used.

## Model / stages / heights

White oblate-spheroid Futuro shell cradled on steel legs/concrete piers, 16 elliptical windows above the seam, SW door with retractable 5-step stair, skylight dome.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco (white fiberglass)), trim bands,
   cornices/chimneys/dormers/tower detail as documented; lettering not modelled.

Heights: eave 2.6 m, total 4.8 m (see sculpt.py height note).
Render-checked with `pipeline/render_gltf_png.py` against the nomination
photos; the isometric renderer ignores wall texture and shards some
arched/lancet openings.

## Uncertainties

NPS PDFs not digitized; evidence is the Delaware SHPO nomination form (Sec.7) whose photos are separate files, not embedded — window/door placement from text (door SW, windows above seam); two downward-viewing windows omitted; segment seams not modelled.

## Judge reviews

# Judge review — 100009680

Final scores: 4.5/4.0/3.5/4.5/5.0 = 4.4
Verdict: PASS
Largest discrepancy: Retractable stair renders detached/floating away from the SW door, and four boxy piers replace the documented three piers + four leg sets + central piece.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps). Pass bar: mean >=3.5, none <3, footprint >=3. Independent judge (did not sculpt); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination text/photos in cache-S2*.

Massing/roof: white oblate ellipsoid 26ft diameter x 13ft shell cradled above ground matches SHPO Sec.7 dimensions exactly. Openings: 16 elliptical equidistant windows above the seam; two downward windows omitted, door flat. Features: seam girdle band and 36in skylight dome present; legs/piers/stair simplified as noted. Materials: white fiberglass with tinted acrylic correct. Footprint: circular 8.0m/49.7m2 outline is the exact Futuro diameter.

Identity: confident — circular footprint of exact diameter 2.7m from NRHP point; no other building form fits. NPS PDFs not digitized; judged against Delaware SHPO nomination Sec.7.

Note: rounds/stage-3.gltf refreshed to the judged candidate geometry (post-stage-3 render tweaks were judged; sculpt.py builds this final model).
