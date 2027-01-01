---
nrhp_ref: '86001548'
name: Bally Blacksmith Shop
state: minnesota
county: cook
city: Grand Marais
address: Broadway and First Sts.
gers_id: 52da582d-28b9-4efa-b4e5-e8f6fae9f3d8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.3328552
lat: 47.75070835
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001548.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001548.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001548
sculpt: sculpt.py
anchor:
  lon: -90.3328552
  lat: 47.75070835
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c0fe356a4f9556c05f56725f18e04740315b57714f9556c0ddf3572316e047401b2895954b9556c02abfb10c16e04740aacb738e4b9556c0ac21cc4818e04740c0fe356a4f9556c05f56725f18e04740
  bbox:
  - -90.3329738
  - 47.7506729
  - -90.3327366
  - 47.7507438
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001548 — Bally Blacksmith Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Bally Blacksmith Shop, wood-frame wood-sided 1-storey gable roof about 23x46ft, SW false front, double-hung sash flanking central oversized strap-hinged double doors (team+wagon), small gabled dormer rear NW, brick chimney rear SE + metal stovepipe front, BILL BALLY BLACKSMITHING & WELDING REPAIRING sign. Photo looking SE viewed.

## Match decision

Chosen GERS `52da582d-28b9-4efa-b4e5-e8f6fae9f3d8` v2, score 21.9, dist 64.3 m,
area 134.0 m², sources OpenStreetMap. REJECT nearest 1198m2 merged/wrong; chosen name-matched Bally Blacksmith & Metal Shop 134m2 7.5x17.6 at 64.3m (point offset), identity by name+size.
Anchor = footprint ring vertex-mean (-90.33285520, 47.75070835), never the NRHP point [-90.33368163099999, 47.750348590000044].

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.5×17.6 m frame (u at 269°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 3.8 m / total 6.0 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 86001548 (mn20j, independent judge, not sculptor)

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: oversized strap-hinged double doors, flanking sash and BILL BALLY sign on false front are not legible
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Long wood-sided gable shop, SW false front, rear dormer, chimney/stovepipe and 134m2 name/size-convergent footprint are credible; front elevation in render is blank/diagonal and signage/door scale are missing.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
