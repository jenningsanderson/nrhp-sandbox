---
nrhp_ref: 04000917
name: Pleasants County Courthouse
state: west-virginia
county: pleasants
city: St. Marys
address: 301 Court Ln.
gers_id: c12f7000-62d1-412b-b6ca-3991369df6cf
overture_version: 2
status: finished
held_reason: null
lon: -81.20444284999999
lat: 39.3887752
eave_height_m: 8.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000917.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000917.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000917
anchor:
  lon: -81.20444284999999
  lat: 39.3887752
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000dc0ab8a154d54c046b3b27dc8b14340c4d6c79e184d54c06d03d259c1b14340489341a4154d54c0abcbce47beb14340917c2590124d54c0837baf6bc5b143400dc0ab8a154d54c046b3b27dc8b14340
  bbox:
  - -81.2046277
  - 39.3886194
  - -81.204258
  - 39.388931
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000917 — Pleasants County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).
Render in `render.png`.

## Evidence

1924 Neo-Classical Revival courthouse, 301 Court Lane: two stories, flat roof, brick on sandstone foundation, full-height pedimented front (NW) portico on four tapering fluted Doric columns reached by wide sandstone steps, basement entrances flanking, five 1/1 sash each side of centred entrance and eleven above, brick string/toothed courses at parapet, plain metal parapet cap. Photo 1 viewed: portico left-centre, long brick facade, 3-bay side elevation, basement windows below watertable.

## Match decision

Top candidate score 115, point-in-footprint, Overture name exactly 'Pleasants County Courthouse', 544 m2 rectangle 29.1x18.8 m, margin 98 over next. Identity verified vs address/name; no merge (jail annex behind is a separate footprint, noncontributing, not modelled).
Anchor = footprint ring vertex-mean (-81.20444284999999, 39.3887752),
never the NRHP point [-81.20443765899995, 39.38874246900008]. Footprint 544.2 m2,
dist 0.0 m, score 115.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Pleasants County Courthouse'. Second candidate: 804367a3 score 17.3 area 278.0 name 'Pleasants County 9-1-1'.
Confidence: high. Footprint problem: none.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 10.6 m. Eave 8.6 m / total 10.6 m (portico pediment) from two stories + raised basement in Section 7 and photo proportion; Overture height 6.56 m is below the two-story eave and not used.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# JUDGE — 04000917 Pleasants County Courthouse

Independent judge (did not sculpt). Evidence: nomination Text Section 7 and Photo 1 in cache-wv3 (1924 Neo-Classical Revival, two stories, flat roof, brick on sandstone foundation, full-height pedimented NW portico on four tapering fluted Doric columns, wide sandstone steps, basement entrances flanking portico, three basement windows each side of steps, five 1/1 sash each side of centred entrance and eleven above, brick string/toothed courses and plain metal parapet cap); render.png (rear/side view, portico behind roof) and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Two-storey flat-roof rectangle and full-height pedimented portico correct; dark roof slab reads heavy and front parapet is absent behind the pediment. |
| Openings/bays | 3.5 | Five sash each side, eleven above, centred door, six basement windows and 3-bay sides follow Section 7; flanking basement entrances are missing and brick lintels/sills are absent. |
| Features | 3.5 | Four portico columns, entablature/pediment, watertable, string course and steps present; columns plain (no taper/fluting/capitals), entrance flat cornice on scrolled brackets missing, steps narrow for the portico width. |
| Materials/color | 3.5 | Red brick, pale portico trim and sandstone plinth in the right family; brick redder/darker than the light brick in Photo 1 and an invented mid-height trim band is added. |
| Footprint fit | 4.0 | Score-115 point-in-footprint, exact name, 544 m2; model extents trace the 29.2x18.8 m rectangle including portico projection, jail annex correctly excluded. |

Final scores: 3.5/3.5/3.5/3.5/4.0 = 3.60
Verdict: PASS
Largest discrepancy: The flanking basement-level entrances beside the portico are missing, so the raised-basement front elevation is incomplete despite the correct main bay rhythm.

Specific fix instructions:
- Add the two basement double-door entrances with sidelights/transom flanking the portico steps; widen the sandstone steps toward the full portico width.
- Add brick lintels/sills, the bracketed flat cornice over the main entrance, and column taper/capitals; remove or justify the invented mid-height band.
- Re-render from the NW front (Photo 1 viewpoint) — the current render shows the rear and hides the portico facade.
- Regression/detail pass: bay rhythm regular, no irregular-window regression; silhouette pediment/flat parapet correct, no spire/statue-type error. No prior judged round.

footprintProblem: none
