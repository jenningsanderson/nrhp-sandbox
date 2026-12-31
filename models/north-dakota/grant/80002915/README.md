---
nrhp_ref: '80002915'
name: Carson Roller Mill
state: north-dakota
county: Grant
city: Carson
address: S side of Carson
gers_id: 2d152d13-587a-4da2-8929-d8729b999ef2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Missing stepped
  middle tier in massing and siding-stripe texture vs stamped-metal panel siding.
lon: -101.56414914
lat: 46.41837097
eave_height_m: 9.5
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002915.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002915.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002915
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Missing stepped
    middle tier in massing and siding-stripe texture vs stamped-metal panel siding.
  sculptor_agent: 75f6c361-7ce7-446f-bfd8-cbd82f137011
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3.5
  - 3
  - 4
sculpt: sculpt.py
anchor:
  lon: -101.56414914
  lat: 46.41837097
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000009a0f632d196459c08296091a8e35474040f273e8196459c08647d1b99135474014eef0321e6459c03f598c1590354740382630421d6459c059ad026b8b354740516e36b11b6459c0bea085048c3547403fd532631b6459c04e61a5828a354740ffd4d3a2196459c07dcb9c2e8b354740460e6cf0196459c0ee0a7db08c354740161406651a6459c01d6107848c35474081994a9a1a6459c06a9cf28d8d3547409a0f632d196459c08296091a8e354740
  bbox:
  - -101.5643432
  - 46.4182895
  - -101.5640367
  - 46.4185097
publishable: false
---

# 80002915 — Carson Roller Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Carson Roller Mill (1913, storage additions 1922), south side of Carson.
Evidence read/viewed: Section 7 + Photos PDF pp.1-6 (1979, SE/NW/SW views):
three-story wood frame, gabled + shed + hipped roofs; main rectangular
structure extended in long shed-roofed grain receiving area on south side and
basement engine room west end; hip-roofed storage additions east end 1922;
stamped sheet metal siding, composite asphalt shingles over wood; simple 1/1
double-hung windows lighting work areas; suspended structure second-story
north side for loading grain into railroad cars (spur north). Photos: tall
gabled main block stepped down to shed wings, small square windows upper
floors, large sliding door south shed, chimney. Interior equipment not modelled.
Match: score 38.1, 1.9m from point, 363.2m2, height 11.67m.
Anchor = ring vertex-mean. Frame u at 15deg (mill long axis), v NW;
railroad/north side at +v, grain shed at -v (south).

Chosen GERS `2d152d13-587a-4da2-8929-d8729b999ef2` v2, score 38.1, 1.9m from
NRHP point, 363.2m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: 1.9m from point, score 38.1, height 11.67m three-story mill.
Anchor = footprint ring vertex-mean (-101.56414914, 46.41837097), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.5m, total 12.4m. Main three-story block eave 9.5m/ridge 12.4m vs Overture height 11.67m; shed/hip wings lower, from 1979 photos. Footprint 363.2m2 diagonal complex; frame u at 15deg along mill axis, massing fitted inside footprint bbox.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (re-judge pending)

Addressing judge's largest discrepancy (invented regular window grid +
too-broad block): main block narrowed/raised to tall tower proportions
(8.5×9.2 m, eave 10.2 m/ridge 12.4 m) with shed/hip wings lowered; grid
deleted, replaced with sparse small 1/1 work-area windows per SE/NW/SW
photos; stamped-metal panel texture instead of ashlar; chimney moved to
south shed roof; suspended loader given opening + supports. Regression
check vs stage-3: complexity reduced, no new unevidenced features. Quality
verdict/front matter unchanged — independent re-judge pending.
