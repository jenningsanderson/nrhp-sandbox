---
nrhp_ref: 08000433
name: Hampton Masonic Lodge Building
state: arkansas
county: calhoun
city: Hampton
address: 115 S. 2nd St.
gers_id: 0b186a9f-6ca3-4b27-a37b-7d8e740680f4
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -92.4718545
lat: 33.53941258333334
eave_height_m: 7.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000433.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000433.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000433
sculpt: sculpt.py
anchor:
  lon: -92.4718545
  lat: 33.53941258333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000045fa48a5331e57c04d86e3f90cc540402db87aa9331e57c07df612190cc54040155c0762341e57c077f123230cc54040aa32e774341e57c01ae1ed4108c540403f3d111f331e57c0e429503008c54040c8db0022331e57c008beb38707c5404028bc5f60311e57c0c1c9367007c54040bd642d4f311e57c0cb7fed050bc540404c9242b4311e57c0ddbccc0b0bc540408720bd97311e57c098874cf910c54040991249f4321e57c0ce3eea0a11c54040c2a8ff07331e57c011ca56f20cc5404045fa48a5331e57c04d86e3f90cc54040
  bbox:
  - -92.4719517
  - 33.5392895
  - -92.4717596
  - 33.5395826
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000433 — Hampton Masonic Lodge Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

c.1920 two-story red-brick commercial/Masonic building, yellow/buff brick trim, stepped parapet, rear-sloping roof, one-story corrugated-metal rear addition; west front: north stair door, five-pane window, central glass entrance with transom/sidelights, plate glass, full-width flat awning on six wood posts, boarded transom band, soldier-brick row, second floor single+pair+pair+single 6/6 windows with silver corrugated awnings, diagonal buff-brick serrated bands below parapet; south/north second floors 2/2 windows + attic vents; east rear addition garage doors. Section 7 read, photos in Text PDF viewed (Photos PDF placeholder).

## Match decision

Chosen GERS `0b186a9f-6ca3-4b27-a37b-7d8e740680f4` v4, score 20.0, dist 20.0 m,
area 384.2 m², sources Microsoft ML Buildings.
score 20.0, dist 20.0m, area 384.2m2, margin 10.3; nearest footprint but MERGED row (17.8x32.4m, ML height 3.79m) including 1-story neighbours/rear addition; NRHP point 20m north of footprint. Modelled only the west-front two-story sub-block (u -9..5, v -11..2) + rear metal addition inside the merged outline. identity_held: sub-rectangle inferred from west facade segment/photo proportions.
Anchor = footprint ring vertex-mean (-92.4718545, 33.53941258333334), never the NRHP point
(-92.47179297499997, 33.53976225800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0°, v=u+90°), roof/tower massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/awnings/porch/chimneys/dormers/signage discs as documented; lettering not modelled (Stage 3).

Heights eave 7.6 m / total 8.3 m from nomination form and photo proportion.
Palette wall [0.52, 0.24, 0.18, 1], roof [0.35, 0.33, 0.32, 1], accent [0.78, 0.66, 0.42, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos in Text PDF were sufficient (Photos PDF is a placeholder image, not digitized photos).

## Judge reviews

# Judge — 08000433 Hampton Masonic Lodge Building (arkansas/calhoun)

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 text and photos from sculptor cache (cache-calhoun-pike / cache-grant; Photos PDF placeholder where noted in README), candidate.gltf rendered both isometric directions with pipeline/render_gltf_png.py (wall texture not rendered — materials judged from palette/texture spec in sculpt.py/README). Pass bar: mean>=3.5, none<3, footprint>=3. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: west front second-floor single+pair+pair+single 6/6 rhythm and storefront are not legible; only two upper windows read on the modelled front
footprintProblem: merged

Two-storey parapeted mass, flat awning on posts, rear one-storey addition and red/buff palette are right in kind, but the modelled sub-block inside the merged 384 m2 row footprint is nearly square and its west facade is under-fenestrated versus the photo (six upper windows with silver awnings, plate glass, central entrance, boarded transom). Serrated buff bands are token lines. Identity remains held: sub-rectangle inferred, NRHP point 20 m north.

Regression/detail: window regularity fails on the front (sparse/irregular vs documented paired rhythm); awning posts and parapet silhouette present, signage/lettering absent (acceptable), no dormers/chimneys documented or added.
