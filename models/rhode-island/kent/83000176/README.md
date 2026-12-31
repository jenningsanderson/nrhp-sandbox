---
nrhp_ref: '83000176'
name: Waterman, John R., House
state: rhode-island
county: Kent
city: Warwick
address: 100 Old Homestead Rd.
gers_id: 248f8926-e5bc-48c9-9228-7bb311803f77
overture_version: 4
status: held
lon: -71.39487178
lat: 41.72113753
eave_height_m: 6.2
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000176.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000176.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000176
sculpt: sculpt.py
anchor:
  lon: -71.39487178
  lat: 41.72113753
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000001dc70f9546d951c02b5ca0ee4ddc44406b0597d846d951c033816ca34bdc4440a1945a3945d951c0f135ba394bdc4440a13836f144d951c067bc08ae4ddc44409603e21a44d951c00858ab764ddc4440b4ee7ac443d951c06021736550dc444095a1855f45d951c00cad4ece50dc4440e8cdf28645d951c0d7570d784fdc444059839c9c46d951c0ae3484be4fdc44409a8933d046d951c0a3d4b9fd4ddc44401dc70f9546d951c02b5ca0ee4ddc4440
  bbox:
  - -71.3949491
  - 41.7210457
  - -71.3947612
  - 41.721216
publishable: false
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: ce5584a3-10fa-4059-a2ae-4a1535f0b721
  judge_agent: 4b26c7ad-2bae-4227-8160-356a2f4b1fab
  fix_agent: effee8a4-2df9-4189-899c-ff8f512ba226
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: one-of-several
---

# 83000176 — Waterman, John R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- ca.1800 Federal, rectangular 2.5-story gable-roofed timber-framed shingle-clad, paired brick interior chimneys, fieldstone foundation, side porch/sunroom, rear ell to two-car garage, barn NW. Five-bay south facade, central doorway fluted pilasters, Gothic-arch transom, consoles/shelf hood. Photo ph-3 south front: 5 bays both floors, sunroom left, paired chimneys; ph-1 interior parlor.

## Match decision

Chosen 248f8926 score29.0 dist11.0m area182.4 nearest <=25m, assumptive flagged; complex footprint (main south block + rear ell/garage NE + side sunroom W) converges in plan parts with text. Rejected 7ec7d8d6 (202.7m2 rectangle E, long axis NNE, neighbour), 47dda47d (115.9m2 N), b405560e (234.7m2 NE). Identity: assumptive, footprint merged/complex; main facade 8.3m in footprint is tight for five bays - flagged.
Chosen GERS 248f8926-e5bc-48c9-9228-7bb311803f77 (Overture version 4, score 29.0,
dist 11.0m, area 182.4m2). Anchor = footprint ring vertex-mean
(-71.39487178, 41.72113753), never the NRHP point (-71.39469320399996, 41.721288464000054).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 8.9m from 2.5 stories in photo; Overture h4.33 rejected as ML under-read of merged complex.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text.

5. Stage-5 fix (judge HELD 3.40): ell/garage split into lower ell (eave 3.2/ridge 4.6 m) + garage (2.7/4.0 m) with stepped junction, two-car north doors, ell side windows and west rear entrance; five south bays symmetrised about the central door (u=-0.65); sunroom continuous glazing band with mullions + hood consoles; walls weathered grey shingle, accent brick/fieldstone, window glass dark (roof material). Regression check vs stage-3: main massing/roof, paired chimneys, five-bay rhythm and footprint decomposition unchanged; windows remain regular rectangles, no new irregular complexity. Candidate = rounds/stage-5.gltf, rebuilt exit 0 and rendered; awaiting re-judge, no new score claimed.

## Judge reviews

# Judge review — 83000176 Waterman, John R., House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-kent-6 (ph-3 south front; ph-1 interior, ph-2/ph-4
captions), README, `sculpt.py`, and `judge-render.png` rendered from
`candidate.gltf` (= `rounds/stage-3.gltf`, md5 identical) with
`pipeline/render_gltf_png.py`. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit.

Final scores: 3.5/3.5/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: The rear ell/garage is modelled as a large, almost blank gabled block that competes with the main house, while the photographed five-bay south facade is squeezed into the footprint's 8.3 m main-block width
footprintProblem: partial

## Per-category justification

- Massing/roof 3.5/5: 2.5-story main block (u -4.8..3.5, v -9.7..-0.6,
  eave 6.2 m, ridge 8.9 m), lower rear ell/garage (u -0.5..7.8,
  v -1.3..8.8, eave 3.4 m) and west side sunroom (u -6.0..-4.8) match the
  documented rectangular gable-roofed house with side porch and rear ell to a
  two-car garage. Deductions: the ell/garage volume and its 5.2 m gable read
  as a second house/barn in the render, not a subordinate ell; the sunroom
  sits behind the south facade plane, so it does not read at the left of the
  facade as in ph-3.
- Openings/bays 3.5/5: South facade has five bays on both floors with central
  door and Gothic-arch transom, as photographed; east wall three bays both
  floors, west wall three upper windows, sunroom three windows. Deductions:
  bay spacing about the centre (u -0.65) is asymmetric (-3.6, -1.8, 1.1, 2.9)
  and tight for five bays; ell/garage has only three side windows and one
  wide north door, leaving large blank walls.
- Features 3/5: Paired interior chimneys, fluted-pilaster strips, shelf hood,
  Gothic transom, steps, cornice and foundation bands are present. Deductions:
  consoles are only the hood slab; sunroom glazing is three punched windows,
  not the continuous glazed sunroom in ph-3; no barn/carriage house (correctly
  not in the matched footprint, but the complex is incomplete as a property).
- Materials/color 3/5: Shingle-clad walls and dark roof are correct in
  principle. Deductions: wall colour (0.62,0.58,0.50) renders pale tan rather
  than weathered grey shingle; chimneys and fieldstone foundation band use
  near-black accent (0.16,0.15,0.14) instead of brick/stone.
- Footprint fit 4/5: In the sculpt UV frame (u at -10 deg) the footprint
  (u -6.0..7.8, v -9.7..8.8) is decomposed almost exactly into main block,
  sunroom and ell/garage rectangles. Deduction is identity, not shape: the
  match is assumptive/merged-complex (score 29.0, 11.0 m) and the 8.3 m main
  facade is tight for the documented five bays, as the README flags.

## Identity assessment

Assumptive nearest-footprint match, flagged as such; plan parts (main south
block + rear ell/garage + side sunroom) converge with the text, and rejected
neighbours are documented. No evidence this is the wrong building, but
identity is not confident and the merged garage inflates the model. Anchor
`verified: false` is appropriate.

## Regression/detail check

Stage 1 massing -> stage 2 openings/chimneys -> stage 3 bands/pilasters/hood:
no regression; windows stay regular rectangles, no irregular overlapping
complexity added. Silhouette detail: paired chimneys correct, no spire/finial
confusion; Gothic transom is a small arch, not over-modelled.

## Concrete fix instructions (fix round)

1. Subordinate the ell/garage: lower its eave/ridge, break it into ell +
   garage volumes, and add documented rear-entrance/window rhythm so it stops
   reading as a blank second house.
2. Symmetrise the five south bays about the central door within the 8.3 m
   facade and glaze the sunroom as a continuous band.
3. Recolour walls to weathered grey shingle and chimneys/foundation to
   brick/fieldstone grey-brown, reserving near-black for window glass.


## Re-judge — stage-5 (independent, did not sculpt)

Scored against prior JUDGE/README/`sculpt.py`, cache-kent-6 nomination
text/photos (84001880 text-only), `judge-render.png` (stage-3) and
`render.png` (stage-5; candidate.gltf md5 = rounds/stage-5.gltf).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category
order: massing/roof, openings/bays, features, materials/color, footprint fit.

Re-judge scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Sunroom still sits behind the south facade plane rather than reading at its left as in ph-3, and the five bays remain squeezed into the 8.3 m main-block width
footprintProblem: partial

Massing/roof 4: ell/garage split into stepped lower volumes (ridges 4.6/4.0 m) now subordinate to main house. Openings 3.5: south bays symmetrised about door, ell/garage fenestrated, but spacing tight and ell walls still sparse. Features 3.5: continuous sunroom glazing, hood consoles, paired chimneys; sunroom placement above. Materials 3.5: weathered grey shingle and brick/fieldstone accent replace pale tan/near-black. Footprint 4: decomposition exact; assumptive merged-complex identity remains flagged. Regression: no regression vs stage-3; main massing, chimneys and regular windows retained, added complexity evidence-based.
