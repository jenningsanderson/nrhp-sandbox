---
nrhp_ref: '78002329'
nrhp_refs_all:
- '78002329'
name: Hibbert, William, House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 426 5th St.
gers_id: cb76a596-3280-444a-aed4-aa0636eeeeb1
status: finished
publishable: true
held_reason: null
lon: -123.07823577142857
lat: 45.21961365714286
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002329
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
source_script: pipeline/manual/78002329.py
model_file: models/oregon/yamhill/models-by-gers/cb76a596-3280-444a-aed4-aa0636eeeeb1.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.07823577142857
  lat: 45.21961365714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000bdc282fb01c55ec0928bd6f61b9c4640ee1ba90801c55ec0c91a9a571a9c4640e833fb97ffc45ec04bc56b031c9c4640582b24aa01c55ec03101648d1f9c4640815ce2c803c55ec092fb67171d9c4640e10b93a902c55ec07530ac2c1b9c4640bdc282fb01c55ec0928bd6f61b9c4640
  bbox:
  - -123.078356
  - 45.2195539
  - -123.0781002
  - 45.2197129
  index_anchor_offset_m: 1.04
---

# 78002329 — Hibbert, William, House

426 5th St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `cb76a596-3280-444a-aed4-aa0636eeeeb1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002329.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002329 Hibbert, William, House, Dayton — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/78002329-Text.pdf`, `78002329-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Hibbert 2st clapboard cruciform ~30x50ft hipped cedar roof variegated gables jerkinhead principal, bellcast boxed cornice returns, oval window, wraparound porch/veranda Tuscan columns turned balusters, projecting faceted bay, central+end chimneys, 1st rear wing; photos to verify front azimuth

Model: bespoke script `pipeline/manual/78002329.py`, rooted in Overture footprint
cb76a596-3280-444a-aed4-aa0636eeeeb1 (175 m2, Overture height 4.8873419761657715 m, None floors,
match score 55.0). Eave 6.4 m, total 9.2 m, roof
hip, front azimuth 135 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/cb76a596-3280-444a-aed4-aa0636eeeeb1/` (model.gltf, 111807 bytes,
sha256 f9f539fc0df57d98..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/78002329.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/78002329-Text.pdf`), nomination photos viewed (`78002329-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: wraparound verandah, faceted bay and jerkinhead gable missing; added verandah/columns/rail, bay and front gablet with oval window; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
