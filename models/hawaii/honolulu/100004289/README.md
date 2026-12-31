---
nrhp_ref: 100004289
name: Kaiser, Henry J. and Alyce, Estate
state: hawaii
county: Honolulu
city: Honolulu
address: 525 Portlock Rd.
gers_id: 08c1209b-59c1-4375-af90-1b04981aad4b
status: held
held_reason: "cross footprint oversize vs 12,155 sq ft; lanai/porte-cochere/pool deck merged into outline"
footprint_problem: too-big
lon: -157.7085430769231
lat: 21.268259546153846
eave_height_m: 4.2
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004289.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004289.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004289
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.0, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "cross footprint oversize vs 12,155 sq ft; lanai/porte-cochere/pool deck merged into outline"
  review_status: "independent re-judge after stage-5 fix (rejudge-1.json); see JUDGE.md"
  evidence_label: "digitized-text+photo-log (embedded photos not re-rendered: PDF render timeout)"
sculpt: sculpt.py
anchor:
  lon: -157.7085430769231
  lat: 21.268259546153846
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000da7ee838adb663c06481655bbc443540650e93baaeb663c0b129a105b2443540c813f70eadb663c0b8e9cf7ea4443540e5828eb1aeb663c00b838d46994435405d154d0caeb663c04f9e680d9444354093629170abb663c004aff1f4a544354082fa3b80aab663c008fb1b599e443540a3aeb5f7a9b663c0dd274701a2443540eaca0cc0abb663c0a0f2f972b044354085f12e72aab663c0d1fb1065b94435401cd36e4fabb663c0a97ddf64c0443540665c829dacb663c04ff51a71b7443540da7ee838adb663c06481655bbc443540
  bbox: [-157.7088292, 21.2678841, -157.708248, 21.2685607]
publishable: false
---

# 100004289 - Kaiser, Henry J. and Alyce, Estate

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 2,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with nomination evidence. No generic generator, no photo textures.
Materials status: Text PDF digitized with plans/description viewed; separate Photos PDF not digitized (placeholder PNG). Quality verdict HELD at stage 3 (prior mean 2.80); stage-5 fix pending independent re-judge.

## Evidence

One-story International Style cross-plan house 12155sqft, footprint spans 240x185ft, flat roof thickened edge, 20ft grid, living 40x60ft, entry hall 20x60ft, porte cochere leg, guest/master wings parallel shore, 10x10ft sliding glass doors ocean/pool sides, silver travertine + stucco walls, 20ft covered lanai. Floor/roof plans + description viewed; photos embedded.

## Match decision

Top 08c1209b (1975m2, score39.4, 0.6m): outline is clean off-centre cross matching nomination plan/span; oversize vs 12155sqft (1129m2) as lanai/porte-cochere/pool deck merged. faa3ffbc north (2009m2) rejected as later garage/guest/ancillary complex. Flagged oversize/complex.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai/tower features.
3. Materials/refinement: trim bands, pilasters/posts/steps, palette.
4. Independent judge gate: HELD, mean 2.80 (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: Solid-filled cross wings replace the International Style house of glass walls, open 20 ft lanai and open porte cochere. Full scores/fix instructions in JUDGE.md.
5. Fix round (stage-5, addressing the judge's largest discrepancy): Wings carved back: enclosed cores inset 20 ft behind the roof/lanai edge, continuous 10 ft sliding glass walls with regular mullions recessed behind open covered lanai, steel columns at 20 ft intervals carrying the flat roof; porte cochere leg fully open with travertine entry wall and 10x10 ft doors; token rooftop box replaced by the evidenced sloped skylight at the living/master junction (helipad disc retained flat); spiral stair at the guest/living crux and the 25 m pool with coping and lane lines added (pool edge approximate). Regression/detail pass: window/opening grids kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. No new verdict or score set here; independent re-judge follows.

## Palette / heights

Eave 4.2 m, total 4.6 m (evidence in sculpt.py/README above).
Wall [0.9, 0.88, 0.82, 1], roof [0.82, 0.8, 0.75, 1], accent [0.45, 0.55, 0.55, 1], texture travertine.

## Gaps

Footprint problem: oversize. cross footprint oversize (lanai/porte merged); stage-5 fix pending re-judge. Colours from photos/text as
noted; interior and non-modelled contributing/ancillary structures excluded
where stated in match decision.
