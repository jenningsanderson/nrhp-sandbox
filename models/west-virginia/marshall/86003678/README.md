---
nrhp_ref: '86003678'
name: Ferrell-Holt House
state: west-virginia
county: marshall
city: Moundsville
address: 609 Jefferson Ave.
gers_id: 6fa89685-956a-4d40-9bce-9a6e479ec30e
overture_version: 1
status: finished
held_reason: null
lon: -80.74755676
lat: 39.91899146
eave_height_m: 7.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003678.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003678.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003678
anchor:
  lon: -80.74755676
  lat: 39.91899146
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000021787c7bd72f54c02ad9fb9ea2f543401a259ea2d92f54c024a6fa84a2f5434002ccc694d92f54c055c03dcf9ff543406f2f698cd62f54c055ee4ff39ff543408688409ad62f54c024d40ca9a2f5434021787c7bd72f54c02ad9fb9ea2f54340
  bbox:
  - -80.7476584
  - 39.9189395
  - -80.74747
  - 39.9190265
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003678 — Ferrell-Holt House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Italianate masonry house 1877 'Kirkside', nearly square two-story, tall narrow 2/2 sash with heavy moulded segmental heads and sills, doorway right of centre with paneled reveals, segmental hood, sidelights and overlight, paired brackets on dentiled cornice under overhanging eaves, shallow hipped roof, corbel-capped brick chimneys, west kitchen addition removed, front porch removed 1930s. Photos: white-painted brick, 4-bay front, paired side windows, low hip roof.


## Match decision

Point-in-footprint score 90, 144.6 m2; footprint trace includes former addition notch, main block modelled, flagged.
Anchor = footprint ring vertex-mean (-80.74755676, 39.91899146),
never the NRHP point [-80.74753429699996, 39.91900582100004]. Footprint 144.6 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.0 m, total 9.0 m from nomination
description + photo proportion; Overture height None not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Judge reviews

# JUDGE — 86003678 Ferrell-Holt House

Independent judge (did not sculpt). Evidence: Nomination Text/Photos in cache-wv6, README evidence/match, render-86003678.png, sculpt.py inspected. Pass bar: mean >=3.5, no category <3, footprint fit >=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 4.0 | Nearly square two-storey block with shallow hipped roof, overhanging eaves and corbel chimneys matches Italianate photos. |
| Openings/bays | 3.5 | Four-bay front with door right of centre and paired side windows regular; segmental heads read as full arches, sidelights/overlight and moulded heads absent. |
| Features | 3.5 | Paired brackets on dentiled cornice band, steps and chimneys present; segmental door hood and paneled reveals token/absent. |
| Materials/color | 4.0 | White-painted brick and dark shallow hip roof match photos; trim contrast modest. |
| Footprint fit | 3.0 | Point-in-footprint score 90, 144.6 m2; trace includes former addition notch modelled as plain rectangle, main block only. |

Final scores: 4.0/3.5/3.5/4.0/3.0 = 3.60
Verdict: PASS
Largest discrepancy: Segmental window heads and door hood/sidelights are simplified to plain arches, though massing and bay rhythm are sound.
Specific fix instructions:
- Optional polish: flatten arch heads to segmental profile, add door hood, sidelights/overlight and heavier moulded sills.
- Regression/detail: bay rhythm regular, chimney/bracket silhouette correct, porch correctly absent, no dormers.

footprintProblem: merged
