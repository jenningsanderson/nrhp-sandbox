---
nrhp_ref: '82002331'
name: Point Farm
state: delaware
county: new_castle
city: Kirkwood
address: US 301 South
gers_id: fed1e185-5a53-446f-b79a-a8a0dcd76e67
overture_version: 2
status: held
lon: -75.7024203
lat: 39.55498408333333
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002331
anchor:
  lon: -75.7024203
  lat: 39.55498408333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002f617eb8f5ec52c0b7369e190ec74340400eefdef6ec52c0a382797e07c743402f336c94f5ec52c0df86bdf506c74340fa08a128f5ec52c0efd1d16009c7434090d4e70ff2ec52c09d35d31808c74340b4514255f1ec52c00cdf0c480cc743402f617eb8f5ec52c0b7369e190ec74340
  bbox:
  - -75.7025678
  - 39.5548999
  - -75.7022298
  - 39.5551178
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002331 — Point Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

"L"-shaped, two-story, five-bay, gable roof brick building with a three-bay gable roof wing to the rear. Corbelled caps terminate the two interior end chimneys... common bond... two-over-two sash... shuttered... central entrance, four panel door, three-light transom and side lights, broken pediment... one-story aluminum siding addition to the rear. Photos 15-16 + sketch map: main bar + rear ell at west end.

## Match decision

Top candidate, exact name, 1.7 m, but 410.8 m2 merged/oversize: main+ell+one-story rear addition in one L polygon; subdivided per sketch map/photos, anchor unverified. Chosen GERS fed1e185-5a53-446f-b79a-a8a0dcd76e67 v2, score 63.3,
dist 1.7 m, area 410.8 m2, Overture height 4.495919704437256,
name 'Point Farm', evidence ['dist 1.7m', "name-sim 1.00 'Point Farm'"]. NRHP point [-75.70233257999996, 39.554930882000065]
(never the anchor). Anchor = footprint ring vertex-mean
(-75.7024203, 39.55498408333333), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   chimneys/dormers/porches as documented.

Heights: eave 6.2 m, total 9.8 m. Main eave 6.2/ridge 9.3 m, chimneys 9.8 m from Photos 15-16 (two-story brick); Overture height 4.50 m not total.

## Uncertainties

Footprint likely oversize/merged (main length 23.9 m for five bays); subdivision inferred; anchor unverified. Unseen elevations follow the documented bay rhythm.

## Stage-5 fix (NF13)

Re-subdivided merged footprint at photographed scale, kept anchored and
deliberately not filling the polygon: main block 13.0x8.5 m (five bays at
~2.6 m spacing, was 23.9 m), ell 5.8x8.0 m, one-story rear addition
7.2x3.5 m. Columned gable porch replaced with flat broken-pediment entrance
surround (flush pilasters, entablature, two raking segments with centre
break and urn, Photo 15); shutters both facade floors. Render-checked
front and rear; candidate copied to `rounds/stage-5.gltf` (cmp identical).

## Judge reviews

# Judge — 82002331 Point Farm (separate critical judge, NJ13)

Final scores: 2.5/3.0/3.0/3.5/2.0 = 2.8
Verdict: HELD
Largest discrepancy: Merged/oversize 410.8 m2 footprint is subdivided by inflating every part — main block stretched to 23.9 m long for five bays (bay spacing ~4.8 m vs ~2-3 m in Photo 15), with a 7.0x13.5 m ell and 16.9 m rear addition.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: correct site/building (exact name, 1.7 m) but footprint is merged/oversize (main+ell+one-story rear addition in one L polygon) and the subdivision does not recover the photographed proportions; facade width:eave ratio in Photo 15 is far narrower than the model's 23.9:6.2.
Justification: Five-bay brick facade, centre door, shutters (lower facade only), two interior-end chimneys plus ell chimney, rear ell and one-story aluminium addition are nominally present, and brick palette is right. But massing scale is wrong throughout, entrance surround is built as a columned gable porch rather than the flat broken-pediment surround in the photo, and openings are stretched over the inflated length. Needs re-subdivision at photographed scale (accepting footprint mismatch) or a better footprint, not filling the merged polygon.

## Re-judge — stage 5 (separate judge, NR11)

Re-judge scores: 3.5/3.5/3.5/3.0/2.5 = 3.2
Verdict: HELD
Largest discrepancy: The merged 410.8 m2 footprint is still not filled — the re-subdivided model sits at photographed scale inside it — and the one-story rear addition is too small and brick-walled versus the long aluminium-siding addition spanning the rear in Photo 16.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: correct site/building (exact name, 1.7 m) but footprint remains merged/oversize (main+ell+rear addition in one L polygon).
Justification: Stage-5 fix verified in render (candidate = stage-5.gltf): main block reduced to 13.0 m for five bays (~2.6 m spacing, matching Photo 15 proportions), ell 5.8x8.0 m and rear addition shrunk, columned porch replaced by the flat broken-pediment surround with pilasters/entablature/urn, and shutters now on both facade floors — no regression, bay rhythm regular, brick palette [0.56,0.34,0.26] with dark roof correct. Held because footprint fit remains poor by design (photographed scale inside a merged polygon) and the aluminium-siding addition is neither long enough nor pale siding material, so materials stay at 3.0.
