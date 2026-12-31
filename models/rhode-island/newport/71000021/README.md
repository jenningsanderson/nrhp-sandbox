---
nrhp_ref: '71000021'
name: Elms, The
state: rhode-island
county: Newport
city: Newport
address: Bellevue Ave.
gers_id: 99e9faef-e930-4f62-86d1-8492b2a9e54d
overture_version: 3
status: finished
lon: -71.3089258
lat: 41.477806
eave_height_m: 12.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000021.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000021.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000021
sculpt: sculpt.py
anchor:
  lon: -71.3089258
  lat: 41.477806
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000085fde8e5c1d351c03d0e83f92bbd4440784c9308c3d351c08a7db89a2bbd4440baf369bac3d351c0235ee85b30bd4440dbba40eec7d351c089cd6cfc2ebd4440940e7b46c7d351c0b58cd47b2abd4440ca0a348ec7d351c04af086342abd44406a300dc3c7d351c0e52a16bf29bd4440c96658d6c7d351c07a32a42f29bd44408849b890c7d351c093f0733227bd4440475a2a6fc7d351c0d427b9c326bd4440d09cf529c7d351c0a519e65f26bd4440c4daceadc6d351c0286ecb3626bd444065be28e6c5d351c0a26e563321bd4440d29a30abc1d351c08ffd2c9622bd44408ba3175ac2d351c0391b3c5d27bd4440852e9743c1d351c098adabb827bd444085fde8e5c1d351c03d0e83f92bbd4440
  bbox:
  - -71.3090778
  - 41.4775757
  - -71.3086709
  - 41.4780383
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: b67585b1-10ea-45f7-85ea-37b5e3dd4975
  judge_agent: 5db6a314-3ceb-4da9-9637-d0c1161f646a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000021 — Elms, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 93f3c70da5403668), verified standalone from the folder.
Rendered facade-facing and compared with the nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1899-1901 Horace Trumbauer French neoclassical: 'large, two-storey rectangular structure of beige limestone'; 'three-bay centre portion of the entrance front has a slight projection, and... three-bay, pedimented projection with rounded corners at the centre of the rear elevation... eleven bays wide; five bays in depth'; 'third or penthouse storey... hidden behind a solid parapet of carved stone... statuary groups at its angles'; 'segmental-headed French windows of the first floor and flat-headed ones of the second... wrought iron guard-rails'; entrance projection 'three arched portals... four free-standing Corinthian columns... entablature and balustrade with urns'; quoins, belt cornice. Photo (garden front): parapet statuary, pedimented rounded centre, tall French windows, terrace steps.

## Match decision

Confident named despite parcel point: 99e9faef v3 'The Elms Mansion' score 30.0 polygon-overlap only, dist 79.0m from parcel point, area 1167.3m2; plan 47m (11 bays) x 22m + east entrance projection + west rounded pavilion exactly as documented. Other candidates are tea pavilions/carriage lodges.
Chosen GERS 99e9faef-e930-4f62-86d1-8492b2a9e54d (Overture version 3, score 30.0, dist 79.0m, area 1167.3m2).
Anchor = footprint ring vertex-mean (-71.3089258, 41.4778060), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor on every material,
   panelized walls/roofs (~1.1-1.6m), opening planes proud of walls,
   coherent dark glazing grids. Two storeys + penthouse third behind parapet; eave/parapet 12.5m, penthouse/statuary 14.5m; Overture h12.1 consistent.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; statuary/urns are simplified masses. Held, publishable
false, awaiting independent judge.

## Judge reviews

# Judge review — 71000021 Elms, The

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-newport-4 and own facade/iso renders
`cache-newport-4/judge-renders/71000021-judge.jpg` (az 0/90/180/270/45/225,
painter/z-buffer from candidate.gltf). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Candidate sha256 = rounds/stage-3.gltf verified;
sculpt.py/README/rounds stage-1..3 all present. Standalone sample
(71000022, out-of-tree copy): geometry buffer byte-identical to candidate,
but wall/trim material factors differ on rerun and write_model crashes on
out-of-tree path reporting after writing — candidate materials judged as-is,
rerun does not exactly reproduce candidate palette.

Final scores: 4/3.5/3/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Garden-front pedimented rounded centre is a plain drum and dark penthouse roof slab is too visible above the parapet; statuary reduced to posts
footprintProblem: none

## Identity / match

Identity accepted explicitly: 99e9faef 'The Elms Mansion', score 30 polygon-overlap only / 79m from parcel point, but 1167.3m2 plan 47m (11 bays) x 22m + east entrance projection + west rounded pavilion matches Section 7 exactly; parcel point, not building, is offset. Other candidates are pavilions/lodges.

## Per-category justification (massing/openings/features/materials/footprint)

- Massing: two storeys + penthouse behind parapet, 11-bay block, rounded rear pavilion, entrance projection.
- Openings: segmental French windows ground, flat-headed above, regular rhythm; guard-rails absent.
- Features: entrance columns/arches present at side, quoins/belt cornice weak, parapet statuary token.
- Materials: beige limestone plausible, roof grey-dark. No blank materials.
- Footprint: named footprint, plan convergence strong.

## Fix list (next round)

1. Pediment + ornament on rounded garden centre; hide penthouse behind parapet (lower/darken less).
2. Quoins, belt cornice, wrought-iron guard-rails, larger statuary groups.
