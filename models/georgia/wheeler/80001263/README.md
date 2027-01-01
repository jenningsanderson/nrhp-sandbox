---
nrhp_ref: '80001263'
name: Wheeler County Courthouse
state: georgia
county: wheeler
city: Alamo
address: Pearl St.
gers_id: cf6b7793-cc61-4bd2-a6ec-f9581c1444af
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.78225105
lat: 32.14817643
eave_height_m: 8.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001263
sculpt: sculpt.py
anchor:
  lon: -82.78225105
  lat: 32.14817643
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e1fd028b0db254c0336e6aa0f91240405d13776110b254c0d85eb0c0fc1240409d83674213b254c05f5be443f5124040216ef36b10b254c025abc722f2124040e1fd028b0db254c0336e6aa0f9124040
  bbox:
  - -82.7824255
  - 32.1480144
  - -82.7820766
  - 32.1483384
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

# 80001263 — Wheeler County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1917 Neoclassical brick courthouse, essentially rectangular, step-pyramidal massing, two stories, central square section projects front/rear rises above with high stone parapet and hipped roof with secondary parapet, front and end pedimented porticoes with four Corinthian stone columns, brick corner pilasters, cornices at two levels, light spandrel panels on dark brick. Photos PDF not-digitized placeholder; text-only, bay count inferred.

## Match decision

Chosen GERS `cf6b7793-cc61-4bd2-a6ec-f9581c1444af` v2, score 115.0, dist 0.0 m,
area 587.1 m², sources OpenStreetMap, Microsoft ML Buildings. score115 point-in-footprint name-sim1.00, margin100, area587.1m2 rotated rectangle 30.4x19.6m.
Anchor = footprint ring vertex-mean (-82.78225105, 32.14817643), never the NRHP point
(-82.78224153699995, 32.14804982800007). Identity confidence: high (score/name/point convergence).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 58°,
   u -15.3..15.2 m, v -10.0..10.0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

5. Fix round (stage-5, judge largest discrepancy): central section given a high stone parapet ring and secondary parapet on the raised hipped roof (total 12.4 m), front/end porticoes pedimented, cornices/spandrels/corner pilasters in stone trim; text-only label retained.
   Regression check vs stage-3: changes are evidence-documented features only,
   window rhythm kept regular, no added complexity without evidence.

Heights eave 8.0 m / total 11.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.42, 0.24, 0.18, 1], ROOF [0.32, 0.32, 0.34, 1],
ACCENT [0.88, 0.85, 0.76, 1], texture brick. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary
panorama search returned no panoramas near the ambiguous McRae/Bacon sites and
was not used elsewhere — NPS text/photos were the evidence (text-only where
Photos PDF is a not-digitized placeholder, noted above).

## Judge reviews

# Judge review — 80001263 Wheeler County Courthouse

Independent judge j-ga7 (separate from sculptor), local only. Evidence: nomination
Section 7 text + Photos PDF pages in cache-ga7 (text-only — Photos PDF is a not-digitized placeholder; judged against the thematic nomination description, bay count inferred); candidate.gltf rendered
with pipeline/render_gltf_png.py from both isometric sides (judge-render-80001263.png /
judge-render180-80001263.png in cache-ga7) and compared with the photo/text. Candidate
hash equals rounds/stage-3.gltf. Score order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Note: the PNG renderer ignores the wall baseColorTexture, so walls render tan;
materials are scored from the sculpt.py/README palette + texture type, not that tan.


Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: central square section's high stone parapet and hipped roof with secondary parapet do not read — centre roof is a messy overlap of hip planes and portico pediments are flat slabs
footprintProblem: none

Massing/roof: essentially rectangular two-story step-pyramidal massing is attempted and the centre rises, but parapet walls that define the step-pyramidal form are missing. Openings/bays: regular inferred two-story rhythm; light spandrel panels on dark brick barely read. Features: front and end portico columns are present (four Corinthian stone columns claimed), but pediments, corner brick pilasters and cornices at two levels are weak/token. Materials/color: dark brick + light trim palette plausible for the description. Footprint fit: score 115, point-in-footprint, name-sim 1.00, rotated rectangle 30.4x19.6 m matches.
Regression/detail check: window regularity holds; silhouette error is the central parapet/hip junction, not ornament — fix that before adding detail; no signage/dormers documented. Text-only label must stay.

## Re-judge rj-ga7 (independent, separate from sculptor/fixer)
Evidence: Section 7 text + photos in cache-ga7 (text-only where Photos PDF is a not-digitized placeholder: wheeler/80001263, bacon/80000967); candidate.gltf rendered with pipeline/render_gltf_png.py both isometric sides and compared with evidence and rounds/stage-3.gltf. Candidate hash verified equal to rounds/stage-5.gltf. Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Renderer ignores wall baseColorTexture (walls tan); materials scored from palette/texture.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: central raised section's hipped roof still reads as a tilted overlapping slab inside its parapet frame, and half the long elevation is blank (text-only evidence, bay count inferred)
footprintProblem: none

Stage-5 adds the high stone parapet ring + secondary parapet, pedimented front/end porticoes with Corinthian columns, cornices/spandrels/corner pilasters in stone trim — addressing stage-3's flat-slab pediments. Step-pyramidal massing now reads, but centre roof geometry remains messy and windows cluster on one half of the long facade with spandrel blocks floating between floors. Dark brick/light stone palette plausible for text-only evidence (Photos PDF not digitized). Regression: no undocumented complexity, window rhythm regular where present; no dormers/chimneys/signage documented or added.
