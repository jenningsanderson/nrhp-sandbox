---
nrhp_ref: '100004541'
name: Wabek Consolidated School
state: north-dakota
county: Mountrail
city: Plaza
address: 3825 64th Ave. NW
gers_id: 3f0c5c8a-e87f-4f22-9518-dda7cedb38f5
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Weathered-grey siding
  and belfry improved, but twin front-gabled schoolhouses/cricket roof still merge and N/S 3-2-3 windows
  are sparse/irregular in render; assumptive identity.
lon: -101.95829189285713
lat: 47.96687999285714
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004541.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004541.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004541
  photos_digitized: false
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Weathered-grey
    siding and belfry improved, but twin front-gabled schoolhouses/cricket roof still merge and N/S 3-2-3
    windows are sparse/irregular in render; assumptive identity.
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -101.95829189285713
  lat: 47.96687999285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000b72f568a537d59c019f90670c4fb474022e3ace3537d59c0ef79596ec4fb4740b7a283e4537d59c0950046e1c4fb4740fe1afff4557d59c030c50bd8c4fb47409efbbcf3557d59c08a3e1f65c4fb474015e7035d567d59c060bf7163c4fb4740b0abc953567d59c0a3d414b7c0fb474039c082ea557d59c0cd53c2b8c0fb4740daa040e9557d59c09812ee3ac0fb47405e8830d9537d59c0fd4d2844c0fb4740e72620dc537d59c07336d373c1fb47407c73c982537d59c09db58075c1fb4740b2892716537d59c0973ac8ebc1fb47402f07301b537d59c072721afdc3fb4740b72f568a537d59c019f90670c4fb4740
  bbox:
  - -101.9583962
  - 47.9668039
  - -101.9581962
  - 47.9669458
publishable: false
---

# 100004541 — Wabek Consolidated School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized (Photos PDF not digitized; Text PDF figures used).

## Evidence + match decision

Wabek Consolidated School (1917), 3825 64th Ave NW, Plaza. Section 7 + Text-PDF
photos viewed: ~2000sqft one-story frame, two front-gabled one-room schoolhouses
side by side ~8ft apart on poured concrete basement, connected, large cricket/
saddle roof diverting N/S, short square belfry with pyramidal wood-shingle roof
+ flag pole; wood lap siding 6in, corner trim, frieze/rake boards; N/S eight
large double-hung windows 3-2-3 pattern; E front half-hip entry addition two
doors (south main, north janitor) three windows; W half-hip bathroom additions
paired windows + centre library shed, fixed window above; two brick chimneys at
west peak of N/S sections; weathered grey, boarded windows in photos.

Chosen GERS `3f0c5c8a-e87f-4f22-9518-dda7cedb38f5` v1, score 24.1, 15.9m from
NRHP point, 203.5m2, sources ['OpenStreetMap']. Identity: assumptive nearest: 204m2 footprint W of point, twin front-gabled schoolhouses + E entry shed + W bathroom/library additions match nomination; Lutheran Church footprint E across 64th Ave rejected.
Anchor = footprint ring vertex-mean (-101.95829189285713, 47.96687999285714), never the NRHP point.
Status: held pending judge; held: identity assumptive: nearest footprint 15.9m edge / score 24.1, centroid 24m W of NRHP point; shape (twin gables, E entry, W additions) and church across road E support it, no alternative.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.6m, total 8.6m. One story eave 4.6m/gable 7.4m/belfry 8.6m from 2019 photos in Text PDF. Photos PDF not digitized.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 (judge HELD fix, 2026-12-30)

weathered-grey siding + wall factor, true cricket valley between twin gables, full N/S eight-window 3-2-3 (some boarded), enlarged belfry with arch openings + pyramidal roof/flagpole, E entry windows.

`rounds/stage-5.gltf` saved; clean `sculpt.py` (no stage argument) builds it as
`candidate.gltf` (hash-identical, verified rc=0 via `~/.local/bin/uv run`).
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos/text; window regularity and silhouette details regression-checked.
Awaiting independent re-judge; HELD scores in `JUDGE.md` unchanged.
