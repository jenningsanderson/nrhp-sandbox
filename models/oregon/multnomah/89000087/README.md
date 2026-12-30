---
nrhp_ref: '89000087'
nrhp_refs_all:
- '89000087'
name: Italian Gardeners and Ranchers Association Market Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1305--37 SE Union
gers_id: d3efee86-9ff9-4531-8d23-398c84729f33
status: finished
publishable: true
held_reason: null
lon: -122.66226925714285
lat: 45.51336522857143
eave_height_m: 10.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000087
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000087.py
model_file: models/oregon/multnomah/models-by-gers/d3efee86-9ff9-4531-8d23-398c84729f33.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66226925714285
  lat: 45.51336522857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000e0000006bd84a4368aa5ec0e09c11a5bdc14640a67796c569aa5ec0755ce8a5bdc1464023f59eca69aa5ec0013beddfabc14640a7d9f28068aa5ec06d7b16dfabc14640f3d71a0060aa5ec0f0fd0ddaabc146409a7ee4315eaa5ec05b3e37d9abc1464005bf0d315eaa5ec04166c28aaec1464071ff36305eaa5ec09f76f86bb2c1464011e0f42e5eaa5ec03d00f3dab6c14640b2c0b22d5eaa5ec065cf543ebac146401d01dc2c5eaa5ec0cf5f329fbdc146406a25be245faa5ec0cf5f329fbdc146406e2f0ed363aa5ec0225e8da2bdc146406bd84a4368aa5ec0e09c11a5bdc14640
  bbox:
  - -122.662707
  - 45.5130569
  - -122.661998
  - 45.5136001
  index_anchor_offset_m: 7.86
---

# 89000087 — Italian Gardeners and Ranchers Association Market Building

1305--37 SE Union, Portland, Multnomah County, Oregon.

Status **finished**. GERS `d3efee86-9ff9-4531-8d23-398c84729f33`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000087.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000087 — Italian Gardeners and Ranchers Association Market Building (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1922 Italian Gardeners market, reinforced concrete square plan full basement, flat roof full parapet, 8 bays stepped pilasters, east display windows upper multi-pane casements, loading bays north/south docks west, parapet frieze flower motifs; photo east elevation

Model: bespoke `pipeline/manual/89000087.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 3331 m2, GERS `d3efee86-9ff9-4531-8d23-398c84729f33`).
Eave 8.8 m, total 9.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
pilaster/frieze band too subtle; strengthened parapet band and glazing. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/89000087.py`; packet `models/oregon/by-gers/d3efee86-9ff9-4531-8d23-398c84729f33/model.gltf` +
`metadata.json` (317708 bytes, sha256 1be8c8a2af53…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/89000087-Text.pdf), nomination photos viewed (89000087-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: eave raised 8.8->10.2m toward Overture height/photo proportions, parapet frieze band added, display/upper casement panels enlarged.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
