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
lon: -122.70965361481483
lat: 45.53130021111111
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
anchor:
  lon: -122.70965361481483
  lat: 45.53130021111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001b0000007bef14176cad5ec0d42c2ba803c44640274a42226dad5ec01b07037404c44640512278326ead5ec0d5a82caf01c44640397018166dad5ec017563bd400c44640f2eec8586dad5ec065694c2d00c44640db25602a6cad5ec09bde6a42ffc3464022a7afe76bad5ec0eec220faffc3464052e9cce26aad5ec0a7e8482effc34640b2f105d26aad5ec0f40fc75fffc34640c41d143969ad5ec0e967452ffec34640ad3a06bf68ad5ec07dc5bf74ffc34640d7016b3068ad5ec054bcdb06ffc3464066602ef367ad5ec065b1039dffc34640a7f0fb9268ad5ec0ca76741200c446401836148868ad5ec00c66023400c446409ab2d30f6aad5ec0170e846401c44640291197d269ad5ec0f97e0f0302c44640f9ce79d76aad5ec04059e7ce02c446406a1492cc6aad5ec0ed889eef02c44640a0e238f06aad5ec0347d1b0703c44640171637c96aad5ec03407527303c44640f9e582e96aad5ec0c279820e04c446400591a0536bad5ec0639f5b4304c446409fdf9cb66bad5ec033edac2704c446406f8912e36bad5ec0ce273cb203c44640a557b9066cad5ec0e6971cd203c446407bef14176cad5ec0d42c2ba803c44640
  bbox:
  - -122.7098509
  - 45.5311946
  - -122.7094696
  - 45.5313859
  index_anchor_offset_m: 3.42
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
