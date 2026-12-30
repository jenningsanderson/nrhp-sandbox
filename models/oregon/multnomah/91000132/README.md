---
nrhp_ref: '91000132'
nrhp_refs_all:
- '91000132'
name: Braly, J. C., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2846 NW. Fairfax Terr.
gers_id: fae0496e-4b94-4f9c-b790-cf79d4c51c4b
status: finished
publishable: true
held_reason: null
lon: -122.7096909
lat: 45.5312839
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000132.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000132.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000132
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
source_script: pipeline/manual/91000132.py
model_file: models/oregon/multnomah/models-by-gers/fae0496e-4b94-4f9c-b790-cf79d4c51c4b.gltf
index: models/oregon/multnomah/index.yaml
---

# 91000132 — Braly, J. C., House

2846 NW. Fairfax Terr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `fae0496e-4b94-4f9c-b790-cf79d4c51c4b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000132.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000132 Braly, J. C., House, Portland — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/91000132-Text.pdf`, `91000132-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1926 Georgian Colonial brick 2st+attic+daylight basement, formal symmetrical main block + 1st garage wing, 2st entrance porch 4 Corinthian columns + pediment w/ shield window, Palladian window over entry, white woodwork/shutters, fanlights in gable ends, polygonal sunroom rear; photo W elevation portico/pediment

Model: bespoke script `pipeline/manual/91000132.py`, rooted in Overture footprint
fae0496e-4b94-4f9c-b790-cf79d4c51c4b (298 m2, Overture height 6.1 m, 2 floors,
match score 55.0). Eave 6.8 m, total 9.6 m, roof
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

Files: packet `models/oregon/by-gers/fae0496e-4b94-4f9c-b790-cf79d4c51c4b/` (model.gltf, 160688 bytes,
sha256 a22bbbd73da0d5f6..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/91000132.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/91000132-Text.pdf`), nomination photos viewed (`91000132-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: two-story Corinthian portico/pediment hidden on rear render; render3 west front, enlarged columns/pediment and Palladian window, garage wing retained; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
