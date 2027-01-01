---
nrhp_ref: '80001243'
name: South Georgia College Administration Building
state: georgia
county: telfair
city: McRae
address: College St.
gers_id: bc94b934-44d8-4e64-a9f7-fa51cf0d4277
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.91019606
lat: 32.06815214
eave_height_m: 8.0
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001243.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001243.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001243
sculpt: sculpt.py
anchor:
  lon: -82.91019606
  lat: 32.06815214
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006754cf3843ba54c077c47cd4ba084040fcba1d2b42ba54c08faa2688ba084040e475b3f542ba54c0f19c2d20b4084040f731303c40ba54c010a26b15b30840400f779a713fba54c0c5950e31b90840400aeeac823dba54c036f5cb71b808404070719efb3cba54c052a0aa9dbc08404096372cb242ba54c0d402c5d9be0840406754cf3843ba54c077c47cd4ba084040
  bbox:
  - -82.9103529
  - 32.0679652
  - -82.9099721
  - 32.0683243
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7cfaefce-f3b8-4ee6-87e4-691d437e7d5b
  judge_agent: ce66972c-40a4-407c-b29d-eec628c88f29
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001243 — South Georgia College Administration Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1892 two-story rectangular brick South Georgia College Administration Building, attached perpendicular auditorium wing, third-level attic/tower with steep pyramidal cupola, central recessed two-story entrance with double doors, balcony, two columns and three arches, tin roof, broken-off chimneys, regular tall classroom windows (photo 1 viewed: 3-window groups flanking centre each floor, side windows). Boiler room/walkway not modelled.

## Match decision

Chosen GERS `bc94b934-44d8-4e64-a9f7-fa51cf0d4277` v4, score 90.0, dist 0.0 m,
area 825.1 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in-footprint, margin53.6 over 23.6m2 neighbour, area825.1m2; footprint T/L plan matches main block + perpendicular auditorium.
Anchor = footprint ring vertex-mean (-82.91019606, 32.06815214), never the NRHP point
(-82.91013115099997, 32.06816306800005). Identity confidence: high (score/name/point convergence).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -8°,
   u -15.4..19.3 m, v -20.1..17.2 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

5. Fix round (stage-5, judge largest discrepancy): tower raised to a distinct stage (eave 12.9 m) with steep pyramidal cupola to 17.4 m and arched tower windows, three tall entrance arches + larger columns/entablature, classroom windows enlarged/densified in regular groups with floor band.
   Regression check vs stage-3: changes are evidence-documented features only,
   window rhythm kept regular, no added complexity without evidence.

Heights eave 8.0 m / total 16.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.48, 0.27, 0.2, 1], ROOF [0.45, 0.46, 0.48, 1],
ACCENT [0.85, 0.82, 0.72, 1], texture brick. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary
panorama search returned no panoramas near the ambiguous McRae/Bacon sites and
was not used elsewhere — NPS text/photos were the evidence (text-only where
Photos PDF is a not-digitized placeholder, noted above).

## Judge reviews

# Judge review — 80001243 South Georgia College Administration Building

Independent judge j-ga7 (separate from sculptor), local only. Evidence: nomination
Section 7 text + Photos PDF pages in cache-ga7 (photo 1 front/side viewed; photo 2 is caption page); candidate.gltf rendered
with pipeline/render_gltf_png.py from both isometric sides (judge-render-80001243.png /
judge-render180-80001243.png in cache-ga7) and compared with the photo/text. Candidate
hash equals rounds/stage-3.gltf. Score order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Note: the PNG renderer ignores the wall baseColorTexture, so walls render tan;
materials are scored from the sculpt.py/README palette + texture type, not that tan.


Scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: the central tower with steep pyramidal cupola and the recessed arched, columned entrance — the building's identity in photo 1 — are not legible; tower reads as a low pyramid blob at the roof junction and windows are far too sparse
footprintProblem: none

Massing/roof: two-story main block plus perpendicular auditorium wing and hipped/tin roofs are broadly right, but the third-level attic/tower massing collapses into the roof. Openings/bays: photo 1 shows regular tall classroom windows in groups flanking the centre on both floors; renders show only a few small windows and blank auditorium walls (sealed auditorium windows explain some blankness, not the main block). Features: two entrance columns/three arches/balcony and steep cupola are missing or token; broken-off chimneys not readable. Materials/color: brick palette + grey tin roof plausible. Footprint fit: score 90 point-in-footprint, T/L plan matches main block + auditorium, margin large.
Regression/detail check: stage-3 refinement did not introduce irregular windows, but added complexity did not recover the tower/entrance silhouette; detail check — cupola must be a tall steep pyramid on a tower stage, not a roof cap; no signage documented; chimney stubs should not grow into full chimneys.

## Re-judge rj-ga7 (independent, separate from sculptor/fixer)
Evidence: Section 7 text + photos in cache-ga7 (text-only where Photos PDF is a not-digitized placeholder: wheeler/80001263, bacon/80000967); candidate.gltf rendered with pipeline/render_gltf_png.py both isometric sides and compared with evidence and rounds/stage-3.gltf. Candidate hash verified equal to rounds/stage-5.gltf. Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Renderer ignores wall baseColorTexture (walls tan); materials scored from palette/texture.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: central tower is a broad low pyramid versus the photo's narrow tower with steep pyramidal cupola, and overlapping roof planes still cross the main/auditorium junction
footprintProblem: none

Stage-5 raises a distinct tower stage with arched windows, three tall entrance arches, larger columns/entablature and denser regular classroom windows — clear gain over stage-3's pyramid blob and sparse openings. But tower proportions remain too wide/short against photo 1, recessed arched entrance/balcony is only partly legible at the facade edge, auditorium wing stays near-blank, and hip/gable roof planes overlap messily. Brick/tin palette right (texture ignored in render). Regression: window rhythm regular, no added complexity without evidence; chimneys token/broken-off as documented, no signage/spire confusion — cupola is pyramidal as documented, just under-steep.
