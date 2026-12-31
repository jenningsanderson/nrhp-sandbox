---
nrhp_ref: '01000221'
name: Parish of the Holy Trinity
state: vermont
county: Franklin
city: Swanton
address: 38 Grand Ave.
gers_id: bfbc5775-9593-48d2-9aea-9182ec5559f7
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Fix lands: red/purple
  marble church vs white clapboard parish house, crenelated tower with pinnacles, stepped buttresses,
  large Gothic window, angled hall. Remaining: 110-degree V still lost in offset rectangular masses, parish
  house oversize and largely blank, marble side elevation blank, Gothic window an X cluster. No regression.'
lon: -73.12372952941176
lat: 44.9172367117647
eave_height_m: 6.2
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000221.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000221.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000221
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Fix lands: red/purple
    marble church vs white clapboard parish house, crenelated tower with pinnacles, stepped buttresses,
    large Gothic window, angled hall. Remaining: 110-degree V still lost in offset rectangular masses,
    parish house oversize and largely blank, marble side elevation blank, Gothic window an X cluster.
    No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3
  - 3
  - 2.5
footprint_problem: complex merged V footprint; angled wings approximated as offset rectangular masses
  + hall, tower simplified
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.12372952941176
  lat: 44.9172367117647
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000ab7015d5ec4752c0213f1bb96e7546405c29bae4ee4752c0c89d2d7b6d7546406fe29af1ec4752c0a2da3bfe66754640fe2955a2ec4752c0c5820c2e6775464051cc8b5dec4752c00d350a496675464022799dc3eb4752c049394ec0657546408d43fd2eec4752c0d8b1b6ce64754640e1890fa2eb4752c03830b951647546405e4c33ddeb4752c0c73258cc6375464005f060d5ea4752c092674de262754640b2e03433e94752c00d912e91667546401e6915a2e84752c08451ff0f6675464066773705e84752c0dd20ff716775464083763d87e84752c083a7ebe4677546400dbca47be74752c01d7ae6406a75464046f35bcfeb4752c0154fe2186e75464010392284ec4752c08005d5ab6d754640ab7015d5ec4752c0213f1bb96e754640
  bbox:
  - -73.1239559
  - 44.9170802
  - -73.1235036
  - 44.9174415
publishable: false
---

# 01000221 — Parish of the Holy Trinity

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.00); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- V-shaped complex: 1876 clapboard parish house and 1909 red/purple Swanton marble church at 110 degrees, connected by flat-roofed angled hall (Section 7).
- Marble wing 1x6 bay, stepped buttresses, large Gothic north window, two-story crenelated bell tower.
- Parish house 3x4 bay with projecting vestibule, Gothic sash, scalloped slate roof; photos confirm marble church/tower + clapboard house.

## Match decision

confident: point-in named Holy Trinity footprint. Chosen bfbc5775-9593-48d2-9aea-9182ec5559f7 score 90.0, dist 0.0m,
area 729.3m2, Overture height 9.2, name 'Holy Trinity Episcopal Church',
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-73.12372952941176, 44.9172367117647), never the NRHP point [-73.12376197899994, 44.91727020900004].
Footprint problem: complex merged V footprint; angled wings approximated as offset rectangular masses + hall, tower simplified.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 10.8m/tower 15.0m; Overture height 9.2m is main-roof scale.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): The 110-degree V of marble church and clapboard parish house is lost in offset rectangular masses; crenelated bell tower is a stub, large Gothic north window is an X cluster, stepped buttresses/pinnacles are absent, and red/purple marble and clapboard both render beige.

Fix applied: red/purple marble church vs white clapboard parish house, crenelated tower with pinnacles, stepped buttresses, large Gothic north window, angled hall. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
