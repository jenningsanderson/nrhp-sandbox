---
nrhp_ref: '00001678'
name: "Deering, Nathaniel Cobb and Lucetia Baily, House"
state: iowa
county: Mitchell
city: Osage
address: "903 State St."
gers_id: 287852ca-94f5-43f6-a0cc-80b3799a3f9f
status: held
held_reason: "Below bar (mean 2.80, fit 1.5): stage-5 regularised tall windows, but 48.3 m2 GERS fragment cannot root documented house (footprint_problem too-small); enclosed west porch of 12 windows and 1994 garage still do not read."
footprint_problem: too-small
lon: -92.813989425
lat: 43.2846556
eave_height_m: 7.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001678.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001678.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001678
  nomination_digitized: true
quality:
  verdict: HELD
  mean: 2.80
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 1.5}
  footprint_fit: 1.5
  footprint_problem: too-small
  held_reason: "Below bar (mean 2.80, fit 1.5): stage-5 regularised tall windows, but 48.3 m2 GERS fragment cannot root documented house (footprint_problem too-small); enclosed west porch of 12 windows and 1994 garage still do not read."
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W3-17/18; agent e1ac48b1-f99a-41bf-b914-a53410eeee92"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.813989425
  lat: 43.2846556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000008f0bbdb4173457c0ea0b7ca070a44540a0fd4811193457c00e863aac70a445407079ac19193457c0a49300906ea445409527b5bc173457c0801942846ea445408f0bbdb4173457c0ea0b7ca070a44540
  bbox:
  - -92.814032
  - 43.2846227
  - -92.8139469
  - 43.2846885
publishable: false
---

# 00001678 - Deering, Nathaniel Cobb and Lucetia Baily, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(+openings/features), `stage-3.gltf` (+materials/refinement, = candidate).
Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with
the evidence. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in.

## Evidence and match

Late Victorian brick (stucco-covered) house fronting south to State St at Ninth St corner: 1882 two-story south section, roof pitched on all four sides peaking in middle, south portico with replaced square columns, original tall windows, bracket 'knees' below eaves, limestone foundation; 1887 1.5-story north section with enclosed west porch of 12 double-hung windows under gently sloped roof, gable over west entrance with decorative tin insert, east/west gabled dormers; 1994 matching stucco garage north (modelled low, north-west). Photos viewed (southwest view).

Footprint: Overture 2026-12-16.0 GERS `287852ca-94f5-43f6-a0cc-80b3799a3f9f` v4,
48.3 m2, match score 30.8, distance 9.2 m.
Anchor is the footprint ring vertex-mean (-92.813989425, 43.2846556),
embedded in `sculpt.py` as FOOTPRINTS + WKB. Nomination digitized at NPS
pdfhost: true.

## Stages

- Stage 1: footprint-rooted massing and roof forms as documented above.
- Stage 2: openings, doors, porch/tower/entrance features and bay rhythm.
- Stage 3: materials/colors, foundation/cornice/stringcourse bands,
  brackets/lintels/crosses and other refinement; candidate for judging.

## Status

**Held pending independent judge.** Held pending independent judge and identity/footprint verification: index GERS is a 48.3 m2 fragment (score 30.8, 9.2 m, assumptive nearest) far smaller than the documented house, so the bespoke massing extends well beyond the outline; footprint_problem too-small. No quality scores are
claimed by the sculptor.

## Re-Judge — stage 5, 2026-12-31 Iowa W3-17/18 (independent, did not sculpt)

Agent: e1ac48b1-f99a-41bf-b914-a53410eeee92. Scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 1.5; mean 2.80. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: too-small. publishable: false. Evidence: fresh render of rounds/stage-5.gltf (candidate md5-identical where present; render.png on disk is stale stage-3) vs NPS nomination Text/Photos evidence in README/JUDGE.md (cache-first; not-digitized refs on labelled substitute evidence). No sculpt/index/JUDGE edits; README only.

Fresh stage-5 render (candidate = rounds/stage-5.gltf, md5-verified): tall windows now regular rectangles, south portico, hip roofs and a gabled dormer read; bow-tie shards fixed. But massing remains one boxy merged mass, the signature enclosed west porch (12 double-hung windows, gabled west entrance) and 1994 garage do not read, and footprint fit is unchanged at 1.5 — the 48.3 m2 assumptive-nearest fragment cannot root the documented house. Regression/detail: openings regularity fixed, no new unevidenced ornament. Fix: rematch/verify footprint first, then rebuild porch/garage.
