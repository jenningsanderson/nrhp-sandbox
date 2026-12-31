---
nrhp_ref: 75000620
name: "U.S. Post Office, Customhouse, and Courthouse"
state: hawaii
county: Honolulu
city: "Honolulu"
address: "335 Merchant St."
gers_id: 6d818590-bbc2-417c-b7c1-8edf5915e6b2
status: held
held_reason: "split footprint, whole building larger; courtyard void closed by central mass/roofs; text OCR unreadable"
footprint_problem: too-small
lon: -157.86106888333333
lat: 21.30739518333333
eave_height_m: 11.0
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000620.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000620.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000620
materials_status: digitized Text+Photos fetched cache-first and read/viewed, except Text OCR garbled (see Evidence)
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3, openings_bays: 3.5, features: 3, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-small
  held_reason: "split footprint, whole building larger; courtyard void closed by central mass/roofs; text OCR unreadable"
  review_status: "independent re-judge after stage-5 fix (rejudge-3.json); see JUDGE.md"
  evidence_label: "text-OCR-unreadable, photos digitized: Photos cache viewed; fresh renders both views"
sculpt: sculpt.py
anchor:
  lon: -157.86106888333333
  lat: 21.30739518333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000027e326b8ebb63c0a4ffe55ab44e35401c6ca0af8fbb63c0ba5adda0ac4e354058b89b968ebb63c075221c0ea64e35400b66a77a8dbb63c0c4e8b985ae4e35409241ee228cbb63c06d4210d6b54e3540c1d9f7f28cbb63c0fe87aa4ebd4e3540027e326b8ebb63c0a4ffe55ab44e3540
  bbox: [-157.8612898, 21.3072213, -157.8608565, 21.3075761]
publishable: false
---

# 75000620 - U.S. Post Office, Customhouse, and Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict HELD, independent re-judge HELD mean 3.10 after stage 5 (prior judge mean 3.10; JUDGE.md).

## Evidence

Spanish Colonial Revival federal building (King David Kalakaua Building): stucco walls, red tile hip roofs, arched courtyard arcade on Corinthian columns (mauka/east courtyard looking makai), tall arched grilled windows, 3-story massing in photos. Text PDF OCR is garbled (digitized scan, text layer unreadable); description taken from Photos PDF captions/images viewed (courtyard arcade, arched windows, details). Label: text-OCR-unreadable, photos digitized.

## Match decision

Point-in-footprint 96aff253 'Central Pacific Bank Tower' (83 m, 21 floors) REJECTED wrong-name trap. Chosen 6d818590 (686.5 m2, 4 floors, 31.8 m SW) as primary of the split OSM cluster SW of point across Bethel St at 335 Merchant (shared-edge parts 00000127/3eae73d2/e7023c43 are adjoining split parts, not separately claimed); convergence: Merchant St frontage, low-rise stucco/tile scale vs bank towers. Flagged split footprint.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/tower/marquee features.
3. Materials/refinement: trim bands, pilasters/columns/steps, palette.

## Palette / heights

Warm stucco, red tile hip roof, dark grilled arches. Eave 11.0 m, total 13.8 m.

## Gaps

Modelled mass spans chosen footprint only; courtyard arcade shown on front as arched loggia abstraction; exact bay count from photos approximate. Footprint problem: split footprint: chosen part of shared-edge OSM cluster; whole-building extent larger than chosen footprint.

## Stage 5 fix round (independent re-judge HELD mean 3.10)

Prior independent judge: mean 3.10, verdict HELD (full scores/largest discrepancy in `JUDGE.md`, unchanged). Changes addressing the largest discrepancy: Remodelled as courtyard wings around a real open courtyard void; inward arcade with Corinthian capital blocks, arched openings and tall grilled windows; entrance gate + lanterns; steeper tile hips per wing (total 14.2); regular outer bays retained.

Regression/detail pass: openings kept regular/symmetrical; silhouette details checked against nomination text/photos; no complexity added without evidence. `uv run python sculpt.py` builds `candidate.gltf` (exit 0), saved as `rounds/stage-5.gltf`. No final verdict/score set here — independent re-judge follows.
