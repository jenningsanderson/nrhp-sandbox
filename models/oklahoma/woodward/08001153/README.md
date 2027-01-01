---
nrhp_ref: 08001153
name: Woodward Theater, The
state: oklahoma
county: woodward
city: Woodward
address: 818 Main
gers_id: 4e14fa32-daad-48ce-95b3-1e5d992ce04b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.38919552
lat: 36.4378961
eave_height_m: 8.6
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001153.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001153.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001153
sculpt: sculpt.py
anchor:
  lon: -99.38919552
  lat: 36.4378961
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009cec551ae7d858c0abca63720f38424070784144ead858c028486c770f384240f9163147ead858c04845ad7a0a384240a7abe05ce8d858c0f54652770a3842407d2c335be8d858c0b2c11d030d384240c56b031ce7d858c0884270010d3842409cec551ae7d858c0abca63720f384240
  bbox:
  - -99.3892992
  - 36.4378194
  - -99.3891054
  - 36.437972
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.0
  - 1.0
  footprint_fit: 1.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08001153 — Woodward Theater, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): regular enlarged 3x3 second-floor windows with stone sills/lintels, pilasters with capitals, storefronts, stepped central parapet with scroll brackets/cornice/frieze discs, marquee slab+fascia and bordered blade sign, stage-house pilasters/windows; addressing judge largest discrepancy (facade/parapet unreadable, blank stage house). Partial/too-small footprint unchanged - controlling defect remains.
Status held: awaiting independent judge; stage-5 fix candidate awaiting re-judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1929 two-story brick Italian Renaissance theater 48x150ft, facade south, center facade rises above roofline with scroll brackets, central entry + storefronts either side (replacement metal/glass, plate glass, ceramic tile first floor), second floor three sets of three 2/2 windows stone sills/lintels, brick pilasters stone capitals, flat roof behind brick/stone parapet rising center with stone brackets/cornice/frieze stone flowers, large metal/neon marquee parallel between floors + perpendicular 'Woodward' blade sign center, east/west solid red brick concealed, north stage house rises above neighbours, metal doors rear corners. Color Photos 1-2 viewed.

## Match decision

Chosen GERS `4e14fa32-daad-48ce-95b3-1e5d992ce04b` v4, score 38.9, dist 1.1 m,
area 232.4 m², sources Microsoft ML Buildings. score 38.9, dist 1.1m, margin 24.3; but 17.4x16.9m L footprint (232m2) is only front portion of documented 14.6x45.7m/668m2 building - partial footprint flagged, north candidate 1056m2 merged rejected as chosen GERS. Modelled front block + taller rear volume within footprint.
Anchor = footprint ring vertex-mean (-99.38919552, 36.43789610), never the NRHP point
(-99.38931121799999, 36.43792496300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower/dome massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/marquee/signage/chimneys as
   documented; lettering not modelled.

Heights eave 8.6 m / total 12.0 m from nomination storeys and
photo proportion (see sculpt.py SPEC note). Palette wall [0.74, 0.62, 0.44],
roof [0.36, 0.34, 0.33], accent [0.62, 0.16, 0.14], texture brick.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 08001153 Woodward Theater, The

Scores: 2/2/3/3/1 = 2.20
Verdict: HELD
Largest discrepancy: footprint is only the front portion of the documented 48x150 ft theater, so the stage house is a blank oversized block and the south facade's three-by-three windows, storefronts and parapet do not read
footprintProblem: too-small

Independent judge (separate from sculptor), cache-ok1-0. Compared candidate.gltf render
(render-judge-08001153.png in cache) against cached NPS nomination Section 7 text and
Photos sheet. Score order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Materials scored
from documented palette/texture in sculpt.py/README where the render washes wall
texture to tan.

Marquee and red perpendicular blade sign are the right identity features and brick palette is plausible, but sign/marquee geometry is garbled, central raised parapet with scroll brackets/cornice/frieze is absent, and pilasters/storefront tile are not legible. The 232 m2 footprint versus documented ~668 m2 is the controlling defect. Regression/detail: regularize the nine second-floor windows and storefronts; blade sign must stay a sign, not a red slab.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/2.5/3/3/1 = 2.40
Verdict: HELD
Largest discrepancy: footprint is only front portion of documented 48x150 ft theater (232 m2 vs ~668 m2); stage house blank oversized block, 3x3 windows/storefronts/parapet still garbled
footprintProblem: too-small
Re-judge (separate): stage-5 render vs cached NPS photo/Section 7 (cache-ok1-0). Blade sign/marquee thinner and more sign-like. Regression vs stage-3: red rectangles on stage-house side wall are unevidenced complexity; sign must stay a sign, not slab.
