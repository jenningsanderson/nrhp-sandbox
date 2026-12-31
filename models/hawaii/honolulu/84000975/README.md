---
nrhp_ref: "84000975"
name: Battery Selfridge
state: hawaii
county: Honolulu
city: Honolulu
address: Ft. Kamehameha
gers_id: 801feb90-8a7f-43f9-aef6-332a396721e3
status: held
held_reason: "HELD mean 2.70 after stage-5 fix: hangar-class merged 6568 m2 footprint vs 500x90 ft concrete portion; gun platforms/pit buried in triangulated slab, two-storey mass not read"
footprint_problem: too-big
lon: -157.95247616666668
lat: 21.319419288888888
eave_height_m: 3.0
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000975.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000975.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000975
quality:
  verdict: HELD
  mean: 2.70
  scores: {massing_roof: 3.0, openings_bays: 2.5, features: 2.5, materials_color: 3.0, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "HELD mean 2.70 after stage-5 fix: hangar-class merged 6568 m2 footprint vs 500x90 ft concrete portion; gun platforms/pit buried in triangulated slab, two-storey mass not read"
  review_status: "independent re-judge after stage-5 fix (rejudge-5.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.95247616666668
  lat: 21.319419288888888
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 0103000000010000001c000000889fff1e7cbe63c06bb75d68ae5135405f0f817e7abe63c0892c2d7eae513540afffdf7d7abe63c03df779e7ab513540f47233377abe63c090f5d4eaab51354068531ad679be63c00d73ddefab51354033b385d679be63c0c5baa761ae5135402545bf1178be63c0e22f7777ae5135402853bb1578be63c0337b8fe9bf5135400d03f11578be63c0df90a1bec0513540f23ff9bb77be63c0328ffcc1c051354081fae0c677be63c02bdec83cf2513540ce6042bb79be63c0e3e94b25f2513540b31078bb79be63c0bf3b4382f351354098d41a947abe63c09bc18476f3513540cd74af937abe63c0fbfd07fdf15135400ea320787cbe63c0b4098be5f15135402ef8d96d7cbe63c0d29a30abc15135404948a46d7cbe63c085e97b0dc1513540705d31237cbe63c0d9e7d610c15135408badfb227cbe63c0a4eeb902c0513540f6ed24227cbe63c005eff5ffbb51354017fec2e17bbe63c058ed5003bc513540916dcfe27bbe63c0d9e7d610c15135406ab702af7bbe63c02ce63114c15135400b98c0ad7bbe63c03bc0385dbb513540f6ed24227cbe63c094c38256bb51354038afa01f7cbe63c094162eabb0513540889fff1e7cbe63c06bb75d68ae513540
  bbox: [-157.952694, 21.3190293, -157.952116, 21.3201219]
publishable: false
---

# 84000975 - Battery Selfridge

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict HELD (independent judge, mean 2.60; see JUDGE.md), stage-5 fix applied, independent re-judge pending.

## Evidence

Battery Selfridge (1915): massive two-story concrete battery with earth berm toward ocean, two 34-ft-diameter gun platforms; field survey concrete portion 500x90 ft. Photos viewed: salvo points on top platform and gun court with semicircular stepped pit, parapet and magazine openings. Modelled as documented structure form: long concrete platform, two circular gun platforms, parapet, magazine entrances, ocean-side berm.

## Match decision

Point-in-footprint candidate 801feb90 score 90, 6568 m2, classed transportation/hangar in Overture: identity by point + Fort Kamehameha battery complex, but footprint is merged/oversize vs 500x90 ft concrete portion. Model rooted in footprint, documented form modelled.

Footprint problem: footprint_problem: merged/oversize hangar-class footprint (6568 m2); model is documented battery form within it.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/battery features.
3. Materials/refinement: trim bands, posts/brackets/parapets, palette.

5. Fix round (judge HELD, mean 2.60; verdict stays HELD pending independent re-judge): two 34-ft (10.4 m) stepped circular gun platforms with pedestals; concentric stepped gun-court pit between them; segmented concrete deck; ocean berm as three planted steps; magazine entrances with lintels in the parapet wall.

## Palette / heights

Eave 3.0 m, total 5.2 m. Wall [0.72, 0.7, 0.64, 1], roof [0.42, 0.48, 0.36, 1],
accent [0.28, 0.28, 0.26, 1], texture ashlar. B/W nomination photos: colours
assumed unless documented above.

## Gaps

Gun platform positions inferred from court photo; two-story interior/magazine layout not documented; berm profile estimated.
