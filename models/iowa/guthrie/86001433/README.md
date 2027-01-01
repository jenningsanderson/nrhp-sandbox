---
nrhp_ref: '86001433'
name: Octagon Barn, Richland Township
state: iowa
county: Guthrie
city: Jamaica
address: Off IA 141
gers_id: 655f211a-7ade-4bad-8de8-95584519e0b5
status: held
held_reason: "independent re-judge mean 3.20 below bar / footprint wrong-shape; see JUDGE.md Re-Judge"
footprint_problem: wrong-shape
lon: -94.336382
lat: 41.8231895
eave_height_m: 7.0
total_height_m: 10.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001433.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001433.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001433
quality:
  verdict: HELD
  score: 3.20
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.0}
  footprint_fit: 2.0
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-7 stage-5 HELD; see JUDGE.md Re-Judge"
  footprint_problem: wrong-shape
  held_reason: "independent re-judge mean 3.20 below bar / footprint wrong-shape; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.336382
  lat: 41.8231895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12.json (geometry supplied for wave)
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000ccb6d3d6889557c0603e59315ce9444062821abe859557c08fc2f5285ce944407ac4e8b9859557c0bdaab35a60e94440e4f8a1d2889557c08d26176360e94440ccb6d3d6889557c0603e59315ce94440
  bbox: [-94.33647918701172, 41.823123931884766, -94.33627319335938, 41.82325744628906]
publishable: false
---

# 86001433 - Octagon Barn, Richland Township

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement, judged HELD), `stage-5.gltf` (fix round =
candidate, held pending re-judge). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. Regular strip-built windows throughout (no bowtie/X openings); wall
material carries `baseColorFactor`. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Status: **held, independent-judged HELD at stage 3; stage-5 fix done, held pending re-judge**. Nomination fetched cache-first (not in iowa nps-cache;
sequential paced fetch, no 429) and Section 7 read, photos viewed as noted
below; Mapillary not needed.

## Evidence (nomination description read; photos viewed)

1881 Coffin-type octagon barn, approximately 70 ft diameter, 28 ft on a side, bank-barn style with drive to loft floor, modified hip roof, wood shingles, cupola missing, horizontal sawed wood exterior, heavy-timber interlocking frame, stone foundation, general-purpose barn. 1979 east-view photo: tall dark horizontal siding, white corner boards, tall narrow white-trimmed loft windows, small square lower windows, broad modified-hip roof rising to a small flat top (cupola missing).

## Match decision / footprintProblem

Index candidate kept for identity (point in footprint, isolated farmstead) but outline is a 15.8x14.3 m rectangle (222 m2), not an octagon, and smaller than documented ~21.3 m diameter/28-ft sides (~351 m2 octagon): footprintProblem wrong-shape. Octagon model inscribed in footprint bbox. Anchor vertex-mean, unverified.

## Stages

1. Massing: footprint-locked volumes/roofs/towers/porches as evidenced.
2. Openings/features: regular rectangular/arched openings at documented bay counts.
3. Materials/refinement: bands/cornice/coursing/trim, palette below. Judged HELD (see JUDGE.md).
5. Fix round addressing judge's largest discrepancy (regular windows kept, wall `baseColorFactor` kept): modified-hip flattened to straight planes + larger small flat top (total 10.85 m, cupola still missing/not added), eave band, siding darkened [0.36, 0.22, 0.17, 1], windows tall narrow dark sash with white trim only (no bright white louvres); footprint kept wrong-shape (not redrawn beyond Overture footprint). Candidate = stage 5 (`rounds/stage-5.gltf`), held pending independent re-judge; scores above are stage-3 judge scores, not re-judged.

## Palette / heights

Dark red-brown horizontal wood siding, weathered wood-shingle roof, white corner/window trim, stone foundation. Eave 7.0 m, total 10.85 m (photo proportion). Wall [0.36, 0.22, 0.17, 1] (baseColorFactor set, texture clapboard), roof [0.38, 0.34, 0.3, 1], accent [0.85, 0.83, 0.78, 1].

## Gaps

- Model inscribed in too-small rectangular footprint, not 70-ft documented diameter; bank/drive grade and interior not modelled; cupola missing per nomination, not added.
- Independent judge complete 2026-12-31 (see JUDGE.md); footprint verdict confirmed by judge.

## Independent judge (2026-12-31, did not sculpt)

**HELD** mean 3.10 — massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.0, footprint fit 2.0; footprint_problem `wrong-shape`. Largest discrepancy: Rectangular 15.8x14.3 m footprint vs documented ~70-ft-diameter octagon (28-ft sides) makes model squat/small; modified-hip roof is too domed/segmented and windows read as bright white louvres vs tall narrow white-trimmed sash in dark siding. Full review in `JUDGE.md`.

## Stage-5 fix (2026-12-31, held pending re-judge)

Modified-hip flattened to straight planes + larger small flat top (total 10.85 m, cupola still missing/not added), eave band, siding darkened [0.36, 0.22, 0.17, 1], windows tall narrow dark sash with white trim only (no bright white louvres); footprint kept wrong-shape (not redrawn beyond Overture footprint). Regular strip-built windows throughout (no bowtie/X/irregular-overlap regression); wall material carries `baseColorFactor`. Render `render.png` regenerated from stage-5 candidate. Not re-judged yet; verdict/scores remain stage-3 HELD.

## Independent re-judge — stage 5 (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.20 (massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.0); status `held`, publishable: false, footprint_problem: wrong-shape. Prior stage-3 mean 3.10. See JUDGE.md Re-Judge for critique/fixes. No sculpt edits made by re-judge.
