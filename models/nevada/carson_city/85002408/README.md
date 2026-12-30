---
nrhp_ref: 85002408
name: Smaill, David, House
state: nevada
county: carson_city
city: Carson City
address: 313 W. Ann St.
gers_id: e4226461-3b74-44bf-815b-b87e7cacd33a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.76914655
lat: 39.170916675
eave_height_m: 3.9
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002408.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002408.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002408
anchor:
  lon: -119.76914655
  lat: 39.170916675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000617715ad37f15dc074db74bae295434076d8e9ac3bf15dc0508fc8d2e29543400593d1b73bf15dc0113c1977de954340ef31fdb737f15dc0ca479c5fde954340617715ad37f15dc074db74bae2954340
  bbox:
  - -119.7692699
  - 39.1708488
  - -119.7690232
  - 39.1709846
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002408 — Smaill, David, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending
independent re-judge (stage-4 was the judge gate on stage-3, no model).

## Evidence

David Smaill House, 313 W Ann (1876). NPS Text Section 7 + Photos viewed. Single-story frame cottage Gothic/Eastlake, oriented N fronting W Ann, rectangular, rubble foundation, one brick chimney, 7in shiplap painted blue, N gabled roof wood shingles / S composition, facade cutwork bargeboard scalloped + flat pendant at apex, circular louvered oculus in gable, W part of facade rectangular bay projecting ~5 ft + entrance porch same depth low hip roof, paired-board porch columns circular cutwork/moulded capitals/brackets, four-panel door semicircular upper panels + transom, second W porch square chamfered posts Eastlake brackets, 2/2 double-hung plain trim.

## Match decision

Top score 34.9 (>=34), dist 5.1 m, margin 13.4. Footprint 312 m2 / 21.3x15 m larger than cottage (includes porches/lot masses); model scaled to footprint, flag.
Anchor = footprint ring vertex-mean (-119.76914655, 39.170916675),
never the NRHP point [-119.76932732299997, 39.170949789000076]. Footprint 311.6 m2,
dist 5.1 m, score 34.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

4. Judge gate (stage-3): HELD, see JUDGE.md.
5. Stage-5 fix: Rescaled to cottage 9.0x7.5 m body inside oversize 21.3x15 m footprint (flag kept); N front gable restored, projecting bay W facade, hip entrance porch with paired-board columns/capitals/brackets, cutwork bargeboard scallops + apex pendant + circular oculus, W second porch.

Heights: eave 3.9 m, total 6.6 m. Eave 3.9 m / ridge 6.6 m single-story steep gable photo proportion; Overture 4.92 m ML between.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 85002408 Smaill, David, House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.5/2.5/3.5/2.5 = 2.70
Verdict: HELD
Largest discrepancy: Front-gabled cottage with bay+porch, cutwork bargeboard and circular oculus reads as low wide hip-roof block scaled to 312 m2 footprint.
footprintProblem: too-big

## Assessment
Blue shiplap palette and single-story scale intent present; footprint 21.3x15 m larger than cottage.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Rescale to cottage, restore N front gable, projecting bay, hip porch with paired columns, bargeboard/pendant and oculus.

## Stage-5 fix (fix agent, same-agent regression check — not a re-judge)
Rescaled to cottage 9.0x7.5 m body inside oversize 21.3x15 m footprint (flag kept); N front gable restored, projecting bay W facade, hip entrance porch with paired-board columns/capitals/brackets, cutwork bargeboard scallops + apex pendant + circular oculus, W second porch.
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

Re-Judge scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Rescaled to cottage inside oversize footprint with N front gable, projecting bay, hip porch, bargeboard/pendant and oculus, but front features are not legible in render, windows are oversize X-textured and blue shiplap reads tan; 312 m2 footprint flag stands.
footprintProblem: too-big

Assessment: Single-story Gothic/Eastlake cottage scale and one brick chimney present.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
