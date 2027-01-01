---
nrhp_ref: '100004976'
name: "Saint Ansgar Public School"
state: iowa
county: Mitchell
city: St. Ansgar
address: "202 South Washington St."
gers_id: ae6cbc1f-d7b4-4df3-9af3-a1be39de9e7c
status: held
held_reason: "Below bar (mean 3.40): stage-5 regularised windows and L footprint fits (footprint_problem none), but nomination not digitized so Colonial Revival fenestration/pilasters/name blocks remain inferred/unverified."
footprint_problem: none
lon: -92.923293775
lat: 43.37715060625
eave_height_m: 8.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004976.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004976.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004976
  nomination_digitized: false
quality:
  verdict: HELD
  mean: 3.40
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: "Below bar (mean 3.40): stage-5 regularised windows and L footprint fits (footprint_problem none), but nomination not digitized so Colonial Revival fenestration/pilasters/name blocks remain inferred/unverified."
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W3-17/18; agent e1ac48b1-f99a-41bf-b914-a53410eeee92"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.923293775
  lat: 43.37715060625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000110000006090f469153b57c019d709794eb04540515491651c3b57c0619d746c4eb045403f17b25f1c3b57c0c405459847b045409a3d7551193b57c0d542249e47b045408800964b193b57c0a94c310741b04540f3f807db193b57c0148d5a0641b04540ff19efd8193b57c0101e12633eb0454025a6553e153b57c0e099756b3eb045404e250340153b57c0d3e5835440b0454013f3aca4153b57c03e26ad5340b04540844fceab153b57c0f9eaf4cd47b0454025eb7074153b57c0f9eaf4cd47b04540840ab375153b57c08dd2a57f49b045402bf3fba3143b57c022927c8049b04540ea3180a6143b57c06e7f78a74cb045400171b268153b57c04400cba54cb045406090f469153b57c019d709794eb04540
  bbox:
  - -92.9236082
  - 43.3769039
  - -92.9231348
  - 43.3773948
publishable: false
---

# 100004976 - Saint Ansgar Public School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(+openings/features), `stage-3.gltf` (+materials/refinement, = candidate).
Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with
the evidence. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in.

## Evidence and match

NPS Text/Photos PDFs not digitized at pdfhost (placeholder image returned 2026-12-31); substitute evidence labelled: South Square/CST history quoting nomination summary - 1929 Modern School by Oren R. Thomas, modified L-shaped plan, gymnasium/auditorium, focal facade with Colonial Revival details, decorative brickwork, stone trim, name blocks, cornerstone, pilasters, fenestration pattern, brick structure. Massing follows the L-shaped Overture outline (north block + south wing + east entrance projection); facade placed east to Washington St. Window rhythm/pilaster spacing are inferred from type, not nomination photos.

Footprint: Overture 2026-12-16.0 GERS `ae6cbc1f-d7b4-4df3-9af3-a1be39de9e7c` v4,
1437.9 m2, match score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-92.923293775, 43.37715060625),
embedded in `sculpt.py` as FOOTPRINTS + WKB. Nomination digitized at NPS
pdfhost: false (placeholder image returned; substitute evidence above, labelled).

## Stages

- Stage 1: footprint-rooted massing and roof forms as documented above.
- Stage 2: openings, doors, porch/tower/entrance features and bay rhythm.
- Stage 3: materials/colors, foundation/cornice/stringcourse bands,
  brackets/lintels/crosses and other refinement; candidate for judging.

## Status

**Held pending independent judge.** Held pending independent judge; nomination not digitized, so openings/pilasters inferred from substitute summary and footprint; footprint_problem none (point-in-footprint L outline). No quality scores are
claimed by the sculptor.

## Re-Judge — stage 5, 2026-12-31 Iowa W3-17/18 (independent, did not sculpt)

Agent: e1ac48b1-f99a-41bf-b914-a53410eeee92. Scores: massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5; mean 3.40. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: none. publishable: false. Evidence: fresh render of rounds/stage-5.gltf (candidate md5-identical where present; render.png on disk is stale stage-3) vs NPS nomination Text/Photos evidence in README/JUDGE.md (cache-first; not-digitized refs on labelled substitute evidence). No sculpt/index/JUDGE edits; README only.

Fresh stage-5 render (candidate = stage-5): modified-L brick massing, low dark roof, east entrance projection, stone trim and now-regular sash in regular bays read well; bow-tie shards fixed, footprint fit 3.5 (point-in-footprint L outline, footprint_problem none). Held on evidence, not geometry: NPS Text/Photos not digitized, so fenestration pattern, pilasters, name blocks and cornerstone are inferred from substitute summary and cannot be verified — features stays 3.0, mean 3.40 < 3.5. Regression/detail: none. Fix: obtain nomination (Iowa SHPO) and verify facade details.
