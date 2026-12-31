---
nrhp_ref: "86002829"
name: "Case, Lloyd, House"
state: hawaii
county: Honolulu
city: Honolulu
address: "3581 Woodlawn Dr."
gers_id: 2d367b9a-9042-4170-9464-cbaa4357fa3d
status: held
held_reason: "HELD mean 3.30; footprint identity unverified (thin match margin 35.7 vs 32.1), photo-only evidence (text not digitized)"
footprint_problem: unsure-match
lon: -157.79771506363636
lat: 21.320412627272727
eave_height_m: 4.6
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002829.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002829.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002829
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: unsure-match
  held_reason: "HELD mean 3.30; footprint identity unverified (thin match margin 35.7 vs 32.1), photo-only evidence (text not digitized)"
  review_status: "independent re-judge after stage-5 fix (rejudge-5.json); see JUDGE.md"
  evidence_label: "photo-only (nomination text not digitized)"
sculpt: sculpt.py
anchor:
  lon: -157.79771506363636
  lat: 21.320412627272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 0103000000010000000b0000003b84961a86b963c054abafae0a523540a6c123e086b963c0d0acb6ac0c52354047d0f30287b963c00da3c5be09523540118c834b87b963c04845ad7a0a5235400bccaf8b87b963c07af5961705523540f680d48187b963c009826cfe045235408244c99a87b963c0c90ee0e302523540c7d1c19f86b963c0f451465c0052354080dd448886b963c01d55f256025235401aa20a7f86b963c0ace1c73d025235403b84961a86b963c054abafae0a523540
  bbox:
  - -157.7978033
  - 21.320318
  - -157.7976201
  - 21.3205059
publishable: false
---

# 86002829 - Case, Lloyd, House

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with GERS id, Overture version 1, lon/lat
outline). Rounds stage-1/2/3 saved in rounds/, rendered render.png and
compared with photo evidence. No generic generator, no photo textures.
County index/README are the coordinator's; not touched. HELD (see JUDGE.md), re-judge pending after fix rounds.

## Evidence

Text not digitized (NPS placeholder). One B/W photo viewed: Building #8, Honolulu Tudor/French Norman Cottages, looking W at REAR elevation (June 1986). Very steep cross-gabled roof, half-timbered gable end with tall paired windows, upper floor over open garage/carport at lower level, side wing with conical/steep roof at right, stone retaining walls, hillside lot.

## Match

Score 35.7 (>=34), nearest 4.3m, 239.7m2 house. Second candidate 32.1/7.9m/391m2 is a close rival, so margin is thin and identity is flagged; no duplicate GERS in tranche top-candidates. Chosen footprint bbox 19x21m fits steep-gable house+wing in photo better than larger rival. Candidate score 35.7, distance 4.3 m,
area 239.7 m2, sources OpenStreetMap.

## Stages

1. Massing: footprint-rooted blocks and roof forms per photo/text (sculpt.py).
2. Openings/features: doors/windows/porch-colonnade/stairs as documented.
3. Materials/refinement: half-timber/base/eave bands, chimney/dormer/joists,
   palette; candidate judged next.

6. Fix round (judge HELD, mean 2.70; verdict stays HELD pending independent re-judge): horizontal timber rails and diagonal braces complete the dense rear-gable half-timber grid; half-timber added to the left cross-gable face; dormer band mullions added. (Stage-5 fix, previously unrecorded here: open garage/carport level with pent roof and balcony under the rear gable, left cross-gable, right conical-roofed wing, dormer band, light-toned roof, chimney removed.)

## Palette

Wall [0.93, 0.9, 0.82, 1], roof [0.45, 0.38, 0.32, 1], accent [0.2, 0.15, 0.11, 1] (B/W photos for
Tudor cottages: colours inferred from style, labelled as such). Eave
3.4 m, total 9.2 m, estimated from photo proportions
against footprint (no digitized text dimensions except where noted).

## Gaps

Footprint problem: thin margin over second candidate (35.7 vs 32.1); identity unverified. Only the photographed elevation(s) are
evidence; rear/side openings are regularised inference. Interior, exact
roof covering and colours unverified. Held; re-judge pending after fix rounds.
