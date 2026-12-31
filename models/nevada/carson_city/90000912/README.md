---
nrhp_ref: 90000912
name: Carson City Civic Auditorium
state: nevada
county: carson_city
city: Carson City
address: 813 N. Carson St.
gers_id: 59e2131a-b8bb-4550-93b0-90542ffd58b4
overture_version: 2
status: finished
held_reason: null
lon: -119.7665035
lat: 39.168903900000004
eave_height_m: 7.5
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000912.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000912.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000912
anchor:
  lon: -119.7665035
  lat: 39.168903900000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dfbd480d12f15dc0a2574d21a1954340dfbd480d12f15dc01553e9279c954340a1a41bbc0af15dc01553e9279c954340a1a41bbc0af15dc0a2574d21a1954340dfbd480d12f15dc0a2574d21a1954340
  bbox:
  - -119.7667268
  - 39.168828
  - -119.7662802
  - 39.1689798
publishable: true
footprint_problem: reassigned-named
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000912 — Carson City Civic Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending
independent re-judge (stage-4 was the judge gate on stage-3, no model).

## Evidence

Carson City Civic Auditorium, 813 N Carson (1938-39, Lehman Ferris, PWA). NPS Text Section 7 + Photos viewed. Single-story symmetrically massed monumentally scaled, steel skeleton red-brick sidewalls, multiple-gable asbestos-cement roof, I-shaped plan, moulded wooden cornice, W main gable sawtooth brick + corbelled arcade Romanesque Revival, main entry large semicircular fanlight frosted glass, decorative concrete surround, two octagon-panelled door sets scrolled Romanesque columns, CIVIC AUDITORIUM incised arch (lettering not modelled), N/S facades five pairs round-arch metal-sash windows soldier voussoirs, raised concrete basement square paired casements, brick water table. Faces W to N Carson, Ann St N.

## Match decision

REASSIGNED: NRHP point (-119.75617,39.15991) is ~1 km SE of 813 N Carson and top candidate 51908590 is a house there (rejected); chosen named 59e2131a 'Carson City Civic Auditorium' (651 m2, 38.4x16.8 m at -119.7665,39.1689) from tranche candidate pool by name/address/size. Flagged, anchor unverified.
Anchor = footprint ring vertex-mean (-119.7665035, 39.168903900000004),
never the NRHP point [-119.75616508299998, 39.15991044500004]. Footprint 650.8 m2,
dist 257.7 m, score 13.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Carson City Civic Auditorium'. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

4. Judge gate (stage-3): HELD, see JUDGE.md.
5. Stage-5 fix: W front rebuilt: semicircular fanlight with glazing bars in arched recess, two door sets, Romanesque columns, sawtooth + corbelled arcade following gable, incised band (lettering not modelled); N/S five pairs round-arch windows with paired basement casements; W/E cross gables separated from main gable. Anchor unverified flag kept.

Heights: eave 7.5 m, total 11.4 m. Eave 7.5 m monumental single story + basement / gable total 11.4 m photo proportion; candidate Overture 7.58 m matches eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 90000912 Carson City Civic Auditorium

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: W semicircular fanlight entry, sawtooth/corbelled arcade and five pairs round-arch side windows are simplified; I-plan multiple gables merge into long roof.
footprintProblem: reassigned-named

## Assessment
Monumental red-brick auditorium, named 651 m2 footprint and eave height converge; NRHP point ~1 km off, anchor unverified.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Build W gable arch/fanlight/door sets, N/S five paired round-arch windows, basement casements; verify anchor.

## Stage-5 fix (fix agent, same-agent regression check — not a re-judge)
W front rebuilt: semicircular fanlight with glazing bars in arched recess, two door sets, Romanesque columns, sawtooth + corbelled arcade following gable, incised band (lettering not modelled); N/S five pairs round-arch windows with paired basement casements; W/E cross gables separated from main gable. Anchor unverified flag kept.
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

Re-Judge scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: W fanlight/door sets/Romanesque columns, sawtooth/corbelled arcade and N/S five paired round-arch windows built; largest remaining discrepancy is W front detail at the far end of the render, absent incised lettering and red brick reading tan; reassigned named footprint, anchor unverified.
footprintProblem: reassigned-named

Assessment: Monumental single-story auditorium, I-plan cross gables, basement casements and named 651 m2 footprint converge. Meets pass bar.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
