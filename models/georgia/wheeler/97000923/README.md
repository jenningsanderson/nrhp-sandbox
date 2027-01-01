---
nrhp_ref: '97000923'
name: Glenwood High School
state: georgia
county: wheeler
city: Glenwood
address: 505 3rd Ave.
gers_id: eb7daeff-d7da-4e2f-ac0f-9fc28388fd87
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.67600683
lat: 32.17855973
eave_height_m: 4.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000923.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000923.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000923
sculpt: sculpt.py
anchor:
  lon: -82.67600683
  lat: 32.17855973
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000cd2e7fe45ab54c02b8a5759db1640405a72cbfd44ab54c031a072a7cf16404020f0c00042ab54c06c425a63d0164040028f5ec342ab54c05557f43dd91640402b98423143ab54c0bb641c23d91640404336357543ab54c08fd9fe3adc1640403e99daad40ab54c07d827ae9dc1640401a7b40ea40ab54c0f364eda5df164040384c344841ab54c0ab70708edf1640400e29ab8e41ab54c04557d8c2e216404075ef970549ab54c04501ecede016404046b3b27d48ab54c0729879bcda1640400cd2e7fe45ab54c02b8a5759db164040
  bbox:
  - -82.6763319
  - 32.1782121
  - -82.6758227
  - 32.1787952
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7cfaefce-f3b8-4ee6-87e4-691d437e7d5b
  judge_agent: ce66972c-40a4-407c-b29d-eec628c88f29
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000923 — Glenwood High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Glenwood High School: 1920 one-story brick Colonial Revival, hipped roof, three-part central block+wings, slightly projecting entrance Spanish Colonial Revival parapet, triangular wood pediment/brick pilasters over arched entrance double doors decorative transom, paired 12/6 windows either side, wings ribbon five 12/6 each, projecting gable ends, side/rear ribbon five 9/9, exposed rafter tails; 1930/33 two-story rear addition (T plan) three bays ribbon five 9/6 sides, rear recessed arched entrance wood pediment/central gable paired 9/6. Photo 1 viewed. 1951 auditorium separate, not modelled.

## Match decision

Chosen GERS `eb7daeff-d7da-4e2f-ac0f-9fc28388fd87` v4, score 58.8, dist 11.2 m,
area 1591.7 m², sources Microsoft ML Buildings. score58.8 dist11.2m polygon-overlap1.00 margin28.8 area1591.7m2 T-plan footprint matches main+addition.
Anchor = footprint ring vertex-mean (-82.67600683, 32.17855973), never the NRHP point
(-82.67593593749427, 32.178128041153045). Identity confidence: high (score/name/point convergence).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -8°,
   u -33.1..16.3 m, v -39.1..27.5 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

5. Fix round (stage-5, judge largest discrepancy): ribbon windows rebuilt as continuous trim-backed glazed bands (five per wing/side, enlarged addition ribbons both floors), entrance parapet raised with triangular pediment, brick pilasters, arched double doors and paired flanking windows; two-story addition raised for height contrast (total 9.9 m).
   Regression check vs stage-3: changes are evidence-documented features only,
   window rhythm kept regular, no added complexity without evidence.

Heights eave 4.4 m / total 9.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.5, 0.29, 0.21, 1], ROOF [0.28, 0.27, 0.27, 1],
ACCENT [0.88, 0.84, 0.74, 1], texture brick. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary
panorama search returned no panoramas near the ambiguous McRae/Bacon sites and
was not used elsewhere — NPS text/photos were the evidence (text-only where
Photos PDF is a not-digitized placeholder, noted above).

## Judge reviews

# Judge review — 97000923 Glenwood High School

Independent judge j-ga7 (separate from sculptor), local only. Evidence: nomination
Section 7 text + Photos PDF pages in cache-ga7 (photos 1-2 viewed (distant front); 1951 auditorium separate, not modelled); candidate.gltf rendered
with pipeline/render_gltf_png.py from both isometric sides (judge-render-97000923.png /
judge-render180-97000923.png in cache-ga7) and compared with the photo/text. Candidate
hash equals rounds/stage-3.gltf. Score order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Note: the PNG renderer ignores the wall baseColorTexture, so walls render tan;
materials are scored from the sculpt.py/README palette + texture type, not that tan.


Scores: 3/2/2/4/4 = 3.00
Verdict: HELD
Largest discrepancy: ribbon windows (five 12/6 per wing, five 9/9 sides/rear, five 9/6 on the addition) are reduced to a few small windows, and the Spanish Colonial Revival entrance parapet with triangular pediment over the arched entrance is not legible
footprintProblem: none

Massing/roof: T-plan with one-story 1920 front block/wings and rear two-story addition is present in plan, but height contrast between one-story front and two-story addition reads weak and roofs merge into large dark planes. Openings/bays: paired windows by the entrance and all ribbon groups under-modelled. Features: projecting entrance, parapet, pediment/pilasters, arched double doors and exposed rafter tails missing/token; projecting gable ends weak. Materials/color: brick + dark asphalt palette correct. Footprint fit: score 58.8, polygon overlap 1.00, T-plan footprint matches main + addition.
Regression/detail check: no irregular-window regression, but stage-3 detail is below the documented fenestration; silhouette — entrance parapet/pediment is the identity detail, no tower/signage documented.

## Re-judge rj-ga7 (independent, separate from sculptor/fixer)
Evidence: Section 7 text + photos in cache-ga7 (text-only where Photos PDF is a not-digitized placeholder: wheeler/80001263, bacon/80000967); candidate.gltf rendered with pipeline/render_gltf_png.py both isometric sides and compared with evidence and rounds/stage-3.gltf. Candidate hash verified equal to rounds/stage-5.gltf. Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Renderer ignores wall baseColorTexture (walls tan); materials scored from palette/texture.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: ribbon windows read as pale blank trim bands rather than five glazed 12/6 (wings) / 9/9 (sides-rear) / 9/6 (addition) units, and the Spanish Colonial entrance parapet/pediment is small at the far end
footprintProblem: none

Stage-5 rebuilds ribbons as continuous trim-backed bands five per wing/side with enlarged addition ribbons, raises entrance parapet with triangular pediment, brick pilasters, arched double doors and paired flanking windows, and raises the two-story addition — all gains over stage-3's few small windows. But band glazing is not legible (pale strips with triangular triangulation), hip roof planes are oversized/flat, and height contrast main-vs-addition is weak. Brick palette correct. Regression: rhythm regular, no undocumented complexity; rafter tails/chimneys not prominent, no signage. Just below pass bar.
