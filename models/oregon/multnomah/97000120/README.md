---
nrhp_ref: '97000120'
nrhp_refs_all:
- '97000120'
name: Burrell Heights Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2903--2919 S.E. Clay St.
gers_id: fbd4f516-6a5d-46bb-b730-c106f9594c04
status: finished
publishable: true
held_reason: null
lon: -122.63585094666668
lat: 45.51141219333333
eave_height_m: 7.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000120.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000120.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000120
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000120.py
model_file: models/oregon/multnomah/models-by-gers/fbd4f516-6a5d-46bb-b730-c106f9594c04.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63585094666668
  lat: 45.51141219333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f0000005e17d929b1a85ec011e9126976c146407659a725b1a85ec07a45a6327bc146401b1f775bb3a85ec0cd4301367bc14640a4bd665eb3a85ec0a5468dae77c14640f75c01e0b3a85ec03a0664af77c14640b69b85e2b3a85ec0b8bdeebe74c14640ceaf41bab3a85ec024fe17be74c146408ceec5bcb3a85ec0ea7b0dc171c1464030a24852ada85ec0967db2bd71c14640a703594fada85ec047020d3675c14640b7031a11b1a85ec0593fec3b75c1464082638511b1a85ec07da53d6f74c14640e0096245b2a85ec03be4c17174c1464081ea1f44b2a85ec03a68c06a76c146405e17d929b1a85ec011e9126976c14640
  bbox:
  - -122.6359793
  - 45.5112836
  - -122.635578
  - 45.5115726
  index_anchor_offset_m: 5.09
---

# 97000120 — Burrell Heights Apartments

2903--2919 S.E. Clay St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `fbd4f516-6a5d-46bb-b730-c106f9594c04`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000120.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Burrell Heights Apartments (97000120) — Portland**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2st Mission L-plan legs along 29th/Clay courtyard, stucco parapet arched windows tile accents, basement S leg, photos S/W street elevations
- Model: 2 modelled floors, eave 7.4 m, total 8.2 m, flat roof, principal-facade azimuth 180°
- Root: Overture footprint/GERS `fbd4f516-6a5d-46bb-b730-c106f9594c04`, footprint area 559 m², queue height 7.9 m / floors 2, match score 78.9 (medium), NRHP point distance 3.1 m
- Bespoke features: arch; crests(b,FRONT,EAVE,6); awning_front(b,FRONT,3.4,0.5,1.1)
- Render1 → render2: Render1 flat roof read as red tile slab; recoloured neutral behind stucco parapet.
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/97000120.py`, render1, render2, `models/oregon/by-gers/fbd4f516-6a5d-46bb-b730-c106f9594c04/model.gltf`, `models/oregon/by-gers/fbd4f516-6a5d-46bb-b730-c106f9594c04/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: Mission parapet/crests and long awning removed, Chicago-window rhythm widened per Sec7/photos. Regenerated bespoke script (no procedural generator), render3 saved: render3.
