---
nrhp_ref: '91001466'
name: Great Northern Passenger Depot
state: north-dakota
county: Pierce
city: Rugby
address: 201 W. Dewey St.
gers_id: 399b4b79-ce12-48a5-8456-fa4a4eb0ffa1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Stepped Tudoresque
  gables and brick now read at both ends, but grouped 6/1 sash/clerestory band remain sparse and tiny
  along the long elevation.
lon: -99.997661575
lat: 48.369701025
eave_height_m: 5.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001466.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001466.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001466
  photos_digitized: true
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Stepped Tudoresque
    gables and brick now read at both ends, but grouped 6/1 sash/clerestory band remain sparse and tiny
    along the long elevation.
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -99.997661575
  lat: 48.369701025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000070e591e4deff58c0ffc41220542f484094313eccdeff58c0427e912b502f48405e57827bd4ff58c06c877599502f484070ab6a93d4ff58c0bd8dcd8e542f484070e591e4deff58c0ffc41220542f4840
  bbox:
  - -99.9979793
  - 48.3696341
  - -99.9973439
  - 48.369768
publishable: false
---

# 91001466 — Great Northern Passenger Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Great Northern Passenger Depot Rugby (1907 Tudor Revival), 201 W Dewey St.
Section 7 + Photos #1-2 viewed: rectangular 32x141ft E-W, concrete foundation,
stretcher brick, limestone sill course encircles, limestone gable copings;
1.5-story passenger terminal between two identical Tudoresque stepped gables
(east end + three-quarter west), transverse gable/dormer clerestory band midway,
overlapping Tudor gables N/S facades, grouped 6/1 sash + clerestory gable ends;
one-story baggage/freight west low-pitched hipped roof, express extreme west;
deep overhung roof soffit, wood surrounds, Rugby sign (board only), brick
platform extends both directions (not modelled).

Chosen GERS `399b4b79-ce12-48a5-8456-fa4a4eb0ffa1` v2, score 32.8, 7.2m from
NRHP point, 626.6m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: nearest footprint 7.2m, class train_station, plan 47x14.8m vs nomination 141x32ft + platform, E-W along BN ROW; oversize platform edge noted.
Anchor = footprint ring vertex-mean (-99.997661575, 48.369701025), never the NRHP point.
Status: finished pending judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.4m, total 9.8m. Passenger section 1.5 story eave 5.4m/Tudor gables 9.8m, baggage hip 7.6m from 1990 photos; Overture height 6.11m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 (judge HELD fix, 2026-12-30)

brick colour + wall factor, true stepped Tudoresque gables with limestone copings at both passenger ends, transverse clerestory gable with S+N bands, grouped paired 6/1 sash, sill course/soffit, larger sign board.

`rounds/stage-5.gltf` saved; clean `sculpt.py` (no stage argument) builds it as
`candidate.gltf` (hash-identical, verified rc=0 via `~/.local/bin/uv run`).
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos/text; window regularity and silhouette details regression-checked.
Awaiting independent re-judge; HELD scores in `JUDGE.md` unchanged.
