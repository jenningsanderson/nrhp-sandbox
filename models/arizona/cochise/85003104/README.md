---
nrhp_ref: '85003104'
name: US Post Office and Customs House--Douglas Main
state: arizona
county: cochise
city: Douglas
address: 601 Tenth St.
gers_id: 5c097523-e780-4fd0-81b6-03fe0a502cd7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.55330653
lat: 31.34477521
eave_height_m: 7.6
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003104.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003104.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003104
sculpt: sculpt.py
anchor:
  lon: -109.55330653
  lat: 31.34477521
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000572a03626d635bc07f3ad4a535583f4013680b6366635bc0d93d1e9f35583f407214200a66635bc0850b790437583f40c0f6820566635bc0dc0253173a583f40b448c96166635bc0dc0253173a583f405529876066635bc0fc4dcd8a4d583f40000b4f9e68635bc026cd7a8c4d583f40ca6aba9e68635bc099805f2349583f401d4cd41c6a635bc099805f2349583f4053ec681c6a635bc0032be2cf4b583f4076bfaf366b635bc02daa8fd14b583f4076bfaf366b635bc05bb22ac24d583f402dab55606d635bc08531d8c34d583f40572a03626d635bc07f3ad4a535583f40
  bbox:
  - -109.5535512
  - 31.3445682
  - -109.5531019
  - 31.3449366
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003104 — US Post Office and Customs House--Douglas Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Brick post office/customs house with stone trim: 7-bay central portion articulated by flat brick pilasters with concrete Tuscan bases/capitals, end wings tied by horizontal stone entablature, concrete cornice band and base band, plaques above doors/windows, raised entry steps. Photos 1-5 viewed.

## Match decision

Chosen GERS `5c097523-e780-4fd0-81b6-03fe0a502cd7` v2, score 36.1, dist 3.9 m,
area 1572.5 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Score 36.1 dist 3.9m area 1572.5m2; footprint deeper than historic front block (rear additions/merged), modelled front block + lower rear wing within footprint.
Anchor = footprint ring vertex-mean (-109.55330653, 31.34477521), never the NRHP point
(-109.55330186999998, 31.344912333000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 40.7×42.7 m on footprint axes
   (u at -90.1°, offset (2.5,-1.9) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): rear wing cut back and narrowed so the 7-bay pilastered front dominates (merged-footprint rear omitted); larger front openings with concrete plaques, Tuscan pilaster bases/capitals, entablature; side/rear openings on modelled walls only (were on bbox). Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 7.6 m / total 8.7 m from nomination form and photo proportion.
Wall [0.62, 0.42, 0.34, 1], roof [0.45, 0.42, 0.4, 1], accent [0.88, 0.84, 0.76, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 85003104 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: merged/oversize footprint becomes a huge flat-roofed rear block, dwarfing the 7-bay pilastered front
footprintProblem: merged

## Critique
Brick/stone palette, pilasters, entablature/cornice/base bands, raised steps and tall front openings are present in code. In render front articulation is at the edge and barely legible, end wings/plaques/Tuscan capitals are token, rear additions dominate massing.

## Regression/detail check
Pilaster/window rhythm is regular, no invented signage; regression is massing complexity from merged footprint, not ornament invention.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: rear merged-footprint block still reads as a large flat-roofed slab behind the 7-bay pilastered front
footprintProblem: merged

### Critique
Rear wing cut back/narrowed so the pilastered front with larger openings, plaques, Tuscan bases/capitals, entablature/cornice/base bands and raised steps dominates more than stage-3. Brick renders pale, end wings/plaques token, and merged/oversize footprint fit remains low.

### Regression/detail check
Cut-back is a simplification toward documented front, no unevidenced complexity; front openings regular 7-bay rhythm, no signage/statue issue.
