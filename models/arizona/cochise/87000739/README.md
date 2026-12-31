---
nrhp_ref: '87000739'
name: Mee, Joe, House
state: arizona
county: cochise
city: Willcox
address: 265 W. Stewart
gers_id: 654b1860-fcda-430c-a2a8-9373a1dda112
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.83368703
lat: 32.25496711
eave_height_m: 3.5
total_height_m: 5.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000739.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000739.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000739
sculpt: sculpt.py
anchor:
  lon: -109.83368703
  lat: 32.25496711
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001861e52b5c755bc0ab63f08ba6204040f4c9e59a5d755bc0a2855f45a120404013a4ada55b755bc049884dbf9f2040404ea8f11c5b755bc08acdc7b5a120404073709f0b59755bc0135be619a020404091a3ef2458755bc0dcf3fc69a32040401861e52b5c755bc0ab63f08ba6204040
  bbox:
  - -109.8338382
  - 32.2548751
  - -109.8335049
  - 32.2550826
publishable: false
footprint_problem: merged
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

# 87000739 — Mee, Joe, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Ca.1920 Craftsman Bungalow, adobe/stucco, documented 40x30ft, off-centre entry, open porch with plain posts and gabled roof/wood-shingle pediment, front gable + side roof in photo, 1930s rear addition and guest house/garage not modelled. Inventory form + photo; Text is resubmission sheet only.

## Match decision

Chosen GERS `654b1860-fcda-430c-a2a8-9373a1dda112` v4, score 90.0, dist 0.0 m,
area 403.5 m², name None, sources ['Microsoft ML Buildings']. Score 90 point-in-footprint area 403.5m2; footprint merged with rear addition/guest house, modelled documented 12.6x9.4m main house within footprint, merged flag.
Anchor = footprint ring vertex-mean (-109.83368703, 32.25496711), never the NRHP point
(-109.83372008999999, 32.25489385800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 12.6×9.4 m on footprint axes
   (u at 155.4°, offset (-1.9,0.7) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): cross-gable roofs lowered/subordinated (total 5.25m, smaller overhangs); gabled porch pediment enlarged over off-centre entry with plain posts and pediment disc; regular front openings plus gable window. Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 3.5 m / total 5.25 m from nomination form and photo proportion.
Wall [0.92, 0.88, 0.79, 1], roof [0.4, 0.36, 0.32, 1], accent [0.48, 0.4, 0.32, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 87000739 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: cross-gable roofs are oversized/messy and swallow the off-centre entry and gabled porch pediment
footprintProblem: merged

## Critique
Documented 40x30 ft adobe/stucco bungalow modelled within merged footprint (rear addition/guest house omitted), front gable/side roof, open porch on plain posts and stucco palette match inventory photo. Openings sparse/irregular in render, porch pediment not clearly readable.

## Regression/detail check
Porch/chimney-free silhouette is documented, no signage invented; window regularity and roof-plane regression are the detail failures.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: gabled porch pediment over the off-centre entry is small/not clearly readable and cross-gable roofs still swallow the bungalow
footprintProblem: merged

### Critique
Roofs lowered/subordinated (total 5.25m), porch pediment enlarged with plain posts/disc, regular front openings and gable window added; documented 40x30ft adobe/stucco house modelled within merged footprint (rear addition/guest house omitted). One side opening renders as an irregular diamond and openings remain sparse.

### Regression/detail check
Roof lowering is not a regression; front windows regular but side opening irregularity is a detail defect, pediment silhouette present, no signage/chimney issue.
