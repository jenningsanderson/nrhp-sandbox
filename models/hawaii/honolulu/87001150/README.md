---
nrhp_ref: 87001150
name: Kaneohe Ranch Building
state: hawaii
county: Honolulu
city: Kailua
address: "Castle jct. (1199 Auloa Rd.)"
gers_id: e7e7badd-6c66-47c3-8a12-a57efbcab568
status: held
held_reason: "independent re-judge HELD mean 3.50; Merged ML footprint unchanged: internal main/wing/kitchen/carport split is inferred inside one oversize outline (142 m reassigned match), so footprint fit remains below the bar despite the recessed lanai fix."
footprint_problem: too-big
lon: -157.780306125
lat: 21.3749435
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001150
  materials_status: digitized-text+photos-viewed
quality:
  verdict: HELD
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 4.0, features: 3.5, materials_color: 4.0, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "independent re-judge HELD mean 3.50; Merged ML footprint unchanged: internal main/wing/kitchen/carport split is inferred inside one oversize outline (142 m reassigned match), so footprint fit remains below the bar despite the recessed lanai fix."
  review_status: "independent re-judge after stage-5 fix (rejudge-7.json); see JUDGE.md"
  evidence_label: "digitized-text+photos-viewed"
sculpt: sculpt.py
anchor:
  lon: -157.780306125
  lat: 21.3749435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0 (version 4)
  footprint_wkb_hex: 01030000000100000009000000990e9d9ef7b863c02bfbae08fe5f35409337c0ccf7b863c03d9aeac9fc5f3540abecbb22f8b863c09b3a8f8aff5f35400a68226cf8b863c0c6353e93fd5f3540939048dbf8b863c0ac71361d016035403f8f519ef9b863c0730f09dffb5f3540dae38574f8b863c0aebce47ff25f3540c91f0c3cf7b863c0a98427f4fa5f3540990e9d9ef7b863c02bfbae08fe5f3540
  bbox: [-157.780471, 21.374794, -157.78018, 21.375017]
publishable: false
---

# 87001150 - Kaneohe Ranch Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement),
`stage-5.gltf` (fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with nomination evidence. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Quality verdict HELD (independent re-judge after stage-5 fix, mean 3.50; see JUDGE.md), status held.50; see JUDGE.md), status held.20; see JUDGE.md), status held.

## Evidence

1940 single-story masonry/plaster, cedar-shingled double-pitched hip roof with overhangs/exposed rafters, inset lanai, five bays, 6x6 sash except middle double door, wood shutters with metal backs, 3,440 sq ft under roof; rear corrugated-iron carport; 1949/54 two-story rear wing and 1954 kitchen wing following original design. Photos viewed: front from southwest, rear with addition from north. Nomination Text+Photos digitized, cache-first.

## Match decision

REASSIGNED. NRHP point at Castle Junction is 142.2 m from footprint e7e7badd (score 0, only building-scale candidate within 300 m; other candidate 7.7 m2 shelter at 195 m). Area 369.7 m2 vs 3,440 sq ft (320 m2) under roof plus wings; place coordinates 21.374946,-157.780363 (1199 Auloa Rd) fall inside the footprint. GERS not used by any other Honolulu model (grep checked).

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py `massing`).
2. Openings/features: documented doors/windows/tower/lanai features (`openings`).
3. Materials/refinement: bands, panels, shutters/columns, steps, palette (`materials`).
5. Fix round (stage 5, awaiting independent re-judge): lanai rebuilt as a real recessed void — bay wall set back to v=-9.8 with side cheeks, floor, six posts and beam at the front line; shutters/door moved to the recessed wall. Total height 7.6→6.8 m toward Photo 1 roof:wall proportion; wing/kitchen hips pulled in with smaller overhangs so roof tiers no longer tangle; carport roof pale corrugated-iron (trim) distinct from cedar, with fascia and four posts. Merged ML footprint unchanged (too-big, flagged); second unattached carport not modelled (no evidenced location). Regression/detail: five-bay rhythm and shutters preserved, no new silhouette details invented.

## Palette / heights

Eave 3.6 m, total 6.8 m (lowered stage 5). Wall [0.9, 0.86, 0.76, 1], roof [0.42, 0.34, 0.24, 1],
accent [0.2, 0.24, 0.2, 1], texture stucco.

## Gaps

ML outline merges main/wing/carport roofs; internal split inferred from nomination+photos. Eave/total estimated from photo proportions; wall colour assumed plaster cream, cedar shingle brown.

## Judge review

Independent judge (independent judge, 2026-12-30 run-2252), did not sculpt. Mean 3.20, verdict HELD, footprint problem `too-big`. Largest discrepancy: Merged-roof footprint: the model's internal main/wing/kitchen/carport split is inferred inside one oversize ML outline, and the inset lanai is not actually recessed. Full scores/fixes in JUDGE.md (local package).

Independent re-judge after stage-5 fix (rejudge-7): mean 3.50, verdict HELD, footprint problem `too-big`. Largest discrepancy: Merged ML footprint unchanged: internal main/wing/kitchen/carport split is inferred inside one oversize outline (142 m reassigned match), so footprint fit remains below the bar despite the recessed lanai fix. Full scores in JUDGE.md (local package).
