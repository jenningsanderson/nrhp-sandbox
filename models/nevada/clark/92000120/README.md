---
nrhp_ref: 92000120
name: Washington School
state: nevada
county: clark
city: North Las Vegas
address: 1901 N. White St.
gers_id: 5ae2c6b9-c172-46d4-9d7d-4b3bfc4a69c3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.13230658333333
lat: 36.19549791666667
eave_height_m: 4.4
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000120.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000120.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000120
anchor:
  lon: -115.13230658333333
  lat: 36.19549791666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005262d7f676c85cc044c2f7fe061942403a2009fb76c85cc0b3cd8de9091942400a68226c78c85cc0e3512ae1091942400a68226c78c85cc0a296e65608194240876f61dd78c85cc0d21a834e08194240b6f3fdd478c85cc0634337fb03194240f225547078c85cc034bf9a03041942400a68226c78c85cc0e198654f021942403a2009fb76c85cc0e198654f0219424022de3aff76c85cc0fd497cee041942405e10919a76c85cc0fd497cee041942405e10919a76c85cc044c2f7fe061942405262d7f676c85cc044c2f7fe06194240
  bbox:
  - -115.132377
  - 36.195383
  - -115.132239
  - 36.195615
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000120 — Washington School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge (HELD retained).

## Evidence

Washington School (1930s, 1901 N White St, North Las Vegas). NPS Text + Photos 1-2 viewed: one-story symmetrical cruciform two-classroom, basically rectangular 25x85 ft, stepped projecting entry + rear restroom wing, concrete foundation/block walls, Moderne pilasters, flat roof behind parapet asphalt, central paired metal doors in projecting frontispiece with stepped reveals, steel windows 8-lite casement/awning/fixed, concrete band courses cornice/parapets. Portable/frame rear buildings not modelled.

## Match decision

ACCEPT assumptive: score 21.7 (<34) but nearest footprint 18.3 m (<=25 m), 252.3 m2, 25.6x12.3 m vs documented 85x25 ft (25.9x7.6 m) plus entry/restroom projections; all other candidates >400 m away, margin 21.7. Anchor unverified.
Anchor = footprint ring vertex-mean (-115.13230658333333, 36.19549791666667),
never the NRHP point [-115.13205818699998, 36.19537887800004]. Footprint 252.3 m2,
dist 18.3 m, score 21.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 5.3 m. Parapet/eave 4.4 m, stepped frontispiece 5.3 m (stage-5) (tall one-story classrooms); Overture height 2.20 m rejected as ML error.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

Stage 5 fix round (independent re-judge pending; HELD verdict and footprint flags unchanged, no new scores claimed): cruciform projections clarified with a stepped frontispiece parapet and stepped entry reveals, Moderne pilasters with caps, lower and cornice band courses, regular 8-lite steel-window mullion grids on the east front, and a restroom-wing door/windows/parapet cap (total height now 5.3 m). Assumptive-anchor flag retained. Regression vs stage 3: existing massing/footprint/anchor unchanged except as stated above; openings remain regular rectangles/arches in even bays with no overlapping or irregular shapes introduced, and silhouette details were checked against the nomination text/photos (or substitute source where so labelled) -- no statue/spire, disc-cap, or unevidenced-complexity regressions. Stage-5 candidate saved as `rounds/stage-5.gltf` (= `candidate.gltf`); package rebuilt and verified.

## Judge reviews

# Judge review — 92000120 Washington School

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Cruciform entry/restroom projections and Moderne pilasters/stepped reveals simplified; steel window rhythm sparse vs photo.
footprintProblem: assumptive

## Assessment
One-story 25x85 ft rectangular school, flat parapet roof, central frontispiece and nearest 252 m2 footprint 18.3 m away.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Add stepped entry, pilasters, band courses and 8-lite window rhythm; verify assumptive anchor.

## Stage-5 fix (sculptor; independent re-judge pending)

Fix applied to the largest discrepancy above: cruciform projections clarified with a stepped frontispiece parapet and stepped entry reveals, Moderne pilasters with caps, lower and cornice band courses, regular 8-lite steel-window mullion grids on the east front, and a restroom-wing door/windows/parapet cap (total height now 5.3 m). Assumptive-anchor flag retained.

Regression/detail check vs stage 3 (sculptor self-check, not a re-judge): massing, footprint, GERS and anchor unchanged except as stated; window/opening regularity preserved (regular rectangles/arches, even bay rhythm, no overlapping bays); silhouette checked against Section 7/photos or the labelled substitute source. Verdict remains HELD with the stage-3 scores above until an independent re-judge scores `rounds/stage-5.gltf`.

## Re-Judge (stage 5, independent)

Independent re-judge (did not sculpt, judge stage 3, or fix this model).
Scored `rounds/stage-5.gltf` (= `candidate.gltf`, verified identical)
rendered with `pipeline/render_gltf_png.py` against README evidence and
nomination Section 7/photos in cache-tranche2-3 (text-only/substitute
where so labelled; placeholder PDFs there). Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Re-Judge scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Cruciform projections/stepped frontispiece and Moderne pilasters remain weak and steel-window rhythm sparse vs photos; assumptive anchor unverified.
footprintProblem: assumptive

Assessment: 8-lite grids, band courses, restroom wing and stepped reveals present; openings regular, no regression.
Regression/detail check vs stage 3: window/opening regularity and bay
rhythm checked in render (regular rectangles/arches, no new overlapping
or irregular bays); silhouette details (tower/spire, parapet, porch,
chimney, cupola) checked against Section 7/photos or labelled substitute
source; no statue/spire, disc-cap or unevidenced-complexity regression
beyond the largest discrepancy above.
