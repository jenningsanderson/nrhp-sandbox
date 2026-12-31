---
nrhp_ref: '02000740'
name: Casa Grande Hospital
state: arizona
county: pinal
city: Casa Grande
address: 601 N. Cameron Ave.
gers_id: 89da2607-a0ea-4eb4-9dd1-9c3d5708d53a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.7478795
lat: 32.8789338
eave_height_m: 3.6
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000740.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000740.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000740
sculpt: sculpt.py
anchor:
  lon: -111.7478795
  lat: 32.8789338
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005ab2cf08dbef5bc06aad1ee681704040709dda74dfef5bc06adb300a827040404c3a257bdfef5bc0eeab17e87f704040374f1a0fdbef5bc0ee7d05c47f7040405ab2cf08dbef5bc06aad1ee681704040
  bbox:
  - -111.7480152
  - 32.8788991
  - -111.7477438
  - 32.8789685
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000740 — Casa Grande Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix (judge scores/verdict in JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

Casa Grande Hospital: Pueblo/Mission Revival adobe stucco, one story T-form (footprint is the long original wing; flanking later compound buildings not modelled), plain parapets with stepping motif and canales, diamond attic vents, small covered entry porch with tile roof and wood posts, entry centered framed by windows. Photo: long stucco facade, stepped parapet.

## Match decision

Chosen GERS `89da2607-a0ea-4eb4-9dd1-9c3d5708d53a` v1, score 39.6, dist 0.4 m,
area 181.6 m², sources OpenStreetMap, USGS Lidar.
score 39.6, dist 0.4m, area 181.6m2 within 1000-2000sqft; margin 9.8. Long 25.2x7.2m wing; T stem/compound additions absent from footprint, flagged.
Next candidate: 7c0f98e0-f8f4-4425-b6a1-b874bd2ca046 score 29.8 dist 10.2 m area 246.8 m².
Identity: identity_held: footprint may be original wing only.
Anchor = footprint ring vertex-mean (-111.7478795, 32.8789338), never the NRHP point [-111.74790814299996, 32.87897021400005].

## Model / stages / palette / heights

1. Massing: footprint decomposed into its actual rectangles/polygon on footprint
   axes (u at -1.1°), roof form per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows only on modelled walls; porches
   attached to those walls; defining porch/arch/tower/parapet features modelled legibly.
3. Refinement: parapet/coping/bands, documented chimneys only (none invented),
   brackets/canales/railings as documented; lettering not modelled.

5. Fix round (stage-5, addressing JUDGE.md largest discrepancy): Added documented 1939 T stem/back ward wing (7.2x6.6 m, size inferred, absent from footprint) with stepped parapets/canales, all five documented doors (entry, south, two north, back-wing), and true diamond attic vents replacing the disc. Regression: regular windows retained, no invented chimney/signage; footprint fit remains flagged too-small in JUDGE.md.

Palette WALL [0.88, 0.82, 0.72] texture stucco, ROOF [0.62, 0.28, 0.18], ACCENT [0.16, 0.18, 0.2]
— chosen to read as the documented material, not generic tan.
Heights eave 3.6 m / total 4.3 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason, evidence and match
decision; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 02000740 (Pinal, tranche az4-0)

Judge did not sculpt this model. Evidence: nomination Section 7 and Photos PDF from cache-az4-0, candidate.gltf rendered with pipeline/render_gltf_png.py, sculpt.py palette/features checked directly (renderer may view fronts from behind and shades walls tan; that was not scored as material).

Scores: 2.5/3.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: T-shaped plan is absent: model is only the long 25.2x7.2 m wing, with no T stem/1939 ward wing
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Pueblo/Mission adobe-stucco hospital: plain parapets with stepping motif, round canales, diamond attic vents, small tile entry porch on wood posts, centred entry framed by windows, 1/1 and 4/1 double-hung windows, doors on east/south/north/back wing. Model has centred porch/door, flanking windows, canales and stepped parapet blocks, but diamond vent is a single disc, side/back doors are missing, and massing is a plain long bar. README flags footprint may be original wing only; that is exactly the defect against Section 7's T form. Palette cream stucco/red tile in sculpt.py; black flat cap overstates asphalt roof.

## Regression / detail check
Stage-3 canales/stepped parapet documented, no over-complication; regular windows retained. Detail check: no chimney/signage invented, but diamond vent shape and T silhouette are wrong/missing.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: T stem/1939 ward wing is now present but its size is inferred outside the too-small original-wing footprint (identity_held)
footprintProblem: too-small

### Critique
Section 7 T-form now reads: long adobe-stucco wing plus back stem, stepped parapets, canales, tile entry porch on wood posts, centred entry, five documented doors and true diamond attic vents replace the stage-3 disc. Cream stucco/red tile palette is right; the near-black flat cap overstates the asphalt roof and some windows render as bowtie shards.

### Regression / detail check
Regression vs stage-3: T stem, doors and diamond vents are documented additions, no evidenced feature deleted and no invented chimney/signage; window rhythm stays regular apart from bowtie shard artefacts. Detail check: diamond vent shape fixed, stepped parapet/canales legible.
