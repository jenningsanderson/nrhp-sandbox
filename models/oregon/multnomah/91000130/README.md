---
nrhp_ref: '91000130'
nrhp_refs_all:
- '91000130'
name: Cardwell--Parrish House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 7543 SW. Fulton Park Blvd.
gers_id: 265cdcf4-abbc-4b69-b135-c14461ac949c
status: finished
publishable: true
held_reason: null
lon: -122.67419427142856
lat: 45.46969915714286
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000130.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000130.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000130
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
source_script: pipeline/manual/91000130.py
model_file: models/oregon/multnomah/models-by-gers/265cdcf4-abbc-4b69-b135-c14461ac949c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67419427142856
  lat: 45.46969915714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000000ae2f20e26ab5ec0af3ced951ebc46408e25074724ab5ec01a7d16951ebc46402f06c54524ab5ec02405bb0622bc464051b92ea127ab5ec0e3433f0922bc46407b38dca227ab5ec092cd55f31cbc4640d5415e0f26ab5ec0fd0d7ff21cbc46400ae2f20e26ab5ec0af3ced951ebc4640
  bbox:
  - -122.6742942
  - 45.4696334
  - -122.6740889
  - 45.4697887
  index_anchor_offset_m: 4.07
---

# 91000130 — Cardwell--Parrish House

7543 SW. Fulton Park Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `265cdcf4-abbc-4b69-b135-c14461ac949c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000130.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000130 Cardwell--Parrish House, Portland — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/91000130-Text.pdf`, `91000130-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1888 Queen Anne/Stick 2.5st+attic+basement 30x55ft, irregular gables/hips, 2+3st polygonal towers N+E, wraparound veranda 1st+2nd turned posts, shingle upper/shiplap 1st, corbelled chimney center, stained glass, front N; photo E elevation towers/veranda

Model: bespoke script `pipeline/manual/91000130.py`, rooted in Overture footprint
265cdcf4-abbc-4b69-b135-c14461ac949c (229 m2, Overture height 5.112215518951416 m, None floors,
match score 55.0). Eave 6.6 m, total 10.2 m, roof
hip, front azimuth 0 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/265cdcf4-abbc-4b69-b135-c14461ac949c/` (model.gltf, 138746 bytes,
sha256 df518340a5599df6..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/91000130.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/91000130-Text.pdf`), nomination photos viewed (`91000130-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: only one tower and flat porch slab read in render2; added second-story veranda rail/posts, cross-gable pediment and enlarged towers; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
