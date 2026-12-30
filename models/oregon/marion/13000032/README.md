---
nrhp_ref: '13000032'
nrhp_refs_all:
- '13000032'
name: Ek, Magnus and Emma, House
state: oregon
county: Marion
county_slug: marion
city: Silverton
address: 729 S. Water St.
gers_id: 21bde686-2339-4bb6-bf36-fc496f85bb20
status: finished
publishable: true
held_reason: null
lon: -122.77904396000001
lat: 45.00186266
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000032.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000032.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000032
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: **publishable | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/13000032.py
model_file: models/oregon/marion/models-by-gers/21bde686-2339-4bb6-bf36-fc496f85bb20.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.77904396000001
  lat: 45.00186266
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000003618343eddb15ec0348463963d8046400c570740dcb15ec0e8c479933a8046401a53b0c6d9b15ec070743a353c8046404314ddc4dab15ec0bc3324383f8046403618343eddb15ec0348463963d804640
  bbox:
  - -122.7791286
  - 45.0017876
  - -122.778917
  - 45.0019293
  index_anchor_offset_m: 1.73
---

# 13000032 — Ek, Magnus and Emma, House

729 S. Water St., Silverton, Marion County, Oregon.

Status **finished**. GERS `21bde686-2339-4bb6-bf36-fc496f85bb20`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000032.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**13000032 Ek, Magnus and Emma, House, Silverton — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/13000032-Text.pdf`, `13000032-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Stick/Queen Anne 2st+attic cross-gable coved shiplap fish-scale gables, central hip + cross gables W/S, hipped bay N, wraparound veranda W+S turned posts, octagonal turret tent roof rear wing, fronts SW; Photos PDF stub, photos embedded in Text

Model: bespoke script `pipeline/manual/13000032.py`, rooted in Overture footprint
21bde686-2339-4bb6-bf36-fc496f85bb20 (148 m2, Overture height 3.7581992149353027 m, None floors,
match score 55.0). Eave 6.2 m, total 9.4 m, roof
hip, front azimuth 240 deg. Features coded explicitly in the
script from the evidence above (porch/columns/bays/dormers/chimneys/bands/
parapet/crest/awning/balconies as documented). No generic generator, no photo
textures; inference labelled in gaps.

Iterations: render1 (render1) compared with nomination photos.
Largest discrepancy: front-edge selection chose the longest edge within 60 deg
of the front azimuth, putting porch/bay/crest features on a side elevation for
short-front houses, and a few height/azimuth calls (Holmes piazza front,
Honeyman warehouse height, Jantzen sawtooth tone, Imperial Garage azimuth).
Fix applied before render2: front edge = closest-azimuth edge (tie: longest),
plus those per-building corrections. Render2 (render2) re-checked
against photos; remaining differences are footprint mismatch (if held above),
fine ornament simplification, and unseen-elevation inference.

Gaps: Unseen elevations inferred from footprint bay rhythm; undocumented inference; Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

Files: packet `models/oregon/by-gers/21bde686-2339-4bb6-bf36-fc496f85bb20/` (model.gltf, 101858 bytes,
sha256 3a6da23f4490188a..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/13000032.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/13000032-Text.pdf`), nomination photos viewed (`13000032-Photos.pdf`, embedded Text photos), render2 compared with photo/text.
Largest discrepancy fix: wraparound veranda and cross gables fragmented, rear turret missing vs embedded photos; attached veranda with rail/posts, front gable and octagonal turret with tent roof; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
