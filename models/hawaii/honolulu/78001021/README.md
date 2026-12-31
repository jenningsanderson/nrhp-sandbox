---
nrhp_ref: 78001021
name: "Hawaii Theatre"
state: hawaii
county: Honolulu
city: "Honolulu"
address: "1130 Bethel St."
gers_id: 532f0191-293f-43c2-ab0a-956cc6869e06
status: held
held_reason: "merged footprint westward; theatre east portion extent unverified"
footprint_problem: too-big
lon: -157.86170078
lat: 21.31258257
eave_height_m: 15.5
total_height_m: 25.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001021.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001021.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001021
materials_status: digitized Text+Photos fetched cache-first and read/viewed
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3, materials_color: 3, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "merged footprint westward; theatre east portion extent unverified"
  review_status: "independent re-judge after stage-5 fix (rejudge-3.json); see JUDGE.md"
  evidence_label: "photo-reviewed: nomination Text Sec.7 + Photos cache; fresh renders both views"
sculpt: sculpt.py
anchor:
  lon: -157.86170078
  lat: 21.31258257
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d1c2afa290bb63c061c1fd80075035409dc8827893bb63c0798489f5fc4f3540af3374a293bb63c005e51137025035405efb5d3394bb63c0d7e5ef390b503540614e756d94bb63c0f75b3b5112503540ccd3b9a294bb63c020370d9b125035409cbfaecb95bb63c0f93fd1860d5035407f6abc7493bb63c0debc827ef04f354018ffe32990bb63c03cd63153ff4f35403646a11b90bb63c02f089bf001503540d1c2afa290bb63c061c1fd8007503540
  bbox: [-157.8620356, 21.3122634, -157.8613413, 21.3127839]
publishable: false
---

# 78001021 - Hawaii Theatre

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict HELD, independent re-judge HELD mean 3.10 after stage 5 (prior judge mean 2.70; JUDGE.md).

## Evidence

1922 theatre 120 ft wide on Bethel x 133 ft on South Pauahi, reinforced-concrete frame, cement plaster/granite/terra-cotta scored masonry tinted grey, two low hipped roof sections with ridge monitors (auditorium + upstage), stage height 85 ft, auditorium 75 ft, Beaux Arts symmetry, paired Corinthian columns/pilasters, Roman-arched windows, Art Deco marquee, storefronts/box office at street. Photos viewed (front Bethel/north Pauahi aerial, front/partial south, arched window detail).

## Match decision

Nearest 51f34b6a/626530c4 (252-270 m2, north across Pauahi) REJECTED: far undersize vs 120x133 ft (1483 m2) and wrong side of Pauahi. Chosen 532f0191 (1439 m2, 35.4 m west) area matches documented theatre area; footprint is merged westward with neighbours, theatre modelled on east portion at Bethel/Pauahi corner. Flagged merged footprint.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/tower/marquee features.
3. Materials/refinement: trim bands, pilasters/columns/steps, palette.

## Palette / heights

Grey-tinted scored masonry, pale trim columns, dark arched glass/marquee. Eave 15.5 m, total 25.9 m.

## Gaps

East-portion split inferred from 120x133 ft dimensions; marquee lettering abstracted; fly-tower/monitor heights from text. Footprint problem: merged footprint westward with neighbours; theatre modelled on east portion.

## Stage 5 fix round (independent re-judge HELD mean 3.10)

Prior independent judge: mean 2.70, verdict HELD (full scores/largest discrepancy in `JUDGE.md`, unchanged). Changes addressing the largest discrepancy: Steep twin hips replaced by low near-flat parapeted roofs with small ridge monitors; stage block lowered (total 21.4); Pauahi side two regular rows of smaller rectangular windows + exit doors; paired Corinthian columns with capitals; deep marquee sign band with bulb row; grey imitation-stone walls.

Regression/detail pass: openings kept regular/symmetrical; silhouette details checked against nomination text/photos; no complexity added without evidence. `uv run python sculpt.py` builds `candidate.gltf` (exit 0), saved as `rounds/stage-5.gltf`. No final verdict/score set here — independent re-judge follows.
