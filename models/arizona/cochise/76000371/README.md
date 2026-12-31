---
nrhp_ref: '76000371'
name: Gadsden Hotel
state: arizona
county: cochise
city: Douglas
address: 1046 G. Ave.
gers_id: 0f49b7b6-704a-41b5-bd9a-57a34dc03fdd
overture_version: 1
status: finished
held_reason: null
lon: -109.55492179
lat: 31.34521864
eave_height_m: 16.2
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000371.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000371.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000371
sculpt: sculpt.py
anchor:
  lon: -109.55492179
  lat: 31.34521864
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007315e69887635bc0ab645b6155583f40e847687080635bc06975cd3f55583f4095490d6d80635bc0b84fd88f5e583f40036674f684635bc0d6c4a7a55e583f404527f0f384635bc0ba980b0165583f407d1e488380635bc0c6a2e9ec64583f402920ed7f80635bc05d5d047c6d583f40447a408f87635bc075cde49b6d583f407315e69887635bc0ab645b6155583f40
  bbox:
  - -109.5551512
  - 31.3450508
  - -109.5547135
  - 31.3454225
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000371 — Gadsden Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

5-story (plus basement) Gadsden Hotel, Trost & Trost, light masonry block on corner of 11th & G Ave, front faces east, regular upper window bays, ground-floor storefronts with awning/marquee, parapet cornice, rooftop HOTEL GADSDEN sign. Photos 1-3 viewed.

## Match decision

Chosen GERS `0f49b7b6-704a-41b5-bd9a-57a34dc03fdd` v1, score 50.8, dist 10.9 m,
area 1406.9 m², name 'The Gadsden Hotel', sources ['OpenStreetMap']. Named 'The Gadsden Hotel' score 50.8 dist 10.9m area 1406.9m2; modelled main block within L-shaped footprint.
Anchor = footprint ring vertex-mean (-109.55492179, 31.34521864), never the NRHP point
(-109.55465928499996, 31.345505006000053).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 38.0×36.0 m on footprint axes
   (u at -0.3°, offset (-0.9,2.0) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): near-square block replaced by U-plan wings following the footprint polygon notch (main floor square, upper floors U-shaped); regular window grid on outer and courtyard wing walls only; marquee on both east wing fronts, rooftop sign retained unlettered. Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 16.2 m / total 17.6 m from nomination form and photo proportion.
Wall [0.86, 0.8, 0.7, 1], roof [0.45, 0.42, 0.4, 1], accent [0.35, 0.3, 0.26, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 76000371 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: L-shaped footprint is filled by a near-square 38x36m block, flattening the hotel's corner massing and regular facade bays
footprintProblem: complex

## Critique
5-storey light-masonry block, parapet/cornice bands, ground awning/marquee, rooftop sign slab and regular upper window grid in code match photos in kind. In render most windows are occluded/sparse, sign has no lettering, storefront rhythm is weak, and square plan loses east-front/corner emphasis.

## Regression/detail check
Window grid is regular in specification (no irregular regression); signage slab is documented but unlettered, no invented chimneys/dormers.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: rooftop sign is an unlettered slab and ground-floor storefront rhythm under the marquee is weak
footprintProblem: complex

### Critique
U-plan wings now follow the footprint notch instead of a near-square block, with regular upper window grid on outer/courtyard walls, marquee on both east wing fronts, parapet/cornice bands and light-masonry palette matching photos. One wing side wall is largely blank and HOTEL GADSDEN lettering is absent.

### Regression/detail check
U-plan is footprint-evidence-based, no regression; window grid regular, sign silhouette present without lettering, no chimney/dormer issue.
