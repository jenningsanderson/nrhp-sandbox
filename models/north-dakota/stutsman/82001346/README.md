---
nrhp_ref: '82001346'
name: St. James Catholic Church
state: north-dakota
county: Stutsman
city: Jamestown
address: 622 1st Ave., S.
gers_id: e9646666-beca-4252-a8d9-5f734a4adbee
status: finished
held_reason: null
lon: -98.7088609125
lat: 46.90279815
eave_height_m: 12.0
total_height_m: 38.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001346.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001346.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001346
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3.5
  - 4
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -98.7088609125
  lat: 46.90279815
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000005727c2e160ad58c0462234828d7347401c6b35da60ad58c0530438bd8b734740f46a25195ead58c00639ded38b734740a704c4245cad58c01271cee38b7347409be3dc265cad58c0ca349a5c8c73474002452c6258ad58c04de5a37b8c7347408bfa247758ad58c0dfc0e446917347402499d53b5cad58c05c10db27917347404e18833d5cad58c00fa1a5869173474065de4f325ead58c00369b5769173474071ff36305ead58c057ddd90d917347409a1c88765fad58c0c822f20291734740b15e56725fad58c033219c0590734740e66e7c9260ad58c0cee561fc8f734740b6a2282b61ad58c00a606f078f7347403925202661ad58c00bf0dde68d7347405727c2e160ad58c0462234828d734740
  bbox:
  - -98.7090557
  - 46.902702
  - -98.7085195
  - 46.9028786
publishable: true
---

# 82001346 — St. James Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

St. James Catholic Church (1914), 622 First Ave S, Jamestown. Section 7: Gothic Revival, dark pressed Hebron brick, Indiana limestone quoins/arches/coping/buttress caps, rectangular plan crossed by transept, five-sided apse, twin square towers flanking east entry with 3-step buttresses, double first-story windows, single loft, double louvered belfry, mini-steeples, octagonal spires with gold crosses, 125ft spires, 55x145ft, 32ft granite stair, triple entry, five-panel stained glass + Virgin niche, rood spire at crossing. Footprint named Basilica of St. James, E-W long; adjacent N-S footprint south is school, excluded.

Chosen GERS `e9646666-beca-4252-a8d9-5f734a4adbee` v1, score 33.6, 6.4m from
NRHP point, 667.4m2, sources ['OpenStreetMap']. Identity: assumptive nearest 6.4m (score 33.6<34); Overture name Basilica of St. James + 145ft length converge.
Anchor = footprint ring vertex-mean (-98.7088609125, 46.90279815), never the NRHP point.
Status: held — assumptive nearest <=25m (6.4m, score 33.6<34); named footprint, identity flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 12.0m, total 38.0m. Nave eave 12m, ridge 17m, spires 38m = nomination 125ft.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
