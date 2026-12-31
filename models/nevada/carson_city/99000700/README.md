---
nrhp_ref: 99000700
name: Adams House
state: nevada
county: carson_city
city: Carson City
address: 990 N. Minnesota St.
gers_id: 020d4095-3257-4e10-a8d6-6c33ff42d7b7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.770562725
lat: 39.169663225
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000700.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000700.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000700
anchor:
  lon: -119.770562725
  lat: 39.169663225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a7b9cb3450f15dc0fbf087fab8954340b2b7393a53f15dc0c567fc0cb9954340ed73c64153f15dc0d8de5d1db6954340e375583c50f15dc079a8120ab69543408456163b50f15dc0379fdf9cb6954340a75da7ec4ff15dc079605b9ab69543402ae09ee74ff15dc07ebb3665b895434007d90d3650f15dc0a83ae466b8954340a7b9cb3450f15dc0fbf087fab8954340
  bbox:
  - -119.7707066
  - 39.1696179
  - -119.770502
  - 39.1697098
publishable: false
footprint_problem: reassigned-named
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000700 — Adams House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending
independent re-judge (stage-4 was the judge gate on stage-3, no model).

## Evidence

Adams House, 990 N Minnesota (1922-23). NPS Text Section 7 + Photos viewed. Modest 1500 sq ft Craftsman bungalow, rectangular front-gabled, definitive Craftsman porch E facade, perimeter stone foundation shallow crawl, horizontal tongue-and-groove siding, small wood shingles gable ends under eaves/porch, medium-pitched wood-shingle roof wide eaves exposed beams, small brick chimney just below peak S roof, gabled front porch projecting brackets two tapered pillars four steps, concrete porch floor low wood railing, shingled piers, front two pairs 1/1 double-hung, sides 2/2, rear small vertical 1/1 + door transom, front door six small panes top.

## Match decision

REASSIGNED to named 020d4095 'Adams House' (169 m2, 17.7x10.2 m, 46.5 m from NRHP point) by name/address/size (1500 sq ft + porch); top db093af4/5603481c are ML fragments S at point, rejected. Flagged.
Anchor = footprint ring vertex-mean (-119.770562725, 39.169663225),
never the NRHP point [-119.77076332399997, 39.16920387400006]. Footprint 168.6 m2,
dist 342.1 m, score 13.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Adams House'. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

4. Judge gate (stage-3): HELD, see JUDGE.md.
5. Stage-5 fix: House shifted W within footprint, porch rebuilt E narrower/lower than main gable: shingled piers, stepped tapered pillars, capital/bracket blocks, porch gable shingles, main gable shingle strips, exposed rafter-tail beams N/S, side 2/2 rhythm with sash bars.

Heights: eave 3.6 m, total 6.4 m. Eave 3.6 m / ridge 6.4 m bungalow photo proportion; candidate Overture 5.10 m ML between.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 99000700 Adams House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3.5/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Front gabled porch roof is warped/oversized, tapered pillars/shingled piers and side 2/2 rhythm weak; wide eaves/exposed beams missing.
footprintProblem: reassigned-named

## Assessment
Craftsman bungalow mass, front porch, chimney below S peak and named 169 m2 footprint converge with 1500 sq ft.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Rebuild porch gable/brackets/tapered pillars/piers, add gable shingles, exposed beams and side windows.

## Stage-5 fix (fix agent, same-agent regression check — not a re-judge)
House shifted W within footprint, porch rebuilt E narrower/lower than main gable: shingled piers, stepped tapered pillars, capital/bracket blocks, porch gable shingles, main gable shingle strips, exposed rafter-tail beams N/S, side 2/2 rhythm with sash bars.
Regression/detail check vs stage-3 render: openings remain regular
rectangles/arches in documented bay rhythm, no overlapping irregular
windows added; silhouette features checked against Section 7/photos
above; complexity added only where judge fix instructions/evidence
call for it. Candidate = rounds/stage-5.gltf, pending independent
re-judge; no new scores claimed.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 3/3.5/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Porch rebuilt with shingled piers, tapered pillars, brackets, gable shingles and exposed rafter tails, but main and porch roofs remain oversized/warped and merge, side 2/2 rhythm sparse; reassigned named footprint flagged.
footprintProblem: reassigned-named

Assessment: Craftsman bungalow mass, front porch, chimney below S peak and named 169 m2 footprint converge with 1500 sq ft.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
