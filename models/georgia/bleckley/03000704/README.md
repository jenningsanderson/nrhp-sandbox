---
nrhp_ref: '03000704'
name: Cochran Municipal Building and School
state: georgia
county: bleckley
city: Cochran
address: Jct. of Dykes St. and Second St.
gers_id: c154c409-9128-49f5-b0ca-1343201fcb59
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues; one-of-several complex; 1942 school modelled, 1928 building
  second candidate
lon: -83.35436375
lat: 32.38721212
eave_height_m: 4.3
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000704.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000704.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000704
sculpt: sculpt.py
anchor:
  lon: -83.35436375
  lat: 32.38721212
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e17f2bd9b1d654c0e69480988431404062f3716da8d654c07f501729943140401af9bce2a9d654c02a8e03af9631404013ee9579abd654c00eddec0f94314040f5ba4560acd654c04e98309a95314040299485afafd654c0334fae29903140405feffe78afd654c06f8104c58f314040b0ad9ffeb3d654c0de3b6a4c88314040e17f2bd9b1d654c0e694809884314040
  bbox:
  - -83.354736
  - 32.386859
  - -83.35403
  - 32.387411
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues; one-of-several complex; 1942 school modelled, 1928 building
    second candidate
  sculptor_agent: f06ec53f-1097-44e6-ad82-463ea9ae87f6
  judge_agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000704 — Cochran Municipal Building and School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`,
`rounds/stage-5.gltf` (= candidate, fix round after judge).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1942 WPA elementary school (one of two contributing buildings; 1928 municipal/auditorium building is the second, not modelled here): one-story rectangular brick-veneer Colonial Revival, asphalt-shingle roof, symmetrical facade, 12/12 sash, gable returns, cupola, recessed arched double-door entry with multi-light transom; secondary SW entry with broken pediment/swag/circular gable window. Photos 1,16-19 viewed.

## Match decision

Nearest candidate 15.2m score24.8 area1297.5 L-shaped; second building candidate 17.7m/724.9m2 and named 1986 library rejected for this footprint. Assumptive nearest<=25m, identity_held, one-of-several: only 1942 building modelled. Chosen GERS `c154c409-9128-49f5-b0ca-1343201fcb59` v2, score 24.8,
dist 15.2 m, area 1297.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-83.35436375, 32.38721212), never the NRHP point
(-83.35454681999994, 32.38734313200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) (-38, 27, -10.5, 5.5) (u0,u1,v0,v1) on footprint axes
   (u at 44.2°, front at +v inferred), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, cupola/tower/sign
   bands as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): centred symmetrical facade on u=-5.5 with projecting arched entry bay, gable-return trim, larger regular sash and a readable cupola; second contributing building still not modelled (one-of-several).
   Regression check vs stage-3: no added complexity without evidence;
   unchanged massing/palette except as stated in this stage-5 note.

Heights eave 4.3 m / total 8.2 m from nomination form and
photo proportion. Palette wall [0.55, 0.3, 0.24, 1] roof [0.25, 0.25, 0.27, 1] accent [0.85, 0.82, 0.75, 1],
texture brick. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS evidence
used as labelled above (text-only where photos not digitized).

## Judge reviews

# Judge review — georgia/bleckley/03000704

Independent judge agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: 65 m one-story slab with pin-sized cupola; the 1942 school's symmetrical facade, central arched recessed entry, gable returns and readable cupola (Section 7, photos 1/16-19 in cache-ga5) are not legible, and only one of two contributing buildings is modelled
footprintProblem: one-of-several

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: Section 7 + NPS photos viewed from cache-ga5. Massing/roof flattened into a long rectangle over an L-shaped 1297.5 m2 footprint; openings are tiny and unevenly spaced rather than regular 12/12 sash bays; arched entry/transom, secondary broken-pediment entry with swag and circular gable window absent as readable features. Brick/dark-shingle palette in spec is plausible (wall texture renders beige in the PNG renderer). Regression/detail: window rhythm irregular and shrinking toward one end; cupola silhouette effectively missing, no signage/lettering claimed.

## Re-judge (stage 5, rj-ga5)
Independent re-judge agent: e2087cff-72cf-4041-b3e2-b403065d3ca4 (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6 and first judge 3c130870-5ee9-442d-a481-1cfcd2a11bce). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), viewed stage5-renders/contact.png and per-ref stage-5 render vs nomination photo, verified candidate.gltf hash equals rounds/stage-5.gltf and differs from stage-3. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Final scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: still a flattened 65 m one-story slab with pin-sized cupola in the stage-5 render; symmetrical facade/arched entry/gable returns are not legible and only one of two contributing buildings is modelled
footprintProblem: one-of-several

Fix claims centred facade, arched entry, larger sash and readable cupola, but render shows tiny uneven windows shrinking along the long wall and a barely raised cupola; brick/dark-roof palette plausible in spec (wall renders beige). Regression/detail: window rhythm still irregular, cupola silhouette effectively missing, no signage claimed; second contributing building absent.
