---
nrhp_ref: 07000926
nrhp_refs_all:
- 07000926
name: Smith, Alfred H. and Mary E., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1806 SW High St.
gers_id: 17ed00b3-d245-44bf-bebf-837938ab4553
status: finished
publishable: true
held_reason: null
lon: -122.6988098
lat: 45.506806927777774
eave_height_m: 5.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000926.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000926.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000926
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/07000926.py
model_file: models/oregon/multnomah/models-by-gers/17ed00b3-d245-44bf-bebf-837938ab4553.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6988098
  lat: 45.506806927777774
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000012000000cb9d9960b8ac5ec0b1b7de80e0c046408ac51451b8ac5ec0e021d62ce1c04640d15735adb9ac5ec0daa61da3e1c0464042e268d8b9ac5ec0167d4ff6e0c0464059c57652baac5ec034f21e0ce1c04640d6ccb5c3baac5ec07086d162dfc04640ee81b119bbac5ec077bf0af0ddc04640cac2d7d7baac5ec0e2d121cbddc04640d0f5d8f1baac5ec00cc79860ddc0464071c22918baac5ec0dc8ab3d8dcc04640066bf706baac5ec018a36428ddc04640184f4efeb8ac5ec077f35487dcc0464042cefbffb8ac5ec01e4c2fd6dcc046403dcca843b8ac5ec01ef00a8edcc04640a8ca5246b7ac5ec093e6ea22e0c0464096e99788b7ac5ec075cd3f55e0c04640fb3bdba3b7ac5ec0f821252ce0c04640cb9d9960b8ac5ec0b1b7de80e0c04640
  bbox:
  - -122.6989197
  - 45.50673
  - -122.6986862
  - 45.5068859
  index_anchor_offset_m: 1.31
---

# 07000926 — Smith, Alfred H. and Mary E., House

1806 SW High St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `17ed00b3-d245-44bf-bebf-837938ab4553`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000926.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**07000926 — Smith, Alfred H. and Mary E., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st Arts&Crafts brick 1st stucco half-story, jerkinhead roof interior+exterior end chimneys, daylight basement veranda Doric columns; photo front

Model: bespoke `pipeline/manual/07000926.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 207 m2, GERS `17ed00b3-d245-44bf-bebf-837938ab4553`).
Eave 5.2 m, total 9.2 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: jerkinhead shallow, stucco half-story band weak; ridge raised. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/07000926.py`; packet `models/oregon/by-gers/17ed00b3-d245-44bf-bebf-837938ab4553/model.gltf` +
`metadata.json` (97959 bytes, sha256 8ce42583c993…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: tall narrow stained-glass tower, jerkinhead roof and Doric veranda missing; tower gablet with tall arch, brick lower/stucco upper bands and columned veranda added.

Regenerated from bespoke `pipeline/manual/07000926.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
