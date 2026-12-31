---
nrhp_ref: '96001229'
name: Pollock Depot
state: south-dakota
county: Campbell
city: Pollock
address: Ave. A, SW of SD 10
gers_id: 5bc5b1f0-8c88-4b82-b6b7-5ed7517a276c
status: finished
held_reason: "none - stage-5 independent re-judge PASS"
footprint_problem: too-big
lon: -100.28553525
lat: 45.8977525
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001229
sculpt: sculpt.py
anchor:
  lon: -100.28553525
  lat: 45.8977525
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json candidate 0)
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000009f573cf5481259c065a54929e8f24640fb58c16f431259c0d7187442e8f24640ccd42478431259c094c151f2eaf2464087156ef9481259c0234e27d9eaf246409f573cf5481259c065a54929e8f24640
  bbox:
  - -100.285704
  - 45.89771
  - -100.285366
  - 45.897795
quality:
  verdict: PASS
  score: 3.50
  footprint_fit: 3.0
  massing_roof: 4.0
  openings_bays: 3.5
  features: 3.5
  materials: 3.5
  held_reason: "none - stage-5 independent re-judge PASS"
  review_status: independent re-judge 63b41638-e068-42b4-99e4-042eba3ff1fd 2026-12-31 (stage 5, see JUDGE.md); stage-3 judge d96617d4-34b4-41bb-b7eb-0d843f071b02
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 96001229 - Pollock Depot

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate hash-verified equal to `rounds/stage-5.gltf`). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary needed. Status: **held pending re-judge after stage-5 fix** (stage-3 HELD, mean 3.40, independent judge 2026-12-31, see JUDGE.md), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched (10-p. Photos PDF viewed: NW view two-story west + freight east + north bay; south view by grain elevators). Section 7: 24x80 ft, two-story/one-story sections, side gables, brackets, bay, freight doors, lap siding, steel roof. PDFs cache-first in the shared South Dakota NPS cache (`96001229-Text.pdf`, `96001229-Photos.pdf`, extracted text + rendered photo pages viewed 2026-12-31).

## Match decision / footprintProblem evidence

Top candidate 5bc5b1f0 v4 accepted (5 m, score 35, 26.1x9.1 m E-W depot form); slightly too-big vs documented 24.4x7.3 m, documented depth modelled centred. No duplicate GERS. Anchor vertex-mean, unverified. footprintProblem (single value): `too-big`.

## Stages

1 massing: two-story west gable block + one-story east freight gable. 2 identity: 4/4 windows, north bay, doors, freight doors, chimney, platform. 3 refinement: foundation, eave brackets, siding lines.

## Palette / heights

Weathered brown lap siding, light steel roof, dark sash. Heights photo-estimated: two-story eave 6.2/ridge 8.6 m, freight eave 3.6/ridge 5.3 m (Overture height 3.85 m is freight-only scale).

## Gaps / unmodelled

Two-story/freight split point inferred from photos; moved building (Criteria B) - current orientation from footprint/photos.

## Judge (2026-12-31, independent, agent d96617d4-34b4-41bb-b7eb-0d843f071b02)

Scores massing/roof 4.0, openings/bays 3.5, features 3.0, materials 3.5, footprint fit 3.0; mean 3.40; verdict **HELD**. Largest discrepancy: The north bay window — the depot's identity feature — is a shallow box with one wide window and a flat slab cap, not the projecting bay with three 4/4 windows, six-light side windows and bracketed eaves in Section 7/photo 1. North first-floor rhythm is also off: entrance/window should both be west of the bay, model adds a window east of it. Full review + fixes in JUDGE.md.

## Stage 5 fix round (2026-12-31)

Stage 5 fix (2026-12-31): north bay rebuilt as a true 1.1 m projection with three front 4/4 windows, six-light side windows, base and bracketed eave cap (four brackets); north first-floor order fixed to entrance + window west of the bay with no extra east window; south two-story eave brackets added, freight brackets seven per side; freight doors given transoms, north platform widened to full length/depth, ridge chimney reduced. Footprint/anchor/GERS unchanged. Rendered NW and compared with NPS photo 1 (north/west exterior). Status held pending independent re-judge; no new scores claimed.

## Stage 5 independent re-judge (2026-12-31, agent 63b41638-e068-42b4-99e4-042eba3ff1fd)

Scores massing/roof 4.0, openings/bays 3.5, features 3.5, materials 3.5, footprint fit 3.0; mean 3.50; verdict **PASS**; status finished, publishable true. Largest discrepancy: Bay, north order, brackets, freight transoms and platform now match Section 7/photo 1. Remaining: footprint is still slightly too-big vs 24x80 ft (bbox wider, platform extends), bay cap is flatter than photo, and an extra north freight window is not in Section 7/photo. Full review, regression/detail pass and fixes in JUDGE.md (stage-5 section). Candidate hash-verified equal to `rounds/stage-5.gltf` (`4d491cdad46578632ed931b371503828e99b81b67af0b49f6701a2f87fd16c7d`).
