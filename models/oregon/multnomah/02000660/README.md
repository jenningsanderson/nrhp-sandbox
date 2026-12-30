---
nrhp_ref: '02000660'
nrhp_refs_all:
- '02000660'
name: Hines, Pierre Rossiter and Charlotte, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 02393 SW. Military Rd.
gers_id: 0beef5aa-e907-49f1-a9d7-4268747efa0d
status: finished
publishable: true
held_reason: null
lon: -122.65575168571429
lat: 45.44205221428571
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000660.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000660.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000660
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
source_script: pipeline/manual/02000660.py
model_file: models/oregon/multnomah/models-by-gers/0beef5aa-e907-49f1-a9d7-4268747efa0d.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65575168571429
  lat: 45.44205221428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000039a16bbaf9a95ec0127a47d796b84640f26d0be0f7a95ec050340f6091b846402fd7474cf5a95ec0de16d11b93b8464082e90f28f6a95ec0489341a495b846407b99cd88f7a95ec0c0c9dbb694b846406fba6587f8a95ec01893a3a597b8464039a16bbaf9a95ec0127a47d796b84640
  bbox:
  - -122.6558672
  - 45.4419365
  - -122.6555968
  - 45.4421279
  index_anchor_offset_m: 5.34
---

# 02000660 — Hines, Pierre Rossiter and Charlotte, House

02393 SW. Military Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0beef5aa-e907-49f1-a9d7-4268747efa0d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000660.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02000660 Hines, Pierre Rossiter and Charlotte, House, Portland — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/02000660-Text.pdf`, `02000660-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Hines 2st+attic Colonial Revival gabled, brick W+lower E/S cedar shingle wing/upper, 5-bay W facade central pedimented portico slender columns barrel-vault fan, shutters, bay windows E Palladian door terrace, 3 brick chimneys, dormers, 2st N wing; photos to verify

Model: bespoke script `pipeline/manual/02000660.py`, rooted in Overture footprint
0beef5aa-e907-49f1-a9d7-4268747efa0d (200 m2, Overture height 7.3 m, 2 floors,
match score 55.0). Eave 6.6 m, total 9.8 m, roof
gable, front azimuth 244 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/0beef5aa-e907-49f1-a9d7-4268747efa0d/` (model.gltf, 129010 bytes,
sha256 52c082e04f550257..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/02000660.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/02000660-Text.pdf`), nomination photos viewed (`02000660-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: roof fan warped into triangle with floating chimneys and portico hidden; true gable overlay, central pedimented portico with slender columns, dormers and three chimneys; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
