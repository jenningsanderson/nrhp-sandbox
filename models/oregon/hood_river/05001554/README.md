---
nrhp_ref: '05001554'
nrhp_refs_all:
- '05001554'
name: Heilbronner Block
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 100-118 Third St.
gers_id: a55bb12c-3b21-4357-b5fa-b8ecd26b3a2f
status: finished
publishable: true
held_reason: null
lon: -121.51355326666668
lat: 45.70933208333333
eave_height_m: 12.6
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001554.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001554.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001554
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
source_script: pipeline/manual/05001554.py
model_file: models/oregon/hood_river/models-by-gers/a55bb12c-3b21-4357-b5fa-b8ecd26b3a2f.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.51355326666668
  lat: 45.70933208333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000600000012b81a7edc605ec034ec9c0bc8da4640c5beae70dc605ec0c5591135d1da4640c3c9479cdf605ec095d5743dd1da4640f364eda5df605ec05d9324bec9da4640e74306a8df605ec09a27d714c8da464012b81a7edc605ec034ec9c0bc8da4640
  bbox:
  - -121.5136509
  - 45.7092299
  - -121.5134546
  - 45.7095105
  index_anchor_offset_m: 7.02
---

# 05001554 — Heilbronner Block

100-118 Third St., Hood River, Hood River County, Oregon.

Status **finished**. GERS `a55bb12c-3b21-4357-b5fa-b8ecd26b3a2f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001554.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05001554 Heilbronner Block, Hood River — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/05001554-Text.pdf`, `05001554-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Heilbronner 3st+mezzanine Chicago steel frame 50x100ft tan brick N/E, base/shaft/capital, stucco crenellated parapet paired pilasters corbelled panels, tripartite windows 7x8ft, storefronts arched transoms E4/N3 bays, skylights, chimney W parapet; photos to verify

Model: bespoke script `pipeline/manual/05001554.py`, rooted in Overture footprint
a55bb12c-3b21-4357-b5fa-b8ecd26b3a2f (467 m2, Overture height None m, None floors,
match score 55.0). Eave 12.6 m, total 13.6 m, roof
flat, front azimuth 90 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/a55bb12c-3b21-4357-b5fa-b8ecd26b3a2f/` (model.gltf, 203405 bytes,
sha256 8fbe613a463a4f47..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/05001554.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/05001554-Text.pdf`), nomination photos viewed (`05001554-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: arched-transom storefronts and tripartite windows missing; added storefront panels, paired pilasters and crenellated parapet emphasis; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
