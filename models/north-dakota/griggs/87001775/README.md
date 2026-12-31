---
nrhp_ref: '87001775'
name: Northern Lights Masonic Lodge
state: north-dakota
county: Griggs
city: Cooperstown
address: Ninth St.
gers_id: 0bf7e449-d85f-43ab-bc33-a000e777d97e
status: finished
held_reason: null
lon: -98.12346565
lat: 47.443290149999996
eave_height_m: 10.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001775.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001775.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001775
  photos_digitized: true
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -98.12346565
  lat: 47.443290149999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fc2e1114e48758c038dca227c0b84740ee26f8a6e98758c0501e7123c0b84740fa47dfa4e98758c05907f64ebbb847400850f811e48758c041c52753bbb84740fc2e1114e48758c038dca227c0b84740
  bbox:
  - -98.123636
  - 47.4432162
  - -98.1232953
  - 47.4433641
publishable: true
---

# 87001775 — Northern Lights Masonic Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Northern Lights Masonic Lodge (1916 Craftsman), Ninth St, Cooperstown.
Section 7 + Photo 1 viewed: rectangular 55ft N-S x 87ft E-W, steel frame, Hebron
chocolate brick, Bedford limestone trim, flat roof not visible, parapet; three
parts raised basement (recessed brick every sixth course banding), main two
floors, parapet, stone horizontal courses between; 12/12 and 6/6 fenestration,
bricked implied openings preserving front rhythm; 8x12ft entry vestibule projects
front west facade, double metal doors colored glass; south wall windows second
floor only (blue room), north rooms club/billiard. Photo: stepped parapet centre,
paired windows with shutters, entry porch left of centre.

Chosen GERS `0bf7e449-d85f-43ab-bc33-a000e777d97e` v2, score 90.0, 0.0m from
NRHP point, 420.2m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint 420m2, plan 25.7x16.3m vs nomination 87x55ft, front W on 9th St.
Anchor = footprint ring vertex-mean (-98.12346565, 47.443290149999996), never the NRHP point.
Status: finished pending judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.2m, total 11.0m. Raised basement+2 floors parapet 10.2m/stepped centre 11.0m from photo; Overture height 7.46m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 (judge HELD fix, 2026-12-30)

Hebron chocolate-brick colour + wall factor, 3-step centre parapet with limestone coping, taller projecting vestibule with stone surround/cap, shuttered paired front windows, bricked implied centre openings, thicker limestone courses, basement banding lines (S 2nd-floor-only kept).

`rounds/stage-5.gltf` saved; clean `sculpt.py` (no stage argument) builds it as
`candidate.gltf` (hash-identical, verified rc=0 via `~/.local/bin/uv run`).
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos/text; window regularity and silhouette details regression-checked.
Awaiting independent re-judge; HELD scores in `JUDGE.md` unchanged.
