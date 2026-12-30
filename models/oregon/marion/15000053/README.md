---
nrhp_ref: '15000053'
nrhp_refs_all:
- '15000053'
name: DeGuire-Ludowitzki House
state: oregon
county: Marion
county_slug: marion
city: Silverton
address: 840 Water St.
gers_id: c17688cb-8700-4132-8939-fcbe3754670a
status: finished
publishable: true
held_reason: null
lon: -122.77704677142857
lat: 44.998212214285715
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000053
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
source_script: pipeline/manual/15000053.py
model_file: models/oregon/marion/models-by-gers/c17688cb-8700-4132-8939-fcbe3754670a.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.77704677142857
  lat: 44.998212214285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000003b3602f1bab15ec029441bdbc67f4640bd981c2dbdb15ec0fb3b80eac47f46407679292bbcb15ec031e5e896c27f4640776bf4c5b9b15ec0cb5bbfaac47f4640c41ca963bab15ec01e26d016c67f464041c8c38cbab15ec0b3b794f3c57f46403b3602f1bab15ec029441bdbc67f4640
  bbox:
  - -122.7771714
  - 44.9981259
  - -122.7769637
  - 44.9982561
  index_anchor_offset_m: 2.67
---

# 15000053 — DeGuire-Ludowitzki House

840 Water St., Silverton, Marion County, Oregon.

Status **finished**. GERS `c17688cb-8700-4132-8939-fcbe3754670a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/15000053.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**15000053 DeGuire-Ludowitzki House, Silverton — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/15000053-Text.pdf`, `15000053-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: ca1907 Colonial Revival foursquare 2st drop siding pyramidal hip comp shingle overhang ornate rafter tails, 1st hipped kitchen wing rear, wraparound corner porch round columns, stone foundation, hipped wall dormer front, brick chimney rear slope, faces NE; Photos PDF not-digitized stub, photos embedded in Text

Model: bespoke script `pipeline/manual/15000053.py`, rooted in Overture footprint
c17688cb-8700-4132-8939-fcbe3754670a (122 m2, Overture height 5.573728561401367 m, None floors,
match score 55.0). Eave 6.2 m, total 9.0 m, roof
hip, front azimuth 60 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/c17688cb-8700-4132-8939-fcbe3754670a/` (model.gltf, 88758 bytes,
sha256 2fd1f539e0c47518..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/15000053.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/15000053-Text.pdf`), nomination photos viewed (`15000053-Photos.pdf`, embedded Text photos), render2 compared with photo/text.
Largest discrepancy fix: wraparound porch fragmented/floating and wall dormer tiny vs embedded photos; attached full porch with columns/rail and hipped wall dormer; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
