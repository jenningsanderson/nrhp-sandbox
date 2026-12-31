---
nrhp_ref: '79001777'
name: James Memorial Library
state: north-dakota
county: Williams
city: Williston
address: 621 1st Ave., W.
gers_id: 636edad3-edee-42a7-a728-5ada2309447d
status: finished
held_reason: null
lon: -103.62443201666666
lat: 48.15010552222222
eave_height_m: 6.4
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001777.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001777.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001777
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 4
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -103.62443201666666
  lat: 48.15010552222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000004c7155d9f7e759c0cb417518381348405d0421b4f9e759c0fb69edc737134840eba7ffacf9e759c0788bd18437134840b0eb72a5f9e759c08a6c8c42371348409e3b6645f9e759c0df1a33e43313484016478a6df7e759c0fdeb264234134840a5d35f54f7e759c06f1dd25e33134840e2c6d22cf5e759c00367dfcb331348400053ab54f5e759c01a75633035134840d075864ef4e759c026db656435134840c46ba862f4e759c079bf1b1c361348403be4c171f4e759c07f7c53a236134840d0baa184f4e759c0c628194a371348408f102f99f4e759c06c0b2a0538134840d6011077f5e759c031218bd937134840a6ab85a3f5e759c018d9846a39134840f25602cef7e759c07885991139134840aba7a0ecf7e759c03c9bfae5381348404c7155d9f7e759c0cb41751838134840
  bbox:
  - -103.6246157
  - 48.1500052
  - -103.6242863
  - 48.1501897
publishable: true
---

# 79001777 — James Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Beaux-Arts/Neoclassical cream Hebron brick library, cross plan, limestone detail, five-bay facade with projecting central pedimented portico of paired Tuscan columns, round-arched windows, dentilled cornice/pediment with shield, low hipped standing-seam metal roof, octagonal dome, 1960s flat-roof two-story NW wing. Photo viewed.

Chosen GERS `636edad3-edee-42a7-a728-5ada2309447d` v1, score 115.0, dist 0.0m,
area 350.0m2, sources ['OpenStreetMap']. Identity: certain: point-in, name-sim 1.00 James Memorial Library, score 115.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-103.62443201666666, 48.15010552222222), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.4m, total 12.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
