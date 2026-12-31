---
nrhp_ref: "84000971"
name: Battery Randolph
state: hawaii
county: Honolulu
city: Honolulu
address: 32 Kalia Rd.
gers_id: c53c6148-0e8e-4fcb-9657-b532136ddc49
status: held
held_reason: "HELD mean 2.90 after stage-5 fix: regular museum fenestration contradicts blank seaward concrete wall in photo; merged 3572 m2 footprint incl. berm/terraces"
footprint_problem: too-big
lon: -157.8337683074074
lat: 21.279006825925926
eave_height_m: 6.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000971.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000971.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000971
quality:
  verdict: HELD
  mean: 2.90
  scores: {massing_roof: 3.5, openings_bays: 2.5, features: 3.0, materials_color: 3.0, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "HELD mean 2.90 after stage-5 fix: regular museum fenestration contradicts blank seaward concrete wall in photo; merged 3572 m2 footprint incl. berm/terraces"
  review_status: "independent re-judge after stage-5 fix (rejudge-5.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.8337683074074
  lat: 21.279006825925926
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 0103000000010000001c0000001db8b9e7afba63c026474b2f7b4735400b332372b0ba63c0b52f455e7b47354034daaa24b2ba63c0347a7fcd8347354075b22f34b2ba63c01c52561d83473540194229b5b2ba63c04b123a9e85473540a4eb7882b3ba63c0498dbfa37c473540e6f4abefb2ba63c0a10b8fa27347354084fbb781b1ba63c0330c699e6d4735404c080c48b1ba63c0c3b81b446b4735409bf342f0aeba63c01cfba3b95f47354000602b57aeba63c0d5f2b9c95e4735409c864d09adba63c0b6c42522574735409a0b5c1eabba63c0cd902a8a5747354017d11b93aaba63c08989bc9b5d4735406d985764aaba63c0f910548d5e473540e59d4319aaba63c029a95d5d5f4735400e06e808aaba63c08dcaf21a604735405f0d501aaaba63c0dad7cb0061473540082f0b37aaba63c033935e8a61473540eab93b21aaba63c0c894b48762473540c34252b0abba63c0d65757056a473540076eeef9abba63c025010fb166473540fee19d32adba63c0d4939e8e6c473540fdaab761afba63c070d7a60c774735409225732cafba63c02d2460747947354009cc9e5fafba63c0f1a952697a4735400856d5cbafba63c067a66a717c4735401db8b9e7afba63c026474b2f7b473540
  bbox: [-157.8344128, 21.2786733, -157.8332562, 21.2793826]
publishable: false
---

# 84000971 - Battery Randolph

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict HELD (independent judge, mean 2.40; see JUDGE.md), stage-5 fix applied, independent re-judge pending.

## Evidence

Battery Randolph (1911), now US Army Museum of Hawaii: massive concrete two-story structure, overall concrete 400x100 ft, gun mounts at both ends, original earth berm removed and top partially destroyed in 1975 demolition attempt, converted to museum 1976. Photos viewed: seaward view with structure intact (1961) and aerial Waikiki view. Modelled as documented structure: long low two-story concrete block, stepped end gun platforms, flat top, museum entrances/windows.

## Match decision

Candidate c53c6148 named 'United States Army Museum of Hawaii' at 32 Kalia Rd, 49.4 m, 3572 m2, height 5 m in Overture: name/use + address + size convergence with Battery Randolph/museum; score 0 from distance only. Neighbouring hotel/roof footprints rejected.

Footprint problem: footprint_problem: large merged battery/museum footprint (3572 m2) including berm/terraces; model is documented structure form.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/battery features.
3. Materials/refinement: trim bands, posts/brackets/parapets, palette.

5. Fix round (judge HELD, mean 2.40; verdict stays HELD pending independent re-judge): flat concrete deck (segmented) with parapet ring replaces the sloped grey roof slab; stepped gun platforms with pedestals at both ends; rear terraces concrete-toned; regular two-storey museum openings kept. Eave 6.0 m, total 7.2 m.

## Palette / heights

Eave 6.0 m, total 7.2 m. Wall [0.78, 0.74, 0.66, 1], roof [0.55, 0.54, 0.5, 1],
accent [0.3, 0.34, 0.36, 1], texture ashlar. B/W nomination photos: colours
assumed unless documented above.

## Gaps

End gun-platform geometry and museum fenestration simplified; original berm not restored (removed per nomination); heights from Overture 5 m + parapet.
