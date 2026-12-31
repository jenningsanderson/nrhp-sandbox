---
nrhp_ref: "86002831"
name: "Simpson, Charles A., House"
state: hawaii
county: Honolulu
city: Honolulu
address: "4354 Kahala Ave."
gers_id: 28ebaf84-1019-48dd-b99a-846c18c1c6bd
status: held
held_reason: "HELD mean 3.00; oversize/merged 530 m2 footprint, assumptive match, photo-only evidence (text not digitized)"
footprint_problem: too-big
lon: -157.78937924
lat: 21.263539466666668
eave_height_m: 3.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002831.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002831.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002831
quality:
  verdict: HELD
  mean: 3.00
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "HELD mean 3.00; oversize/merged 530 m2 footprint, assumptive match, photo-only evidence (text not digitized)"
  review_status: "independent re-judge after stage-5 fix (rejudge-5.json); see JUDGE.md"
  evidence_label: "photo-only (nomination text not digitized)"
sculpt: sculpt.py
anchor:
  lon: -157.78937924
  lat: 21.263539466666668
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 0103000000010000000f0000002baf4b4343b963c06c2f58607e4335408a9ddfe643b963c0f0e599f27c43354037b9292f43b963c0584ae0206b433540ab26e37342b963c00a794ec46c4335403a26e6b442b963c0cbd2f31373433540d252793b42b963c02a4bbe2374433540ed8b3a2942b963c00dae145d724335407616bd5341b963c0713f3b3b744335409d11a5bd41b963c0849f38807e43354040cfb06242b963c0b4571f0f7d4335409aa4e83742b963c0fee77aec784335403defc68242b963c0b73bb5447843354097091a8e42b963c0bcb0355b794335405beecc0443b963c004352152784335402baf4b4343b963c06c2f58607e433540
  bbox:
  - -157.7895388
  - 21.2633534
  - -157.7892245
  - 21.263649
publishable: false
---

# 86002831 - Simpson, Charles A., House

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with GERS id, Overture version 2, lon/lat
outline). Rounds stage-1/2/3 saved in rounds/, rendered render.png and
compared with photo evidence. No generic generator, no photo textures.
County index/README are the coordinator's; not touched. HELD (see JUDGE.md), re-judge pending after fix rounds.

## Evidence

Text not digitized. One B/W photo viewed: Building #10, Tudor/French Norman Cottages, looking NE at front elevation. Steep shingled cross-gables, half-timbered front gable at right with narrow window, long main roof behind hedge, separate small half-timbered garage gable at left by driveway, low wing at right foreground.

## Match

Nearest 14.8m (score 25.2) + convergence: photo looking NE at front => front faces SW, house on north side of Kahala Ave; chosen candidate is the north-row house (centroid lat 21.26352, NPS point 21.26324 between rows), rejecting south-row 259d3aa4 (19.9m) and west e0741421 (18.6m). Assumptive, flagged. Candidate score 25.2, distance 14.8 m,
area 530.1 m2, sources OpenStreetMap, Microsoft ML Buildings.

## Stages

1. Massing: footprint-rooted blocks and roof forms per photo/text (sculpt.py).
2. Openings/features: doors/windows/porch-colonnade/stairs as documented.
3. Materials/refinement: half-timber/base/eave bands, chimney/dormer/joists,
5. Fix round (judge HELD, mean 2.80; verdict stays HELD pending independent re-judge): garage detached and shrunk to the small separate half-timbered gable at photo left, with its three small square gable windows over the dark opening and half-timbering between them; front-gable half-timbering densified; invented door+steps under the front gable removed (ground floor hedge-obscured, regular windows only); main block shortened so the model no longer fills the merged footprint; unevidenced chimney removed.
   palette; candidate judged next.

6. Fix round (judge HELD, mean 2.80; verdict stays HELD pending independent re-judge): main ridge lowered below the front cross-gable; timber rails complete front and garage gable grids; far-left gable end expressed with window and verticals; driveway slab in the gap so the garage reads detached; garage door panel divisions.

## Palette

Wall [0.92, 0.89, 0.8, 1], roof [0.4, 0.34, 0.28, 1], accent [0.22, 0.16, 0.11, 1] (B/W photos for
Tudor cottages: colours inferred from style, labelled as such). Eave
3.6 m, total 8.6 m, estimated from photo proportions
against footprint (no digitized text dimensions except where noted).

## Gaps

Footprint problem: oversize/possibly merged footprint (530m2, 32x33m bbox) incl. garage/wing; model occupies part, split inferred. Only the photographed elevation(s) are
evidence; rear/side openings are regularised inference. Interior, exact
roof covering and colours unverified. Held; re-judge pending after fix rounds.
