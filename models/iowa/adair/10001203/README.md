---
nrhp_ref: '10001203'
name: Adair County Democrat--Adair County Free Press Building
state: iowa
county: Adair
city: Greenfield
address: 108 E. Iowa St.
gers_id: c1c2e5c0-d41c-4670-88b4-3a37bb79aae0
status: held
held_reason: "HELD independent re-judge stage-5 mean 2.7: merged block footprint too-big east portion only; rear tile additions still dominate, north parabolic arch/storefront/triple window not legible in render"
lon: -94.4575083
lat: 41.3048008
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001203.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001203.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001203
quality:
  verdict: HELD
  score: 2.7
  mean: 2.7
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 2.5, materials_color: 3.0, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: "HELD independent re-judge stage-5 mean 2.7: merged block footprint too-big east portion only; rear tile additions still dominate, north parabolic arch/storefront/triple window not legible in render"
  review_status: independent
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.4575083
  lat: 41.3048008
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000d000000bf3d74e6439d57c06678fd9309a744406a8995d1489d57c060730e9e09a744405247c7d5489d57c045c82f7205a74440e0b3bffd4a9d57c0c245387705a744409ef243004b9d57c07039a80e03a7444081dfd0a5499d57c0b1fa230c03a74440ab5e7ea7499d57c094b99e8d01a74440ab3308bd489d57c0d67a1a8b01a7444034d2f7bf489d57c0cb06e3f1fea6444030ae02c6449d57c0fb8a7fe9fea644407e9065c1449d57c03a6865b103a74440071be8eb439d57c010e9b7af03a74440bf3d74e6439d57c06678fd9309a74440
publishable: false
---

# 10001203 - Adair County Democrat--Adair County Free Press Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement, candidate). Rendered `render.png` with `pipeline/render_gltf_png.py`, compared with nomination photos where digitized. Regular strip-built windows throughout (no bowtie/X), wall `baseColorFactor` set from stage 3. No generic generator, no photo textures. Index/county README are coordinator's; not touched here (only this building directory). Status **HELD** (same-agent second pass mean 2.8, not independent).

## Evidence

Adair County Democrat/Free Press Building, Greenfield (10001203). Evidence: nomination Sec.7 read (Text digitized, Photos not). 1903 two-story brick fronts north E.Iowa St, Warren Opera west across alley, Greenfield Hotel east party wall, 1.5 structural bays (west half entry/stair, east full bay), brick pilasters, corbelled parapet recessed panels, double side entry+single window above west, broad display storefront+second-floor triple window east, round arches small openings, parabolic main arch, dark purple arch brick vs red facade, stucco sidewalls, west sidewall 7 round-arch sash (4 ground+3 upper), flat roof, rear porch, twin rear tile additions 1941/1953 each 24x36ft. Match: index GERS 267e9160 named Greenfield Oil at NRHP point 41.3093 (north of square) rejected wrong-building; modelled in east portion of merged block footprint c1c2e5c0 (shared Warren/Hotel) too-big - coordinator merge. Origin=vertex-mean.

## Match decision / footprintProblem

footprintProblem: **too-big**. HELD same-agent second pass; REASSIGNED from index 267e9160 (Greenfield Oil, NRHP point ~500m north) to merged c1c2e5c0 east portion, too-big, coordinator merge/update required. FOOTPRINTS in sculpt.py carries gersId/version/outline above; anchor is footprint ring vertex-mean, never NRHP point.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced.
2. Openings/features: regular doors/windows/storefronts at nomination bay counts.
3. Materials/refinement: parapet/cornice/bands, foundation, sign/awning/bracket detail. Candidate = stage 3.

## Palette / heights

1903 two-story brick, 1.5-bay north facade, parabolic storefront arch, triple upper window, rear tile additions. Eave 7.8 m, total 8.6 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- Modelled in east portion of merged block footprint; exact party-wall split estimated; stucco/tile contrast simplified.
- Independent judge still owed; scores below are same-agent second pass, labelled as such, not fabricated as independent.

## Same-agent second pass (2026-12-31, not independent)

Scores massing 3.0, openings 3.0, features 3.0, materials 3.0, footprint fit 2.0; mean 2.8. Verdict HELD (pass bar mean>=3.5, no category <3, footprint>=3; plus match/coordinator issues above). Largest discrepancy: Modelled in east portion of merged block footprint; exact party-wall split estimated; stucco/tile contrast simplified. Regression/detail: regular window rhythm checked in render, no irregular overlapping openings; silhouette features checked against nomination/photos where available. Full text in `JUDGE.md`.

## Stage 5 fix (2026-12-31, held pending re-judge)

Candidate = `rounds/stage-5.gltf` (= `candidate.gltf`, no-arg `sculpt.py`). North facade enlarged: parabolic arch + dark arch band + broad display storefront, larger triple upper window, proud pilasters, storey band; west 7 round-arch sash re-asserted and east sidewall sash added (stucco panels tried and removed - z-fighting/mottling regression); rear tile additions lowered/subordinate. Merged footprint still too-big, east portion only. Status remains **held**, publishable false, pending independent re-judge of stage 5; stage-3 judge scores above are unchanged/not re-scored.
