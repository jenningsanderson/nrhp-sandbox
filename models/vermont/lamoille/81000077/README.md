---
nrhp_ref: '81000077'
name: Cambridge Meetinghouse
state: vermont
county: Lamoille
city: Jeffersonville
address: Church St.
gers_id: 6f10d52d-87af-4d64-a131-1b36a842c8a4
status: finished
held_reason: null
footprint_problem: footprint includes 1901 rear stage shed (north) and SE ell in one L polygon; main 1826
  block identified and modelled full height, shed/ell lower
lon: -72.83133113333334
lat: 44.64355415
eave_height_m: 8.6
total_height_m: 19.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000077
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3.5
  sculptor_agent: d8f7649a-4013-4588-ab68-ec61acbb9cee
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  held_reason: null
sculpt: sculpt.py
anchor:
  lon: -72.83133113333334
  lat: 44.64355415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000057091687333552c00bc4fc265e5246401bda5b25333552c05b62c0ed64524640bb3b7ce3353552c02b3a483e6552464008bf1e5d363552c0837060cd5c5246401517ec2b343552c054909f8d5c52464003c30314343552c017fcec365e52464057091687333552c00bc4fc265e524640
  bbox:
  - -72.8314431
  - 44.6434495
  - -72.8312467
  - 44.6437147
publishable: true
---

# 81000077 — Cambridge Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Text Section 7 read; Photos viewed; cache-lamoille)

- 1826 Federal brick meetinghouse, gabled front, central entrance, projecting central pavilion with pediment+fan louvre, slate roof, molded box cornice (Sec.7)
- Brick belltower, large rectangular louvres all four sides, molded cornice, octagonal domed cupola (photo 1 front/east viewed)
- Panelled double doors, pilaster+entablature surround; 20/15 first-story and 9/6 second-story sash; several front windows bricked in; east side door with transom, west doors + iron fire escape
- 1901 Colonial Revival shed-like rear stage projection + small ell with corniced parapet

## Match decision

Chosen 6f10d52d score44.3 dist20.7m name-sim 1.00 'Cambridge Meetinghouse'; nearer 3c09a377 (18.1m, Smugglers Notch Inn) explicitly rejected by name/size, aceb3c7a shed rejected. Anchor = footprint ring vertex-mean (-72.83133113333334, 44.64355415), never the
NRHP point (-72.83101378099997, 44.64346328500005). Footprint problem: footprint includes 1901 rear stage shed (north) and SE ell in one L polygon; main 1826 block identified and modelled full height, shed/ell lower.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 8.6m, ridge 12.0m, tower to 15.5m, cupola/dome 19.6m from photo proportions; Overture height 10.3m between eave and ridge.
Gaps/inference: Lettering 'Town Meeting Playhouse' not modelled as text; bricked front windows as plain panels; fire escape simplified.
