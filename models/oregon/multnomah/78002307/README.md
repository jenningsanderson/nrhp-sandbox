---
nrhp_ref: '78002307'
nrhp_refs_all:
- '78002307'
name: Bay E, West Ankeny Car Barns
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2706 NE Couch St.
gers_id: da6acccf-e3ad-473b-863b-1d9e129e4736
status: finished
publishable: true
held_reason: null
lon: -122.63793946000001
lat: 45.52329368
eave_height_m: 5.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002307.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002307.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002307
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
source_script: pipeline/manual/78002307.py
model_file: models/oregon/multnomah/models-by-gers/da6acccf-e3ad-473b-863b-1d9e129e4736.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63793946000001
  lat: 45.52329368
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000005fd38382d2a85ec05e8c37e801c346408decef11d6a85ec06ac427f801c34640e0185d39d6a85ec0ae4c535ff1c24640c43cd0afd2a85ec06758d647f1c246405fd38382d2a85ec05e8c37e801c34640
  bbox:
  - -122.6380752
  - 45.5229883
  - -122.6378485
  - 45.5234976
  index_anchor_offset_m: 5.83
---

# 78002307 — Bay E, West Ankeny Car Barns

2706 NE Couch St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `da6acccf-e3ad-473b-863b-1d9e129e4736`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002307.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002307 Bay E, West Ankeny Car Barns, Portland — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/78002307-Text.pdf`, `78002307-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1911 Bay E car barn 1st brick 50x185ft, continuous monitor skylight on truss roof, S face projecting brick courses, metal sash, N end open to Couch St (now enclosed); photos S face arched/monitor profile, long brick side, tall industrial windows

Model: bespoke script `pipeline/manual/78002307.py`, rooted in Overture footprint
da6acccf-e3ad-473b-863b-1d9e129e4736 (953 m2, Overture height 7.1 m, 2 floors,
match score 55.0). Eave 5.6 m, total 7.4 m, roof
barrel, front azimuth 180 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/da6acccf-e3ad-473b-863b-1d9e129e4736/` (model.gltf, 99370 bytes,
sha256 8258707e563def66..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/78002307.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/78002307-Text.pdf`), nomination photos viewed (`78002307-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: barrel roof misstated monitor-skylight truss roof; replaced with low gable planes plus continuous raised monitor with clerestory glazing; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
