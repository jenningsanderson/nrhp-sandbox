---
nrhp_ref: '89002124'
nrhp_refs_all:
- '89002124'
name: Honeyman Hardware Company Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 832 NW. Hoyt
gers_id: 41cb078b-15b3-4a13-a504-7a63af51e0d3
status: held
publishable: false
held_reason: Footprint 952m2 31x31m h10.5/2fl is only a fragment of 200x200ft complex (7st warehouse+stable+retail);
  needs rematch/split by mass
lon: -122.6805735
lat: 45.5270572
eave_height_m: 23.0
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002124.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002124.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002124
quality:
  verdict: held
  held_reason: Footprint 952m2 31x31m h10.5/2fl is only a fragment of 200x200ft complex (7st warehouse+stable+retail);
    needs rematch/split by mass
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **held** — Footprint 952m2 31x31m h10.5/2fl is only a fragment
    of 200x200ft complex (7st warehouse+stable+retail); needs rematch/split by mass | Verdict: held —
    Footprint 952m2 31x31m h10.5/2fl is only a fragment of 200x200ft complex (7st warehouse+stable+retail);
    needs rematch/split by mass'
sculpt: sculpt.py
source_script: pipeline/manual/89002124.py
model_file: models/oregon/multnomah/models-by-gers/41cb078b-15b3-4a13-a504-7a63af51e0d3.gltf
index: models/oregon/multnomah/index.yaml
---

# 89002124 — Honeyman Hardware Company Building

832 NW. Hoyt, Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 952m2 31x31m h10.5/2fl is only a fragment of 200x200ft complex (7st warehouse+stable+retail); needs rematch/split by mass. GERS `41cb078b-15b3-4a13-a504-7a63af51e0d3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89002124.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment

## Gaps

- Unseen elevations inferred from footprint bay rhythm; undocumented inference
- Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: **held** — Footprint 952m2 31x31m h10.5/2fl is only a fragment of 200x200ft complex (7st warehouse+stable+retail); needs rematch/split by mass | Verdict: held — Footprint 952m2 31x31m h10.5/2fl is only a fragment of 200x200ft complex (7st warehouse+stable+retail); needs rematch/split by mass

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89002124 Honeyman Hardware Company Building, Portland — manual model review (tranche 23)**

Verdict: **held** — Footprint 952m2 31x31m h10.5/2fl is only a fragment of 200x200ft complex (7st warehouse+stable+retail); needs rematch/split by mass

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/89002124-Text.pdf`, `89002124-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Honeyman complex whole 200x200ft block: 1903 1st brick stable, 1912 7st RC warehouse deep-red basketweave brick 6 bays tripartite windows base/shaft/cornice-attic penthouses+water tank, 1920 retail S; footprint is only part; photos to verify which mass

Model: bespoke script `pipeline/manual/89002124.py`, rooted in Overture footprint
41cb078b-15b3-4a13-a504-7a63af51e0d3 (952 m2, Overture height 10.5 m, 2 floors,
match score 55.0). Eave 23.0 m, total 24.0 m, roof
flat, front azimuth 0 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/41cb078b-15b3-4a13-a504-7a63af51e0d3/` (model.gltf, 461119 bytes,
sha256 48083f6cd9475264..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/89002124.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: held — Footprint 952m2 31x31m h10.5/2fl is only a fragment of 200x200ft complex (7st warehouse+stable+retail); needs rematch/split by mass
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89002124-Text.pdf`), nomination photos viewed (`89002124-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: warehouse penthouses/water tank and tripartite bays missing on fragment footprint; added penthouse, water tank, cornice-attic band and tripartite panels; held confirmed; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
