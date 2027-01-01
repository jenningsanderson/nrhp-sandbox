---
nrhp_ref: '81000596'
name: Boone County Courthouse
state: west-virginia
county: boone
city: Madison
address: State St.
gers_id: 5ca678da-b856-4c1d-bc1f-19a1c793f2f1
overture_version: 1
status: finished
held_reason: null
lon: -81.819097978125
lat: 38.066510665625
eave_height_m: 11.6
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000596.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000596.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000596
anchor:
  lon: -81.819097978125
  lat: 38.066510665625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000021000000699b2cff6b7454c07ebd67c98808434052b5824b6c7454c007a1720289084340998f5a176d7454c0ebef5b6386084340879796476d7454c0eb1d6e8786084340042ca85e6d7454c02c83c53c860843402d7aa7026e7454c0a38515b886084340216d2ddd6e7454c0ce6c57e883084340ebfd463b6e7454c081e9b46e8308434074b33f506e7454c040cc14298308434098d1d9136e7454c046a3f1fa8208434080ba81026f7454c0182bc5e97f0843400fbd207d6e7454c0545d1b857f084340f7d676c96e7454c0135a208b7e084340c2acab5d6e7454c0aec2c1397e0843402d32f0926e7454c02b5a6f8a7d084340da22c4f06c7454c026b7dc4f7c084340c8a0c9b46c7454c0f013ac167d0843402808c3256c7454c0f08975aa7c084340e7ea22e06b7454c03d974e907d084340936291706b7454c019c16b3c7d084340821145926a7454c01254e81780084340f3e32f2d6a7454c0bff968cc7f084340b8e52329697454c0edcdb9258308434059390f82697454c0dbecfe67830843401e6915a2687454c07a7c314a86084340a74c20db687454c020a7f974860843403c99c981687454c09d94939a87084340835c983b697454c0b48eaa2688084340b8b71105697454c01fb52eda880843406a42a4f06a7454c084bc1e4c8a084340ab483b246b7454c07ed1d4a1890843404cca38a16b7454c09ca2c8ff89084340699b2cff6b7454c07ebd67c988084340
  bbox:
  - -81.8192755
  - 38.0662937
  - -81.8188786
  - 38.0667205
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000596 — Boone County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` … `stage-5.gltf` (stage-4 = judged HELD candidate, stage-5 = candidate, pending re-judge).
Render in `render.png`.

## Evidence

1921 Boone County Courthouse: three-story gray limestone Neo-Classical Revival rectangle, tetrastyle two-story portico with triangular pediment on entrance elevation and near-identical south portico, north pavilion with engaged columns and blind bays, Corinthian capitals, dentiled/modillioned cornice, arched first-floor windows with keystones, near-square second-floor casements, square third-floor attic windows above main cornice, domed open Renaissance belvedere with eight arched openings and colonettes (dome gold-leafed 1977). Photo 1 viewed: portico with Corinthian columns, arched ground floor, belvedere dome above.

## Match decision

Top candidate score 55.3, Overture name exactly 'Boone County Courthouse', 1001 m2 stepped plan 47.3x28.6 m (portico/pavilion protrusions in footprint), dist 9.7 m; 2nd is Boone County Courthouse Annex 738 m2 - separate. Identity verified; footprint includes portico projections, not merged with annex.
Anchor = footprint ring vertex-mean (-81.819097978125, 38.066510665625),
never the NRHP point [-81.81880538199994, 38.06656389300008]. Footprint 1001.1 m2,
dist 9.7 m, score 55.3, sources ['OpenStreetMap'],
name 'Boone County Courthouse'. Second candidate: d361996c score 35.2 area 738.7 name 'Boone County Courthouse Annex'.
Confidence: high. Footprint problem: none - annex separate.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.6 m, total 19.0 m. Eave 11.6 m / total 19.0 m (belvedere dome) from three stories + attic above cornice + belvedere in Section 7/photo; no Overture height (floors 4 incl attic).
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Fix round WV3a (stage-5, pending re-judge)

Applied JUDGE.md fix instructions (evidence re-checked in cache-wv3). Main rectangle, bay rhythm, cornice and bands extended west to footprint u=-23.6 (west-end fenestration labelled inferred — nomination silent); belvedere rebuilt as open eight-arch drum with colonettes/urn blocks and stepped eight-segment bell-profile dome in gilded-copper roof colour (flat roof in limestone trim); attic mass shrunk/set back with square attic windows on all sides; entrance portico columns equalized (3.0 m) with Corinthian capitals (south too); south entrance door and entrance double door added; second-floor architrave trim/lugsills added (arched keystones/extrados via arch trim). Stage-5 = candidate.gltf (hash-verified); render.png regenerated. Verdict remains HELD pending independent re-judge; no self-judging.

## Judge reviews

# JUDGE — 81000596 Boone County Courthouse

Independent judge (did not sculpt). Evidence: nomination Text Section 7 and Photo 1 in cache-wv3 (1921, three-story gray limestone Neo-Classical Revival rectangle, tetrastyle two-story pedimented entrance portico and near-identical south portico over monumental steps, north pavilion with engaged columns and blind bays except centre, Corinthian capitals, dentiled/modillioned cornice, arched first-floor windows with extrados/keystones, near-square second-floor casements, square third-floor attic windows above the main cornice, domed open Renaissance belvedere with eight arched openings, colonettes with urns, eight-segment bell dome gilded 1977); render.png and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Porticos, north pavilion, attic level and belvedere present, but the main block is truncated at the west end, the attic mass is an oversize 20x13 m block, and the belvedere is a pointed cone rather than a bell dome. |
| Openings/bays | 3.0 | Arched first floor, square second floor and square attic windows in the right registers; no south portico door, entrance door is an arch window, attic windows only on two sides, keystones/architrave trim absent. |
| Features | 3.0 | Tetrastyle columns, pediments, cornice band, brackets, steps and eight belvedere arches present; entrance column spacing is asymmetric (last bay much narrower), capitals/colonettes/urns absent, belvedere drum is solid with arches applied on tangent planes. |
| Materials/color | 3.0 | Gray limestone ashlar family correct; belvedere dome is roof-gray instead of the documented gilded copper, and trim barely separates from wall. |
| Footprint fit | 2.5 | Exact-name 1001 m2 stepped footprint (u -23.6 to 23.7, v -14.6 to 14.0 in the sculpt frame) with annex correctly separate; model main block stops at u=-17.4, leaving roughly 6 m of the west end unmodelled inside the footprint. |

Final scores: 3.0/3.0/3.0/3.0/2.5 = 2.90
Verdict: HELD
Largest discrepancy: The west end of the courthouse is truncated about 6 m short of the footprint, and the crowning belvedere reads as a pointed cone on a solid drum instead of an open arched belvedere with a gilded bell dome.

Specific fix instructions:
- Extend the main rectangle (and its bay rhythm/cornice) west to the footprint end at u=-23.6; verify west-end fenestration against the nomination rather than inventing three bays.
- Rebuild the belvedere as an open eight-arch drum with colonettes and a bell-profile, eight-segment gilded dome; shrink/set back the attic mass so square attic windows sit above the main cornice on all documented sides.
- Equalize entrance portico column spacing, add Corinthian capitals, keystones/extrados and architrave trim, and add the south entrance door behind the south portico.
- Regression/detail pass: window registers regular, but asymmetric entrance columns and cone-vs-bell-dome silhouette are detail defects. No prior judged round.

footprintProblem: west end truncated ~6 m inside the footprint (model u-min -17.4 vs footprint -23.6)

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv3 nomination Section 7/Photo 1 (81000596-1), sculpt.py and render.png (candidate.gltf = rounds/stage-5.gltf, hash-verified). Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (main rectangle extended west to footprint u=-23.6, entrance/south tetrastyle porticos, north pavilion, set-back attic and belvedere present; flat roof plane and pointed stepped dome read heavy/pointed vs Photo 1 bell dome); Openings/bays 3.5 (arched first floor, near-square second floor and square attic windows on all sides in correct registers, south and entrance double doors added, west fenestration labelled inferred); Features 3.5 (equal 3.0 m entrance columns with capitals, south capitals, dentiled cornice/brackets, architrave/lugsills, steps, eight belvedere arches with colonettes/urn blocks; wall pilasters and dome circular panels absent/token); Materials/color 3.5 (gray limestone ashlar with gilded-copper dome now distinct, trim low-contrast); Footprint fit 3.5 (1001 m2 stepped footprint traced to west end, annex separate, porticos/pavilion at footprint edges). Regression: window registers and column spacing regular, belvedere silhouette present without cone-on-solid-drum substitution.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: The gilded belvedere dome still reads as a pointed stepped cone and the flat roof as a heavy grey plane against Photo 1's rounded bell dome, though the west truncation, open arched drum, doors, capitals and attic windows are fixed.
footprintProblem: none
