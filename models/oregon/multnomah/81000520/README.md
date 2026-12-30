---
nrhp_ref: '81000520'
nrhp_refs_all:
- '81000520'
name: Sovereign Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 710 SW Madison St.
gers_id: 9f52d479-304b-493c-859c-3b4ad3d3eeb0
status: finished
publishable: true
held_reason: null
lon: -122.68183514444445
lat: 45.515937811111115
eave_height_m: 26.0
total_height_m: 28.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000520.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000520.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000520
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/81000520.py
model_file: models/oregon/multnomah/models-by-gers/9f52d479-304b-493c-859c-3b4ad3d3eeb0.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68183514444445
  lat: 45.515937811111115
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000007307fbc09fab5ec06b5d0fcb0bc246401cc3adcca5ab5ec05842d2020fc2464040deab56a6ab5ec07000a2050dc24640751f80d4a6ab5ec0ee27be350bc2464083667c04a3ab5ec00deb7c2e09c24640e226fe83a3ab5ec0e415e35707c2464042d6ae64a2ab5ec0802260be06c2464060c4e347a1ab5ec0d96d612706c246407307fbc09fab5ec06b5d0fcb0bc24640
  bbox:
  - -122.6820575
  - 45.5158128
  - -122.6816256
  - 45.5160831
  index_anchor_offset_m: 3.01
---

# 81000520 — Sovereign Hotel

710 SW Madison St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9f52d479-304b-493c-859c-3b4ad3d3eeb0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000520.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000520 — Sovereign Hotel (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 9st Georgian Sovereign Hotel, tapestry brick/peach terra cotta east/north, reverse-L light court, masonry base, cornice; historic photo east/north

Model: bespoke `pipeline/manual/81000520.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 501 m2, GERS `9f52d479-304b-493c-859c-3b4ad3d3eeb0`).
Eave 26.0 m, total 28.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
base/cornice bands absent; belt bands and storefront added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/81000520.py`; packet `models/oregon/by-gers/9f52d479-304b-493c-859c-3b4ad3d3eeb0/model.gltf` +
`metadata.json` (663163 bytes, sha256 823bc9299b08…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/81000520-Text.pdf`), nomination photos viewed (`81000520-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: azimuth to east/north corner, masonry base + entablature/parapet bands, floating awning removed. Regenerated bespoke script (no procedural generator), render3 saved: render3.
