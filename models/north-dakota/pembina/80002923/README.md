---
nrhp_ref: '80002923'
name: Pembina County Courthouse
state: north-dakota
county: Pembina
city: Cavalier
address: Off ND 5
gers_id: 77bd2a51-8ba7-49c7-8d9d-7862f5f38c48
status: finished
held_reason: null
lon: -97.62555627272727
lat: 48.791313800000005
eave_height_m: 11.0
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002923.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002923.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002923
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 4
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.62555627272727
  lat: 48.791313800000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001700000056783cd2056858c0825e6ee646654840b6977ed3056858c0822a244f48654840459a1d4e056858c017eafa4f4865484003d9a150056858c092d15c024b6548403f366ed6056858c0fd1186014b65484068b51bd8056858c0f73471bc4c6548408be1ea00086858c00e773fb84c65484055415601086858c0ded8fd744d654840cc12f81e096858c0b55950734d65484042e4993c0a6858c0f61acc704d65484078842e3c0a6858c026b90db44c65484094ab0e6f0c6858c0d3bab2b04c6548406b2c616d0c6858c0da97c7f54a654840b8c60cf90c6858c045d8f0f44a6548402f281df60c6858c0c9f08e4248654840aceddc6a0c6858c05eb0654348654840836e2f690c6858c05fe4afda4665484013bfbdc6096858c047a2e1de46654840485f52c6096858c03be0ba6246654840ea59b510096858c0655f68644665484055b4835b086858c0fa1e3f65466548401f14ef5b086858c005e165e14665484056783cd2056858c0825e6ee646654840
  bbox:
  - -97.6257918
  - 48.7912105
  - -97.6253238
  - 48.7914263
publishable: true
---

# 80002923 — Pembina County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Pembina County Courthouse (1912), Cavalier. Section 7 + Photos: Buechner & Orth, yellow Hebron brick, Bedford limestone basement/frieze/cornices, no central dome (statuary over front entrance), hooded limestone door surround, front facade north with pedimented central bay, regular rectangular windows, flat/hipped roof behind parapet, sheriff residence/jail SE excluded (separate footprint). Footprint named exact with central north projection.

Chosen GERS `77bd2a51-8ba7-49c7-8d9d-7862f5f38c48` v2, score 115.0, 0.0m from
NRHP point, 664.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in, Overture name Pembina County Courthouse, score 115.
Anchor = footprint ring vertex-mean (-97.62555627272727, 48.791313800000005), never the NRHP point.
Status: finished (pending judge).

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.0m, total 15.5m. Eave/parapet 11m 3 stories over basement, pediment 15.5m from photo; Overture height 8.99m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
