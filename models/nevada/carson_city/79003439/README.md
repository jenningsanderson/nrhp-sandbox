---
nrhp_ref: 79003439
name: Clemens, Orion, House
state: nevada
county: carson_city
city: Carson City
address: 502 N. Division St.
gers_id: 5e53d8c2-d98c-4c7d-8352-ce1e380d060d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.76976716666667
lat: 39.16668943333334
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003439.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003439.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003439
anchor:
  lon: -119.76976716666667
  lat: 39.16668943333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001fed24c742f15dc05d7f5c2c56954340c0cde2c542f15dc0cd48731a589543409b4a500d45f15dc02047ce1d5895434024e93f1045f15dc0c3da73f453954340e98e0fc443f15dc09a5bc6f253954340c00f62c243f15dc087fe092e569543401fed24c742f15dc05d7f5c2c56954340
  bbox:
  - -119.7698403
  - 39.1666244
  - -119.7697005
  - 39.1667516
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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

# 79003439 — Clemens, Orion, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending
independent re-judge (stage-4 was the judge gate on stage-3, no model).

## Evidence

Orion Clemens House, 502 N Division. NPS Text Section 7 + Photos viewed. 33x44 ft, ten rooms two floors, timber pedestals/stucco to groundline, wood frame originally shiplap now stuccoed, covered porch SE corner three columns, three stuccoed brick chimneys (S gable interior, NE outer, E gable centre), front door Division (E) transom/panelled glass/stained-glass side panels, 6/6 double-hung, bay window front E sitting room, ell gable roof gables to Division + Spear, two small W gables, flat annex NW, boxed eaves double brackets.

## Match decision

Top score 46.3 (>=34), dist 10.8 m, name-sim 'Orion Clemens House', margin 32.5. Accepted.
Anchor = footprint ring vertex-mean (-119.76976716666667, 39.16668943333334),
never the NRHP point [-119.76962022799995, 39.16661839600005]. Footprint 130.4 m2,
dist 10.8 m, score 46.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Orion Clemens House'. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

4. Judge gate (stage-3): HELD, see JUDGE.md.
5. Stage-5 fix: Ell re-locked to footprint L (N bar full width, S wing W, SE notch = porch); E bay divided lights both levels, SE porch 3 columns in notch, stained-glass sidelights, 6/6 sash bars over glass, paired double-bracket eaves.

Heights: eave 6.2 m, total 8.8 m. Eave 6.2 m two floors / ridge 8.8 m photo proportion; Overture 5.18 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 79003439 Clemens, Orion, House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: E bay/porch present but stucco-over-shiplap, stained-glass side panels and double-bracket eaves simplified; window panels read as X-braced.
footprintProblem: none

## Assessment
Ell gable two-story 33x44 ft mass, SE porch, three chimneys and named match converge.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Add bay window divisions, porch columns, bracketed eaves; replace X window texture with 6/6 sash.

## Stage-5 fix (fix agent, same-agent regression check — not a re-judge)
Ell re-locked to footprint L (N bar full width, S wing W, SE notch = porch); E bay divided lights both levels, SE porch 3 columns in notch, stained-glass sidelights, 6/6 sash bars over glass, paired double-bracket eaves.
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

Re-Judge scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: E bay divided lights, SE porch columns, stained-glass sidelights and double-bracket eaves added, but porch roof reads warped/pyramidal, windows still X-textured and chimneys oversized vs photo.
footprintProblem: none

Assessment: Ell-gable two-story 33x44 ft stucco mass, SE porch, three chimneys and named match converge.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
