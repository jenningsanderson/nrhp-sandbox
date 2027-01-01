---
nrhp_ref: '82002954'
name: Chicago, Milwaukee, St. Paul and Pacific Railroad Depot
state: minnesota
county: freeborn
city: Albert Lea
address: 606 S. Broadway
gers_id: d58b9b9f-6e84-42f8-8014-0ea09e40a09b
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: small match margin 5.8'
lon: -93.36914093
lat: 43.64027963
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002954.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002954.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002954
sculpt: sculpt.py
anchor:
  lon: -93.36914093
  lat: 43.64027963
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000047ef0a33a35757c0cfdc43c2f7d1454047ef0a33a35757c01917b3caf1d14540185a9d9ca15757c08457dcc9f1d14540185a9d9ca15757c0e8fc6f80f4d14540b1ec38349b5757c0533d997ff4d14540b1ec38349b5757c0cfdc43c2f7d1454047ef0a33a35757c0cfdc43c2f7d14540
  bbox:
  - -93.3693359
  - 43.6401913
  - -93.3688479
  - 43.6403735
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: small match margin 5.8'
  sculptor_agent: mn12 7dd7866a
  judge_agent: mn12 judge b5a9ca16 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002954 — Chicago, Milwaukee, St. Paul and Pacific Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1914 Milwaukee Road depot, long rectangular SW-NE, central section steep flared hipped roof + two slightly shorter end sections, NE open section on square brick pillars, red clay tile roof, wide bracketed overhang, central chimney+2 ventilators and SW chimney, red brick with belt course, regular rectangular windows, freight doors SW, angled 3-sided trackside bay + rectangular north bay, c.1930 flat-roof express addition SW (photo: hipped tile centre, flat-roof brick addition right).

## Match decision

Chosen GERS `d58b9b9f-6e84-42f8-8014-0ea09e40a09b` v2, score 34.5, dist 5.5 m,
area 506.5 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 5.5m'].
GERS d58b9b9f score34.5 dist5.5m area506m2 long 39m outline; margin only 5.8 over 228m2 neighbour but long-depot size/shape convergence. Identity held.
Anchor = footprint ring vertex-mean (-93.36914093, 43.64027963), never the NRHP point [-93.36882223199996, 43.64022786000004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 39.3×11.0 m block on footprint axes (u at 180°, front at +v, centre offset -3.95,-0.31), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign bands as documented; lettering not modelled.

Heights eave 4.4 m / total 7.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.55, 0.32, 0.25, 1], ROOF [0.55, 0.25, 0.2, 1],
texture brick. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, where scans were faint, text was primary and that is flagged).

## Judge reviews

# Judge review — freeborn 82002954 Chicago, Milwaukee, St. Paul and Pacific Railroad Depot

Judge: mn12 judge agent b5a9ca16-9907-4461-bd98-e11e216f284b (did not sculpt this building; independent of sculptor).
Evidence: Section 7 text + NPS photo in cache-mn12; building README match decision; render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text; sculpt.py build() inspected. Wall texture is not shown by the renderer's flat shading, so materials scored from palette/texture in sculpt.py. Stage-3 = candidate verified by hash.

Scores: 3.5/3/3/4/2.5 = 3.20
Verdict: HELD
Largest discrepancy: angled three-sided trackside bay and rectangular north bay are absent, and match margin is small (score 34.5, margin 5.8)
footprintProblem: unsure-match

Critique: Long depot with central steep hipped red-tile roof, lower end section, flat-roof express addition, open NE pavilion on pillars, brackets, belt course, freight door, chimneys and ventilators matches Section 7/photo. Express section is modelled wider than the main block and pavilion extends beyond the footprint, weakening footprint fit. Regression/detail: windows regular, ventilators/chimneys present, no signage invented.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed).
