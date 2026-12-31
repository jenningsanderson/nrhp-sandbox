---
nrhp_ref: '80002910'
name: Divide County Courthouse
state: north-dakota
county: Divide
city: Crosby
address: In Crosby
gers_id: 602a8310-d6b6-4ec6-917e-5245ef4d596a
status: finished
held_reason: null
lon: -103.2945223681818
lat: 48.915463154545456
eave_height_m: 11.0
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002910.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002910.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002910
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4
  held_reason: null
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -103.2945223681818
  lat: 48.915463154545456
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000160000009ee4b3e1d5d259c0bec6890a307548407a1c06f3d7d259c0b779e3a43075484050864fdfd7d259c046be011c317548404f667220dad259c0222a9ec431754840435c9434dad259c0ff25a94c317548405a50734ddcd259c0b71787e931754840302dea93dcd259c02f68c64730754840838769dfdcd259c04cdd955d307548408f49905bddd259c06c8ce77d2d7548403cef1010ddd259c04e1718682d7548404d710b4cddd259c0370994032c754840377d2c33dbd259c07f17b6662b7548409ccf6f4edbd259c0de67a6c52a7548409c5fde2ddad259c026d2ec702a754840d28fe10cd9d259c002fc091d2a7548406d3d9ef1d8d259c0386bf0be2a75484092054ce0d6d259c03eb896242a754840b623e6a3d6d259c055c61a892b75484009c61c5fd6d259c0f68fcf752b754840fe03f6e2d5d259c04221a7542e75484075c12a28d6d259c03617c9682e7548409ee4b3e1d5d259c0bec6890a30754840
  bbox:
  - -103.2947606
  - 48.9153477
  - -103.2943043
  - 48.9155857
publishable: true
---

# 80002910 — Divide County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Divide County Courthouse (1917), Crosby. Section 7 (Buechner & Orth thematic) + Photos 28-29 viewed: red brick, white limestone water table/pilaster caps/sills/lintels, front (south) dentiled pediment+frieze on single Composite columns + flanking brick pilasters, tall octagonal dome tower, round aperture each cardinal point (clock facing Main St), 4/4 windows other faces, dome bull's-eye windows, paneled vaulting, ball finial; 3-story block, raised basement, regular tall windows, hipped/flat roof behind cornice.
Match: score 35.1 with margin, 4.9m; footprint 33x26m courthouse block (jail/residence NE separate, not modelled).
Chosen GERS `602a8310-d6b6-4ec6-917e-5245ef4d596a` v1, score 35.1, 4.9m from
NRHP point, 669.7m2, sources ['OpenStreetMap'].
Anchor = footprint ring vertex-mean (-103.2945223681818, 48.915463154545456), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.0m, total 19.5m. Eave 11m/dome top 19.5m from photos (3 stories + tall tower).
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Red brick/white limestone contrast made explicit; clock/round apertures added at all four cardinal points of the octagonal drum with drum rings, dome bull's-eye windows, triangular dentiled pediment with frieze, Composite columns and flanking brick pilasters strengthened. Fix folded into clean no-arg `sculpt.py` (large planes panelized and documented wall colour set as baseColorFactor over near-white texture so renders show it, not renderer tan; dark glazing); `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `~/.local/bin/uv run python sculpt.py` exit 0 and rendered vs nomination photos/text and stage-3 from both viewpoints (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
