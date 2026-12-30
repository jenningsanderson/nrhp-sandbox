---
nrhp_ref: '87000359'
nrhp_refs_all:
- '87000359'
name: Gabriel--Will House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 401 Third St.
gers_id: 51a83ee2-70d4-4816-9610-b78e915b0cae
status: finished
publishable: true
held_reason: null
lon: -123.0758364
lat: 45.2215482
eave_height_m: 4.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000359.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000359.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000359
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
source_script: pipeline/manual/87000359.py
model_file: models/oregon/yamhill/models-by-gers/51a83ee2-70d4-4816-9610-b78e915b0cae.gltf
index: models/oregon/yamhill/index.yaml
---

# 87000359 — Gabriel--Will House

401 Third St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `51a83ee2-70d4-4816-9610-b78e915b0cae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000359.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000359 Gabriel--Will House, Dayton — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/87000359-Text.pdf`, `87000359-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1885 Queen Anne 1.5st square+side addition 54x50ft shiplap brick foundation steep broken hip boxed eaves brackets, pedimented gable dormers front, shed dormers side/rear, front porch boxed posts, grouped 1/1 sash, metal cresting lost; photos to verify front azimuth

Model: bespoke script `pipeline/manual/87000359.py`, rooted in Overture footprint
51a83ee2-70d4-4816-9610-b78e915b0cae (238 m2, Overture height 4.86016321182251 m, None floors,
match score 55.0). Eave 4.8 m, total 8.2 m, roof
hip, front azimuth 55 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/51a83ee2-70d4-4816-9610-b78e915b0cae/` (model.gltf, 126353 bytes,
sha256 55e784b2b585443b..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/87000359.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/87000359-Text.pdf`), nomination photos viewed (`87000359-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: pedimented front dormers and front porch missing; added two gable dormers, boxed-post porch and bracket cornice; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
