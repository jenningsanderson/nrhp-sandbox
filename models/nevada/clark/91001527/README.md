---
nrhp_ref: 91001527
name: Desert Valley Museum
state: nevada
county: clark
city: Mesquite
address: 31 W. Mesquite Blvd.
gers_id: d8fbed5a-9be8-4bc8-a39a-96d1e6c6ea80
overture_version: 2
status: finished
held_reason: null
lon: -114.068797425
lat: 36.80423245
eave_height_m: 3.5
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001527.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001527.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001527
anchor:
  lon: -114.068797425
  lat: 36.80423245
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000061dadc3d65845cc0aa25c22bee66424049980e4265845cc07d7ac784f3664240721184d066845cc095bc9580f36642408a5352cc66845cc0d85537cdf1664240d1e5722868845cc0ef9705c9f1664240d1e5722868845cc0f68887e6f0664240dc79878068845cc061c9b0e5f0664240f4bb557c68845cc045ea8722ee66424061dadc3d65845cc0aa25c22bee664240
  bbox:
  - -114.0688783
  - 36.8041423
  - -114.0686793
  - 36.8043066
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001527 — Desert Valley Museum

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge (HELD retained).

## Evidence

Desert Valley Museum / Mesquite Museum-Library (1941 NYA). NPS Text Section 7 + Photos 1-2 viewed: one-story L-shaped 53x53 ft, concrete foundation, 16-inch rubble stone walls, flat parapet capped concrete, pine-pole roof with poles projecting ~6 in (vigas), asymmetrical five-bay facade with east/west entrances + windows between + third window east, 6/1 double-hung sash, concrete lintels/transoms, entrances west/south inside L, protruding fireplace/chimney east wall rising ~2 ft above roof, drainage spouts. Brick garage NW not modelled.

## Match decision

ACCEPT top: score 52.9, 2.4 m, named Virgin Valley Heritage Museum, 261.8 m2, margin 29.5; 18.1x17.7 m converges with documented 53x53 ft L.
Anchor = footprint ring vertex-mean (-114.068797425, 36.80423245),
never the NRHP point [-114.06879313599995, 36.80412115000007]. Footprint 261.8 m2,
dist 2.4 m, score 52.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Virgin Valley Heritage Museum'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.5 m, total 4.6 m. Parapet/eave 3.5 m, chimney 4.6 m from photos; Overture height 3.33 m consistent.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

Stage 5 fix round (independent re-judge pending; HELD verdict and footprint flags unchanged, no new scores claimed): five-bay facade given concrete lintels and 6/1 sash mullions, projecting vigas added on the east and inside-L elevations (front vigas retained), canales/drainage spouts at the parapet corners, protruding east fireplace mass with its chimney, and both inside-L entrances modelled with windows. Regression vs stage 3: existing massing/footprint/anchor unchanged except as stated above; openings remain regular rectangles/arches in even bays with no overlapping or irregular shapes introduced, and silhouette details were checked against the nomination text/photos (or substitute source where so labelled) -- no statue/spire, disc-cap, or unevidenced-complexity regressions. Stage-5 candidate saved as `rounds/stage-5.gltf` (= `candidate.gltf`); package rebuilt and verified.

## Judge reviews

# Judge review — 91001527 Desert Valley Museum

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: L-shaped rubble-stone flat-parapet mass reads but five-bay facade, vigas/canales, fireplace chimney and entrances inside L are sparse.
footprintProblem: none

## Assessment
53x53 ft L, stone palette, parapet and named 262 m2 footprint converge.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Add facade bay count, projecting vigas, spouts, east chimney and L entrances.

## Stage-5 fix (sculptor; independent re-judge pending)

Fix applied to the largest discrepancy above: five-bay facade given concrete lintels and 6/1 sash mullions, projecting vigas added on the east and inside-L elevations (front vigas retained), canales/drainage spouts at the parapet corners, protruding east fireplace mass with its chimney, and both inside-L entrances modelled with windows.

Regression/detail check vs stage 3 (sculptor self-check, not a re-judge): massing, footprint, GERS and anchor unchanged except as stated; window/opening regularity preserved (regular rectangles/arches, even bay rhythm, no overlapping bays); silhouette checked against Section 7/photos or the labelled substitute source. Verdict remains HELD with the stage-3 scores above until an independent re-judge scores `rounds/stage-5.gltf`.

## Re-Judge (stage 5, independent)

Independent re-judge (did not sculpt, judge stage 3, or fix this model).
Scored `rounds/stage-5.gltf` (= `candidate.gltf`, verified identical)
rendered with `pipeline/render_gltf_png.py` against README evidence and
nomination Section 7/photos in cache-tranche2-3 (text-only/substitute
where so labelled; placeholder PDFs there). Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Re-Judge scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: Five-bay/6-1 sash detail and inside-L entrances remain sparse; flat parapet planes warp in render.
footprintProblem: none

Assessment: Vigas, canales, lintels, east fireplace/chimney and L massing now read against Section 7/photos; openings regular.
Regression/detail check vs stage 3: window/opening regularity and bay
rhythm checked in render (regular rectangles/arches, no new overlapping
or irregular bays); silhouette details (tower/spire, parapet, porch,
chimney, cupola) checked against Section 7/photos or labelled substitute
source; no statue/spire, disc-cap or unevidenced-complexity regression
beyond the largest discrepancy above.
