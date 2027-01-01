---
nrhp_ref: 83003181
name: Redd, Lemuel H., Jr., House
state: utah
county: san_juan
city: Bluff
address: UT 47
gers_id: 3830f556-6185-4b21-b073-c9e943692713
overture_version: 1
status: finished
held_reason: null
lon: -109.55513984999999
lat: 37.2850533
eave_height_m: 6.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003181.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003181.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003181
anchor:
  lon: -109.55513984999999
  lat: 37.2850533
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f1530bdb85635bc0f0ebd1657ba44240f1530bdb85635bc0fb31f7da7da4424078e68af788635bc0fb31f7da7da4424078e68af788635bc0f0ebd1657ba44240f1530bdb85635bc0f0ebd1657ba44240
  bbox:
  - -109.5552348
  - 37.2850158
  - -109.5550449
  - 37.2850908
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
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003181 — Redd, Lemuel H., Jr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Redd House (1900), Bluff: large two-story rusticated native sandstone, coursed ashlar, main rectangular hip-roofed block with small hipped front/south bays and gabled north bay, three tall stone chimneys with corbelled trim, long front dormer with truncated gable roof, second-floor windows touching wide wooden cornice, round-arched first-floor windows, enclosed porches added (Section 7; Photos pp.1-4 viewed).

## Match decision

Top 3830f556 score 39.7, 0.3 m, 139 m2, margin 38.4. Anchor verified.
Anchor = footprint ring vertex-mean (-109.55513984999999, 37.2850533), never the NRHP
point [-109.55506302099997, 37.28509375700003]. Footprint 139.4 m2, dist 0.3 m,
score 39.7, sources ['Esri Community Maps'], name None.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.6 m, total 8.8 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

rusticated ashlar texture; two projecting hipped front bays + gabled north bay added, long front dormer, three tall stone chimneys (was one), round-arched first-floor and cornice-touching second-floor windows in regular bays.

## Judge reviews

# Judge — 83003181 (UT-7, san_juan)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/2.5/2.5/2.5/4 = 3.00
Verdict: HELD
footprintProblem: none

Largest discrepancy: Hipped front/south bays, gabled north bay, long front dormer and two of three tall stone chimneys missing; openings too sparse.

Fix instructions: Add projecting bays, long truncated-gable dormer, three corbelled stone chimneys, round-arched first-floor + cornice-touching second-floor windows, rusticated sandstone texture.

## Re-judge (stage 5)

Re-judge scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: Long front dormer reads as pale box on hip roof and one side elevation is comparatively blank; hipped bays small.
footprintProblem: none
Regression check: Arched first-floor/cornice-touching second-floor windows regular; three chimneys grounded; hip roof correct, no floating features; bay/dormer silhouette present if token-sized.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Verified footprint (0.3 m), ashlar texture/palette, bays, dormer and three stone chimneys now match Section 7/photo at pass bar.
