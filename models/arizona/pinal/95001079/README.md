---
nrhp_ref: '95001079'
name: Rancho Solano
state: arizona
county: pinal
city: Catalina
address: 34145 S. Golder Dam Rd.
gers_id: b7b63f0f-4cc2-4bae-9bb5-15b2863018d6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.8484034
lat: 32.5670758
eave_height_m: 3.6
total_height_m: 4.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001079
sculpt: sculpt.py
anchor:
  lon: -110.8484034
  lat: 32.5670758
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000867fc7a64bb65bc01a4927b7924840404aac318d4bb65bc0257bdf5394484040b517d1764cb65bc037e6d07d94484040926f00474cb65bc0ca6b257497484040fd3f98254bb65bc053c5f940974840408ccc6d0c4bb65bc0f9bb77d498484040e43911b34db65bc0463f1a4e994840407f880d164eb65bc06dd1b82693484040867fc7a64bb65bc01a4927b792484040
  bbox:
  - -110.848516
  - 32.5669774
  - -110.8483306
  - 32.5671785
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001079 — Rancho Solano

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

Rancho Solano, Section 7 + photos: one-story stuccoed adobe Spanish Colonial Revival in U shape, 65'9 x 46'3 overall, landscaped courtyard with covered wood porch inside the U, low hip roof red clay tile overhanging 2 ft with exposed decorative wood corbels, 10-ft ceilings, east front entry through courtyard under porch.

## Match decision

Chosen GERS `b7b63f0f-4cc2-4bae-9bb5-15b2863018d6` v4, score 37.9, dist 2.1 m,
area 246 m², sources Microsoft ML Buildings, margin 37.9 over next
candidate (score 0.0, 106 m²).
awaiting judge. Anchor = footprint ring vertex-mean (-110.8484034, 32.5670758), never the NRHP point
(-110.84853539299996, 32.56701191600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at 83.9°,
   modelled extent 20.9×15.3 m, front -v), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.9, 0.84, 0.72, 1] / roof [0.68, 0.36, 0.24, 1] / accent [0.4, 0.3, 0.2, 1], texture stucco,
from the documented materials above (not generic tan). Heights eave 3.6 m /
total 5.4 m from nomination form, photo proportion and Overture height
None. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): per-wing low tile hip roofs (total 5.4->4.95 m) with 0.61 m overhang and corbels on all eaves, courtyard porch/entry legible, dense regular openings. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 95001079 Rancho Solano

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7/description + Photos PDF from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: U-shaped courtyard plan is covered by one huge hip roof slab; low red-tile hip roofs with 2 ft overhang and decorative corbels per wing are not resolved
footprintProblem: none

## Critique
Courtyard porch with posts, stucco walls and red tile palette match the Spanish Colonial Revival ranch in kind, footprint 246 m2 at 2.1 m is plausible vs 65'9x46'3 overall. Openings sparse, east entry through courtyard not legible, corbels absent, roof pitch/overhang exaggerated.

## Regression / detail check
Windows sparse; silhouette U/porch present but roof slab over-unified, no chimney/dormer/signage expected.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: per-wing low red-tile hip roofs still read as one slab with dark gaps over U courtyard; 2 ft overhang corbels and east entry through courtyard porch not legible
footprintProblem: none

### Critique
U-shaped stucco adobe plan, courtyard porch with posts, denser openings and red clay tile/stucco palette match Spanish Colonial Revival ranch in kind. Footprint 246 m2 at 2.1 m plausible vs 65'9x46'3 overall. Roof resolution/corbels keep it below pass.

### Regression / detail check
Regression/detail: roofs lowered/per-wing and openings densified vs stage-3, porch retained, no evidenced deletion. Dark bands/gaps between roof planes and token corbels are defects; no dormer/signage expected.
