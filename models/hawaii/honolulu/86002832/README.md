---
nrhp_ref: "86002832"
name: "Shadinger, J. Alvin, House"
state: hawaii
county: Honolulu
city: Honolulu
address: "4584 Kahala Ave."
gers_id: 5255b11b-c40e-41bd-94d5-49c63047400d
status: held
held_reason: "HELD mean 3.40 (below 3.5 pass bar); oversize 478 m2 footprint, photo-only evidence (text not digitized)"
footprint_problem: too-big
lon: -157.78515403333336
lat: 21.26531598095238
eave_height_m: 3.5
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002832.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002832.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002832
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: too-big
  held_reason: "HELD mean 3.40 (below 3.5 pass bar); oversize 478 m2 footprint, photo-only evidence (text not digitized)"
  review_status: "independent re-judge after stage-5 fix (rejudge-5.json); see JUDGE.md"
  evidence_label: "photo-only (nomination text not digitized)"
sculpt: sculpt.py
anchor:
  lon: -157.78515403333336
  lat: 21.26531598095238
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 01030000000100000015000000876643a320b963c05574da09e54335402ea814e020b963c0afab6e9ae343354058cb9d9920b963c0b16f2711e1433540fc77d89f1fb963c0b40012f2e6433540c36a871a20b963c06accda5ceb433540d8e610821fb963c09e013ff4ee4335400221a34d1fb963c0bcf20f11ed4335403afd45751fb963c075ea2521ec4335406a25be241fb963c0835c983be94335404d26b8a21eb963c0b1d4c44cec4335407338a91e1fb963c08b1a4cc3f04335405ea8b2de1eb963c0d1da7e43f24335406d78d55e1fb963c06a8d9ce0f6433540eaf2412a20b963c043f28414f2433540bd37860020b963c0fc315294f04335403a11b34d20b963c0bb1aeac1ee4335402b27eb8120b963c073aa6ba3f04335409031772d21b963c0042f4498ec433540285e0ab420b963c0485e8c37e843354099e83ddf20b963c00d608033e7433540876643a320b963c05574da09e5433540
  bbox:
  - -157.7853
  - 21.265153
  - -157.7849897
  - 21.2654858
publishable: false
---

# 86002832 - Shadinger, J. Alvin, House

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with GERS id, Overture version 2, lon/lat
outline). Rounds stage-1/2/3 saved in rounds/, rendered render.png and
compared with photo evidence. No generic generator, no photo textures.
County index/README are the coordinator's; not touched. HELD (see JUDGE.md), re-judge pending after fix rounds.

## Evidence

Text not digitized. One B/W photo viewed: Building #11, Tudor/French Norman Cottages, looking NE at front. Tall steep front gable with bold vertical half-timber stripes, round window, small pent roof over ground floor, long shingled main roof receding left with smaller cross-gables/dormers, dark board walls below, palms.

## Match

Score 90.0, point-in-footprint, 477.8m2 house; clear margin over next (29.6). Footprint bbox 32x37m is large for the photographed house, likely includes wings/garage; model rooted in its long axis (39deg). Candidate score 90.0, distance 0.0 m,
area 477.8 m2, sources OpenStreetMap, Microsoft ML Buildings.

## Stages

1. Massing: footprint-rooted blocks and roof forms per photo/text (sculpt.py).
2. Openings/features: doors/windows/porch-colonnade/stairs as documented.
3. Materials/refinement: half-timber/base/eave bands, chimney/dormer/joists,
5. Fix round (judge HELD, mean 3.00; verdict stays HELD pending independent re-judge): ground-floor board walls darkened (front gable bay, long sides, left cross-gable) under the gable, with light diagonal braces; gable striping made full alternating dark/light across the whole face, round window kept over it; main block shortened and left cross-gable shrunk, two smaller dormers added along the main roof; far-left chimney enlarged and whitened; pent roof kept.
   palette; candidate judged next.

6. Fix round (judge HELD, mean 3.00; verdict stays HELD pending independent re-judge): left cross-gable given striped/half-timber face matching the photo's gable sequence; pent-roof posts added; ground-floor rail under the striped gable. Round window, dark board walls and white far-left chimney kept.

## Palette

Wall [0.9, 0.86, 0.76, 1], roof [0.38, 0.32, 0.26, 1], accent [0.18, 0.13, 0.09, 1] (B/W photos for
Tudor cottages: colours inferred from style, labelled as such). Eave
3.5 m, total 9.4 m, estimated from photo proportions
against footprint (no digitized text dimensions except where noted).

## Gaps

Footprint problem: oversize footprint (478m2) vs photographed house; wings/garage split inferred, unverified. Only the photographed elevation(s) are
evidence; rear/side openings are regularised inference. Interior, exact
roof covering and colours unverified. Held; re-judge pending after fix rounds.
