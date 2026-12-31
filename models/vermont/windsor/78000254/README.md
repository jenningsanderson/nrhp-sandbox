---
nrhp_ref: '78000254'
name: Hartness House
state: vermont
county: Windsor
city: Springfield
address: 30 Orchard St.
gers_id: ccca95f6-883a-4ee2-9c02-47963bb4139d
status: held
held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality noted; Fieldstone band,
  cross-gable pavilions, triptych dormer, arched porch and three-part bay improve the historic block,
  no regression; still held: severely merged 2,243m2 footprint''s two huge flat-roof inn wings still dwarf
  the Shingle Style house, which reads small and dark at one corner.'
lon: -72.47765721090909
lat: 43.30180269272727
eave_height_m: 7.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000254
quality:
  verdict: HELD
  score: 2.3
  footprint_fit: 1.5
  held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality noted; Fieldstone band,
    cross-gable pavilions, triptych dormer, arched porch and three-part bay improve the historic block,
    no regression; still held: severely merged 2,243m2 footprint''s two huge flat-roof inn wings still
    dwarf the Shingle Style house, which reads small and dark at one corner.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2
  - 2.5
  - 2.5
  - 3
  - 1.5
footprint_problem: severely merged footprint 2243m2 incl. inn additions; historic main block modelled
  at south portion, additions as flat wings, flagged
sculpt: sculpt.py
anchor:
  lon: -72.47765721090909
  lat: 43.30180269272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000038000000b50a5174931e52c0b8cce9b298a64540ee2186c28c1e52c029fe94cf97a645400c0d1f6c8c1e52c047a1760998a64540c446b4788c1e52c03444ba449aa645407c2189038d1e52c03a5d16139ba6454053b9e4138d1e52c0ab2c65749ba645402fc95c748d1e52c03f4860bd9ba645404cdf6b088e1e52c004bae5d99ba64540db824a018e1e52c00e5c2f979ea6454082c41b3e8e1e52c0f619619b9ea64540b11aa6118e1e52c01f4b1fbaa0a6454093718c648f1e52c0ddb7b5e0a0a64540b12e13ea8e1e52c04bb7dbe4a6a645402d05a4fd8f1e52c0a5164a26a7a64540bd38f1d58e1e52c0cae77008b0a64540df3312a1911e52c0b862da92b0a64540f7a68efa901e52c0ba9168b8b7a64540eabe524c941e52c01980fc5bb8a645406639bf17951e52c0889cbe9eafa64540560bec31911e52c0653ca5deaea6454092f2ee23921e52c01bd1e231a8a645409e8c3bef901e52c086e3f90ca8a645401b214d06911e52c0047ba75da7a645408042e2c3911e52c014d1afad9fa645405006fd3b911e52c0b49a649a9fa645406e7bcc51911e52c0447529649da6454015a6947c911e52c074f9c55b9da645401bf09ea8911e52c0f148bc3c9da64540680014c8911e52c0c79bfc169da6454056f146e6911e52c098bb3bd79ca64540f6fc7acf921e52c0f71f990e9da6454032a2fec4921e52c0c120448d9da64540dee8bef7921e52c0265c7e969da64540af1f07ca921e52c025c6d743a0a64540e48eed6b931e52c0e4326e6aa0a645404fcf166b931e52c066118aada0a645409d9d0c8e921e52c0ccf09f6ea0a6454044e27904921e52c0cfaf9c73a6a6454019b61c9e941e52c004f170f1a6a645405413e923951e52c0b9991b1da1a64540c6d166e6931e52c0ddb7b5e0a0a64540436678fd931e52c08a77dbe09fa64540490ca771941e52c03dac81f79fa64540c0b2d2a4941e52c0bab3c068a0a6454013df3fcc941e52c05bab8779a0a64540601dc70f951e52c019ea0b7ca0a6454043ed1230951e52c090341367a0a645406062e245951e52c02bcbc639a0a64540e900d248951e52c09cb4bae69fa645407ea99f37951e52c019d69ea39fa64540a8fa3a15951e52c097f782609fa6454096eb6d33951e52c05c412ecc9da64540fbb37ae2941e52c0a30799bf9da645405a18d819951e52c06fb88fdc9aa64540b5dc3e50931e52c0db9c94939aa64540b50a5174931e52c0b8cce9b298a64540
  bbox:
  - -72.4778616
  - 43.3015079
  - -72.4773207
  - 43.3025012
publishable: false
---

# 78000254 — Hartness House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.1/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- 1904 Shingle Style house, T-shaped 2.5-story gable-roof wood frame, main facade south, fieldstone ground floor, shingled upper levels (Section 7).
- Recessed entrance porch segmental fieldstone arch, two-story three-part bay, semicircular bay conical shingled roof, cross-gables, wall dormer neo-Palladian window.
- Rear additions/ells for inn/restaurant (ballroom, guest wing) merged in footprint. Photos viewed.

## Match decision

confident-ish (named Hartness House/Museum, polygon, score 42.7; NRHP point 269m off polygon centroid). Chosen ccca95f6-883a-4ee2-9c02-47963bb4139d score 42.7, dist 269.8m,
area 2243.5m2, Overture height 11.1, name 'Hartness House and Hartness Porter Museum',
evidence ['polygon-overlap 1.00', "name-sim 0.51 'Hartness House and Hartness Porter Museum'"]. Anchor = footprint ring vertex-mean
(-72.47765721090909, 43.30180269272727), never the NRHP point [-72.47561417397628, 43.304429447088324].
Footprint problem: severely merged footprint 2243m2 incl. inn additions; historic main block modelled at south portion, additions as flat wings, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.4m/ridge 11.0m; Overture height 11.1m.
4. Judge gate (stage 3, HELD mean 2.1/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Historic Shingle Style block made legible against the merged inn wings: wings re-materialled in light trim with parapet bands and a partition so they read as later additions, fieldstone ground floor shown as a band (not a solid block swallowing the windows), cross-gable pavilions and a triptych wall dormer on the south front, recessed fieldstone-arch entrance porch with piers, and a two-story three-part bay beside the existing semicircular bay.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
