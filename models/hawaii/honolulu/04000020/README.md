---
nrhp_ref: 04000020
name: Kyoto Gardens of Honolulu Memorial Park
state: hawaii
county: Honolulu
city: Honolulu
address: 22 Craigside Place
gers_id: 6df27754-5f0a-4853-a2dd-095ba41e1b8b
status: held
held_reason: "Kinkaku-ji not modelled (no defensible footprint); pagoda identity inferred from eave area/shape/north position; shared GERS 6df27754-5f0a-4853-a2dd-095ba41e1b8b is also 72000422 Royal Mausoleum score-90 point-in-footprint; pagoda identity inferred and likely wrong-building, Kinkaku-ji not modelled"
footprint_problem: wrong-building
lon: -157.84731027647058
lat: 21.325234347058824
eave_height_m: 20.5
total_height_m: 35.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000020.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000020.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000020
quality:
  verdict: HELD
  mean: 2.90
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 2.5, materials_color: 3.0, footprint_fit: 2.5}
  footprint_problem: wrong-building
  held_reason: "Kinkaku-ji not modelled (no defensible footprint); pagoda identity inferred from eave area/shape/north position; shared GERS 6df27754-5f0a-4853-a2dd-095ba41e1b8b is also 72000422 Royal Mausoleum score-90 point-in-footprint; pagoda identity inferred and likely wrong-building, Kinkaku-ji not modelled"
  review_status: "independent re-judge after stage-5 fix (rejudge-1.json); see JUDGE.md"
  evidence_label: "digitized-text+photos-viewed"
sculpt: sculpt.py
anchor:
  lon: -157.84731027647058
  lat: 21.325234347058824
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000006b73ad071dbb63c0d0b3fe3b4753354030fc3b361dbb63c082864897485335408c97b89f1dbb63c0248a7f8e4553354068efe76f1dbb63c0a23bd22a44533540c48a64d91dbb63c068b9c72d41533540154db1b41dbb63c092c8e30e40533540b24d85d31dbb63c06935c9343f533540d66b1f971dbb63c087269a513d5335401e1b81781dbb63c0abb4c5353e533540cdfc0f551dbb63c0cfbef2203d533540716193eb1cbb63c086be05234053354003e55bc41cbb63c08c5363f83e533540b36ac6581cbb63c03244a91842533540b6a6d4801cbb63c02baf4b4343533540420ea5511cbb63c03685df9744533540d069ccda1cbb63c05e0c8a8b485335406b73ad071dbb63c0d0b3fe3b47533540
  bbox: [-157.8473937, 21.3251515, -157.8472069, 21.3253264]
publishable: false
---

# 04000020 - Kyoto Gardens of Honolulu Memorial Park

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with nomination evidence. No generic generator, no photo textures.
Materials status: digitized Text+Photos PDFs; photos 1-8 viewed. Quality verdict HELD at stage 3 (prior mean 2.70); stage-5 fix pending independent re-judge.

## Evidence

Sanju Pagoda: 3-tier concrete/steel columbarium, foundation 22.6ft sq, floors 21/18.5/16.5ft sq, eaves extend ~14ft, roof top 80ft, total with ku-rin spire 116ft; engawa balconies wrap tiers; double doors south. Kinkaku-ji (38.6x28.1ft, 38ft high) south not modelled. Photos 1-8 viewed (pagoda + Kinkaku-ji).

## Match decision

Nearest 002ec5f7 (1151m2 L, 33m) and 84669998 (579m2 diamond, 55m) REJECTED: neither matches pagoda square plan/eave area (~225m2) or Kinkaku-ji plan. Chosen 6df27754 (223m2, 92m NE, north side per nomination): area equals pagoda eave square (49ft sq), notched rotated-square outline consistent with tiered eaves/stair; identity inferred, flagged complex. Kinkaku-ji footprint not defensibly identified among candidates, not modelled.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai/tower features.
3. Materials/refinement: trim bands, pilasters/posts/steps, palette.
4. Independent judge gate: HELD, mean 2.70 (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: Half the property (Kinkaku-ji) is absent and the pagoda roofs lack their defining curved, upturned eaves. Full scores/fix instructions in JUDGE.md.
5. Fix round (stage-5, addressing the judge's largest discrepancy): Rebuilt all three tier roofs as ho-gyo forms (concave profile, upturned corners, double-eave underside slabs, corner kumimono bracket stacks, rafter tails); engawa balconies with rails and corner posts at every tier (9 ft first, ~2 ft upper); single centred windows replaced by three recessed columbarium bays per face per tier; ku-rin spire slimmed to a shaft with nine rings and a small finial (no arrow cone); copper-toned accent. Kinkaku-ji still not modelled: no defensible footprint was identified, and inventing its placement would corrupt the map, so the complex remains held as one-of-several. Regression/detail pass: window/opening grids kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. No new verdict or score set here; independent re-judge follows.

## Palette / heights

Eave 20.5 m, total 35.4 m (evidence in sculpt.py/README above).
Wall [0.88, 0.85, 0.78, 1], roof [0.35, 0.38, 0.36, 1], accent [0.25, 0.2, 0.15, 1], texture stucco.

## Gaps

Footprint problem: complex. pagoda identity inferred from eave area/shape/north position; Kinkaku-ji not modelled; stage-5 fix pending re-judge. Colours from photos/text as
noted; interior and non-modelled contributing/ancillary structures excluded
where stated in match decision.
