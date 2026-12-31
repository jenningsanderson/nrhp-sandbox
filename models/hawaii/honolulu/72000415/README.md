---
nrhp_ref: 72000415
name: Honolulu Academy of Arts
state: hawaii
county: Honolulu
city: Honolulu
address: "900 S. Beretania St."
gers_id: 0329f30f-df0f-4745-b9da-fb62038ab04b
status: held
held_reason: "solid outline over courts; voids inferred"
footprint_problem: too-big
lon: -157.84849997142857
lat: 21.304112523809525
eave_height_m: 6.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000415.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000415.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000415
quality:
  verdict: HELD
  mean: 2.70
  scores: {massing_roof: 2.5, openings_bays: 2.5, features: 3, materials_color: 3, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "solid outline over courts; voids inferred"
  review_status: "independent re-judge after stage-5 fix (rejudge-2.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.84849997142857
  lat: 21.304112523809525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture candidate tranche-3 (version 2)
  footprint_wkb_hex: 010300000006000000160000006fd2d96e27bb63c0a8476469f14d354060d1089127bb63c0d98fb9d7ee4d35404a80f51329bb63c0bfdf1e3af34d3540a4552de928bb63c02f47d96cf64d3540400812252bbb63c0020c70e6fc4d3540e3384b242cbb63c0ac938ecde94d3540f633ab2d2bbb63c054f8d802e74d354055675a072cbb63c0aa1908b8d64d3540a9caadff29bb63c07d0970d5d04d35406765564a2abb63c07ad4a93ccb4d3540d96b8b7c28bb63c09570d701c64d3540a2ac29da26bb63c0bbce2b43c14d35403a07cf8426bb63c0701ef3a6c74d354053ae957524bb63c026998baec14d35404d08670124bb63c027c2e160ca4d3540895462e822bb63c00b598231c74d354003232f6b22bb63c07dad4b8dd04d3540beac3f7823bb63c02fa86f99d34d3540fdbe7ff322bb63c0ca332f87dd4d3540e0f027cf21bb63c0965aef37da4d3540bf28417f21bb63c034deb133e04d35406fd2d96e27bb63c0a8476469f14d3540050000006783a7eb24bb63c0fcee0c09ce4d3540badd263725bb63c082412d61c84d35402ee983c025bb63c03f7a79f0c94d3540db8e047525bb63c090a8ab96cf4d35406783a7eb24bb63c0fcee0c09ce4d35400700000010b3976d27bb63c043c13170e54d354044824ead23bb63c00d2f2d8fda4d35400e6cf01924bb63c0353dcd6ed24d354096bcf03926bb63c0382adc97d84d3540d52a55fd25bb63c006668522dd4d3540180b9e9d27bb63c00f8ccdd8e14d354010b3976d27bb63c043c13170e54d3540050000008f0dee1828bb63c0dfb6007ed74d3540febd6fd726bb63c05e8830d9d34d3540cb9e043627bb63c0689192c3cc4d3540429eb87728bb63c0e9bf6268d04d35408f0dee1828bb63c0dfb6007ed74d354005000000dff714a529bb63c0a5486359d54d354008d04ab52abb63c026bfea6dd84d3540942012742abb63c0954e7f51dd4d35406b48dc6329bb63c0ea584a3bda4d3540dff714a529bb63c0a5486359d54d3540050000004e4c721b28bb63c017f950fdde4d3540bbae04f728bb63c0f2bad97ae14d35403fbece9728bb63c00c2c369ce84d3540ecab06bc27bb63c05be95a20e64d35404e4c721b28bb63c017f950fdde4d3540
  bbox: [-157.8491384, 21.3037302, -157.847839, 21.3046402]
publishable: false
---

# 72000415 - Honolulu Academy of Arts

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 2,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with nomination evidence. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Quality verdict PENDING-REJUDGE after stage-5 fix, status held.

## Evidence

One- and two-story stone-wall museum, textured white plastered walls, columned entrance lanai, dominating high-pitched tile roof, interior arranged around five open courts surrounded by exhibit galleries (Spanish/Chinese influences), wide lanais, 1960 wing added mauka-ewa corner for education offices/lecture halls, otherwise original form. Photos viewed: Beretania front behind hedge/lawn, entrance lanai close with stone piers, tile roof overhang, lattice window (B/W). Nomination Text and Photos PDFs digitized (cache-first fetch,
2026-12-30); description read and photo pages rendered/viewed as noted.

## Match decision

Score 90 point-in-footprint, candidate named The Honolulu Museum of Art (successor name), area 6553 m2, OBB 74.5x131.5 m. Outline is the whole museum complex solid over its five courts, including 1960 wing; modelled as stepped gallery wings following outline rectangles with pitched tile roofs, entrance lanai on SW long side (u=-39.6) where NRHP point sits.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py `massing`).
2. Openings/features: documented doors/windows/lanai/balcony features (`openings`).
3. Materials/refinement: bands, columns/piers, steps, palette (`materials`).

## Palette / heights

Eave 6.5 m, total 11.0 m (steepened tile roofs). Wall [0.93, 0.91, 0.86, 1], roof [0.55, 0.32, 0.22, 1],
accent [0.2, 0.22, 0.2, 1], texture stucco (evidence in sculpt.py/README).

## Gaps

Courtyard voids not in outline; five open courts now carved as unroofed
voids between gallery wings/cross-galleries, arrangement inferred (not
surveyed). Tile colour assumed terracotta from B/W photos/text 'tile'.
Gallery window pattern regular per photos, not surveyed. Footprint
problem: too-big (solid outline over courts, includes 1960 wing).

## Stage 5 fix (pending re-judge)

Prior judge: mean 2.80, HELD (JUDGE.md). Largest discrepancy: five open
courts collapsed into one dark roofed slab. Stage 5
(`rounds/stage-5.gltf`): court slab removed; main block rebuilt as
perimeter gallery wings plus four cross-gallery bars so the court zone is
five distinct open, unroofed voids with pale court floors (arrangement
inferred -- the Overture outline is solid over the courts); tile roofs
steepened with deeper overhangs toward the dominating high-pitched roof
of the text/photos (total 10.5 -> 11.0 m); court-facing gallery walls
populated with regular lattice panels and street walls with a denser
regular gallery rhythm; entrance lanai given heavy stone piers with
regular arched openings between them; unevidenced roof finials/vents
removed; 1960 wing differentiated with plainer walls and a lower,
shallower roof (location inferred). Verdict/score not updated -- pending
independent re-judge.
