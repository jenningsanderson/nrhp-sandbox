---
nrhp_ref: '93001509'
nrhp_refs_all:
- '93001509'
name: Koski Building
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 241 N. Broadway
gers_id: 75dd8fce-5934-4c5f-a731-e28e45eeecd8
status: held
publishable: false
held_reason: Footprint 928m2 square 30.3x30.4m vs nomination 50x100ft lot (464m2); merges Tioga Hotel/adjacent
  mass N, needs rematch/split
lon: -124.2134055
lat: 43.3681775
eave_height_m: 9.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001509.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001509.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001509
quality:
  verdict: held
  held_reason: Footprint 928m2 square 30.3x30.4m vs nomination 50x100ft lot (464m2); merges Tioga Hotel/adjacent
    mass N, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **held** — Footprint 928m2 square 30.3x30.4m vs nomination
    50x100ft lot (464m2); merges Tioga Hotel/adjacent mass N, needs rematch/split | Verdict: held — Footprint
    928m2 square 30.3x30.4m vs nomination 50x100ft lot (464m2); merges Tioga Hotel/adjacent mass N, needs
    rematch/split'
sculpt: sculpt.py
source_script: pipeline/manual/93001509.py
model_file: models/oregon/coos/models-by-gers/75dd8fce-5934-4c5f-a731-e28e45eeecd8.gltf
index: models/oregon/coos/index.yaml
---

# 93001509 — Koski Building

241 N. Broadway, Coos Bay, Coos County, Oregon.

Status **held** — held: Footprint 928m2 square 30.3x30.4m vs nomination 50x100ft lot (464m2); merges Tioga Hotel/adjacent mass N, needs rematch/split. GERS `75dd8fce-5934-4c5f-a731-e28e45eeecd8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001509.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations inferred from footprint bay rhythm; undocumented inference
- Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: **held** — Footprint 928m2 square 30.3x30.4m vs nomination 50x100ft lot (464m2); merges Tioga Hotel/adjacent mass N, needs rematch/split | Verdict: held — Footprint 928m2 square 30.3x30.4m vs nomination 50x100ft lot (464m2); merges Tioga Hotel/adjacent mass N, needs rematch/split

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001509 Koski Building, Coos Bay — manual model review (tranche 23)**

Verdict: **held** — Footprint 928m2 square 30.3x30.4m vs nomination 50x100ft lot (464m2); merges Tioga Hotel/adjacent mass N, needs rematch/split

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/93001509-Text.pdf`, `93001509-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Koski 1926 2st+mezzanine RC stucco 50x100ft lot E front Broadway, triple brackets pseudo-tile trim, centered flat arch KOSKI BLDG, 2ft parapet, diagonal storefront entrances, mezzanine window band, 8/1 sash, party wall Tioga Hotel N; photos to verify

Model: bespoke script `pipeline/manual/93001509.py`, rooted in Overture footprint
75dd8fce-5934-4c5f-a731-e28e45eeecd8 (928 m2, Overture height None m, None floors,
match score 55.0). Eave 9.6 m, total 10.4 m, roof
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

Files: packet `models/oregon/by-gers/75dd8fce-5934-4c5f-a731-e28e45eeecd8/` (model.gltf, 238402 bytes,
sha256 e16e89636da86f11..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/93001509.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: held — Footprint 928m2 square 30.3x30.4m vs nomination 50x100ft lot (464m2); merges Tioga Hotel/adjacent mass N, needs rematch/split
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/93001509-Text.pdf`), nomination photos viewed (`93001509-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: east front mezzanine band, centered KOSKI arch panel and diagonal entries not legible; added mezzanine glazing, arch panel, brackets and storefront; held confirmed; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
