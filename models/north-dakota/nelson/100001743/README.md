---
nrhp_ref: '100001743'
name: Episcopal Church of the Good Shepard-Lakota
state: north-dakota
county: Nelson
city: Lakota
address: 216 D Ave. W.
gers_id: e23ee03f-6810-416f-a0fb-dd710e7d7e29
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Flared belfry, Celtic
  cross and green trim now read, but lancet/rose/triptych windows are sparse triangles and red shingle
  extends over the whole roof vs documented gable ends; assumptive identity.
lon: -98.346282825
lat: 48.0438694
eave_height_m: 2.44
total_height_m: 13.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001743.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001743.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001743
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Flared belfry,
    Celtic cross and green trim now read, but lancet/rose/triptych windows are sparse triangles and red
    shingle extends over the whole roof vs documented gable ends; assumptive identity.
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3
  - 3
sculpt: sculpt.py
anchor:
  lon: -98.346282825
  lat: 48.0438694
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003faa61bf279658c0a3edf3739e054840f6ee8ff72a9658c002dc87179f0548402beb483f2b9658c0eb5d72929c0548403f068607289658c08c6fdeee9b0548403faa61bf279658c0a3edf3739e054840
  bbox:
  - -98.3463896
  - 48.0438212
  - -98.346176
  - 48.0439176
publishable: false
---

# 100001743 — Episcopal Church of the Good Shepard-Lakota

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

1885 granite fieldstone Victorian Gothic; interior 22x36ft; 8ft stone walls to eaves; steep 16:12 cedar-shingle gable, red shingle gable ends, green trim/doors; south stone-buttressed belltower 38ft + 7ft Celtic cross, open belfry, flared steep hipped roof, quatrefoil windows; south Gothic entry under projecting gable; SE vestry porch lower sloped roof; six small lancet stained-glass windows (three north, recessed south); west 8ft rose/Tudor window; east triptych pointed-arch stained glass in red gable; white crosses at gable peaks; approached from south. Photos PDF not digitized; Text PDF digitized and contains photos, read/viewed 2026-12-30. Mapillary panorama search 300m: none.

Chosen GERS `e23ee03f-6810-416f-a0fb-dd710e7d7e29` v1, score None, dist Nonem,
area 127.0m2, sources ['OpenStreetMap']. Identity: held reassignment: nomination coordinates + 14.8x8.6m footprint; NRHP point-in-library rejected with evidence.
Status: held — held: reassignment: NRHP GIS point falls in Lakota City Library footprint 94e3c3a3 (rejected, that is Tofthagen Library); chosen footprint at nomination coordinates 48.04389,-98.34639, size/proportions converge, identity assumptive.
Anchor = footprint ring vertex-mean (-98.346282825, 48.0438694), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 2.44m, total 13.7m. Eave 2.44m = 8ft stone walls (nomination); total 13.7m = 38ft tower + 7ft Celtic cross.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, addressing judge largest discrepancy; candidate hash-identical to `rounds/stage-5.gltf`, rendered vs nomination Text photos): belltower rebuilt — stone shaft to 7.8m, open belfry with corner posts, arched openings all faces and bell, bracketed plate, flared skirt + steep hipped roof to the documented 38ft tower top, enlarged 7ft Celtic cross with ring; red-painted cedar shingle palette for gable ends/roof (4-material compromise), green eave trim, hammerhead trusses, projecting entry gable, quatrefoil tower windows, larger lancets, 8ft rose window and taller east triptych in the red gable. Regression check: regular lancet rhythm kept, no openings removed. Awaiting independent re-judge; stage-4 scores/verdict unchanged in JUDGE.md.
