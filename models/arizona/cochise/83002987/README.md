---
nrhp_ref: '83002987'
name: Norton, John H., and Company Store
state: arizona
county: cochise
city: Willcox
address: 180 N. Railroad Ave.
gers_id: 95c53152-67e7-4c02-8a2e-9f5e0297639b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.83089388
lat: 32.25312735
eave_height_m: 4.3
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002987.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002987.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002987
sculpt: sculpt.py
anchor:
  lon: -109.83089388
  lat: 32.25312735
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000ccfcb49b2a755bc0f596170566204040c4ce143a2f755bc0942012746a204040db80745630755bc0cb87fb2367204040531333b12f755bc0e916708566204040e4ae14b82b755bc02dfe00b562204040ccfcb49b2a755bc0f596170566204040
  bbox:
  - -109.8310753
  - 32.2530123
  - -109.8307256
  - 32.2532487
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002987 — Norton, John H., and Company Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Large single-story adobe commercial store (documented 84x100ft) with 2-story dwelling (20x60ft) at rear under corrugated-tin gable; continuous storefront, three-bay display windows/transoms flanking recessed central entry plus two more storefronts, stepped pressed-metal parapet/boomtown vestige, flat awning on struts/posts. Photos 1-4 viewed.

## Match decision

Chosen GERS `95c53152-67e7-4c02-8a2e-9f5e0297639b` v1, score 38.3, dist 1.7 m,
area 392.0 m², name 'Willcox Commercial', sources ['OpenStreetMap']. Score 38.3 dist 1.7m, named 'Willcox Commercial' in Overture, area 392.0m2; footprint 30.5x12.9m is partial vs documented depth, merged/partial flag.
Anchor = footprint ring vertex-mean (-109.83089388, 32.25312735), never the NRHP point
(-109.83077006299999, 32.25315265000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 30.5×12.9 m on footprint axes
   (u at -29.4°, offset (-0.7,0.0) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): depth extended to documented 84x100ft with rear 2-storey dwelling 60x20ft; continuous display windows + transoms and recessed central entry on modelled front; stepped parapet and flat awning retained. Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 4.3 m / total 6.6 m from nomination form and photo proportion.
Wall [0.87, 0.8, 0.68, 1], roof [0.58, 0.56, 0.54, 1], accent [0.42, 0.36, 0.3, 1], texture adobe.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 83002987 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: partial 30.5x12.9m footprint truncates documented 84x100 ft store depth, compressing store plus rear 2-storey dwelling
footprintProblem: too-small

## Critique
Adobe store, stepped pressed-metal parapet, flat awning on posts, storefront attempt and rear dwelling gable match photos in kind. But depth is partial, three-bay display/transom rhythm and recessed entry are not legible in render, roof reads as flat slab.

## Regression/detail check
Parapet/awning silhouette documented, no signage invented; openings are regular but too sparse for continuous storefront.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: continuous storefront/display-window rhythm is on the far side and not legible; the flat roof slab dominates the extended depth
footprintProblem: too-small

### Critique
Depth extended to documented 84x100ft with rear 2-storey dwelling, stepped pressed-metal parapet, flat awning and recessed entry/display windows in code. In render the store reads as a roof slab with sparse side openings, transom rhythm is unverifiable, and the partial footprint remains too small for the documented building.

### Regression/detail check
Extension is documented, no added complexity; side windows regular but sparse, parapet/awning silhouette present, no signage lettering.
