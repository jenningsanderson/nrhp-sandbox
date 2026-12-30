---
nrhp_ref: '80000749'
name: St. Nicholas Chapel
state: alaska
county: Bristol Bay
city: Ekuk
address: In Ekuk
gers_id: a6e1296f-b57a-4c7e-beca-268c4145eeb8
status: finished
held_reason: null
lon: -158.551027325
lat: 58.79778805
eave_height_m: 3.1
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000749.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000749.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000749
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  sculptor_agent: e83475c1-e1cb-4f30-9afa-8b0a029b5d33
  judge_agent: 658966cf-3f6d-4f9a-84c5-029fad2bea6b
  fix_agent: null
  rejudge_agent: 42a3c9ce-71ab-4445-961a-a0634d1c1443
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -158.551027325
  lat: 58.79778805
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f25eb532a1d163c0d38ed1f01c664d4019b95d1ea1d163c038c4d3861e664d400fce4cd5a2d163c0ea549ee51e664d40cd23dae9a2d163c0861f9c4f1d664d40f25eb532a1d163c0d38ed1f01c664d40
  bbox:
  - -158.55116271972656
  - 58.797752380371094
  - -158.5509033203125
  - 58.79782485961914
publishable: true
---

# 80000749 - St. Nicholas Chapel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "When constructed, this building was a rectangle, approximately 21' in length by 16' in width, covered by a low-angle hip roof... 13 feet were added... The chamber then was 34' in length and 16' in width"
- "an enclosed entranceway vestibule was added to the west wall, with a pyramidal roofed cupola atop the roof, and the high cross rising from its peak. Another cross rises from the east end of the main roof ridge"
- "over the double-leaf entranceway there is an attempt at symbolism in the form of sunburst or rainbow"
- Photo p.1: white siding, dark roof, two large south windows, vestibule with square cupola tower and pyramidal cap at right, steps to entry.

## Match decision

Top candidate `a6e1296f` (score 63.9, 1.1 m, name-exact 'St. Nicholas Chapel', 12.1x5.4 m) accepted confident: footprint length/width match 34x16 ft chamber + vestibule. footprintProblem: none (provisional).

## Stages

1. Massing: chamber + vestibule, hip main roof, gabled vestibule, cupola tower with pyramidal cap.
2. Openings/features: 3 south / 2+1 north sashes, vestibule windows, cupola window, double-leaf door, steps.
3. Materials/refinement: dark foundation bands, sunburst disc over entry, cupola + east ridge crosses.
5. Judge fix (stage 5): massing/footprint kept (judge 4/4); white walls now read white, larger regular 12-light sashes (3 south, 2+small north), cupola windows on three faces, sunburst disc over double-leaf entry with steps, black base band replaced by light foundation. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

White clapboard, near-black roof, dark trim. Eave 3.1 m, cupola cross 7.0 m (photo proportion; no Overture height).

## Gaps

- Vestibule end assumed west per text; sunburst is a plain disc motif, unseen elevations inferred.

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 3.30. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.9 (massing/openings/features/materials/footprint 4.0/3.5/4.0/4.0/4.0), footprintProblem `none`.
