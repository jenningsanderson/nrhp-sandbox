---
nrhp_ref: '93000452'
nrhp_refs_all:
- '93000452'
name: American Apartment Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2093 NW. Johnson St.
gers_id: 729f00ff-bb01-4bf2-8f9a-308f49363898
status: finished
publishable: true
held_reason: null
lon: -122.69418357222223
lat: 45.52870697777777
eave_height_m: 16.8
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000452.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000452.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000452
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
source_script: pipeline/manual/93000452.py
model_file: models/oregon/multnomah/models-by-gers/729f00ff-bb01-4bf2-8f9a-308f49363898.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69418357222223
  lat: 45.52870697777777
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000012000000f1ba7ec16eac5ec06ab125f5afc34640b40c271f71ac5ec0f93dfbdbafc34640d841caf470ac5ec0e048a0c1a6c34640c70dbf9b6eac5ec0a5ba25dea6c34640f7bf6db76eac5ec0f0a1e991abc34640b61b333f6dac5ec0c01d4d9aabc346407543ae2f6dac5ec0b7f704e4a6c34640e18cabdb6aac5ec0bc2a06fea6c34640d56bc4dd6aac5ec02dfa545fa7c34640299831056bac5ec083f92b64aec34640c905c2a96aac5ec083b174f4aec34640700278b06aac5ec005a4fd0fb0c346406f6cd15d6dac5ec0413278f3afc346400f4d8f5c6dac5ec02f3d505dafc346401bb391906dac5ec09b215514afc346404a90b6966eac5ec0b2632310afc3464009fd4cbd6eac5ec059bcfd5eafc34640f1ba7ec16eac5ec06ab125f5afc34640
  bbox:
  - -122.6944044
  - 45.5285265
  - -122.6940102
  - 45.5288105
  index_anchor_offset_m: 15.49
---

# 93000452 — American Apartment Building

2093 NW. Johnson St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `729f00ff-bb01-4bf2-8f9a-308f49363898`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000452.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000452 American Apartment Building, Portland — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/93000452-Text.pdf`, `93000452-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1911 5st+basement H-plan red brick, rusticated base/1st story, belt courses at 2nd+5th, brick parapet (cornice removed), paired polygonal bays + balconies fl2-4 and larger 5th balcony, S Johnson St courtyard entry, W 21st Ave; photos W/S elevations, bays/balconies, light belt bands

Model: bespoke script `pipeline/manual/93000452.py`, rooted in Overture footprint
729f00ff-bb01-4bf2-8f9a-308f49363898 (772 m2, Overture height 18.6 m, 6 floors,
match score 55.0). Eave 16.8 m, total 17.6 m, roof
flat, front azimuth 180 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/729f00ff-bb01-4bf2-8f9a-308f49363898/` (model.gltf, 623955 bytes,
sha256 6fcc48dfe4574287..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/93000452.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/93000452-Text.pdf`), nomination photos viewed (`93000452-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: paired bays/balconies not legible on render2 elevation; added balcony slabs/rails at both bay positions floors 2-5 and courtyard entry canopy; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
