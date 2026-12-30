---
nrhp_ref: '83002147'
nrhp_refs_all:
- '83002147'
name: Paulson, John E. and Christina, House
state: oregon
county: Coos
county_slug: coos
city: Coquille
address: 86 N. Dean St.
gers_id: 255bcbb5-b808-49e8-ba95-01a8f53b4d49
status: finished
publishable: true
held_reason: null
lon: -124.18447422941178
lat: 43.17461544705882
eave_height_m: 6.6
total_height_m: 12.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002147.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002147.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002147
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
source_script: pipeline/manual/83002147.py
model_file: models/oregon/coos/models-by-gers/255bcbb5-b808-49e8-ba95-01a8f53b4d49.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.18447422941178
  lat: 43.17461544705882
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000011000000796fb147cd0b5fc0b534b742589645407aff1f27cc0b5fc00e38013c58964540a983bc1ecc0b5fc06058fe7c5b964540f0fb372fce0b5fc0ef12e6875b9645405b3c612ece0b5fc007dfeaef5b964540eff89bf5ce0b5fc0ef9c1cf45b9645405490fa46cf0b5fc0366387e75b964540e9abf58fcf0b5fc0dd0319a65b9645407e99deb4cf0b5fc0968565225b9645407894efbecf0b5fc0fb08579b5a964540f511f8c3cf0b5fc0853a51b75896454031444e5fcf0b5fc0c7fbccb458964540c6032560cf0b5fc044ef9e4d589645409654127ece0b5fc05c316d4958964540f673547fce0b5fc0382d78d157964540d88ef348cd0b5fc09230c2ca57964540796fb147cd0b5fc0b534b74258964540
  bbox:
  - -124.184556
  - 43.1745542
  - -124.1843335
  - 43.1746812
  index_anchor_offset_m: 2.42
---

# 83002147 — Paulson, John E. and Christina, House

86 N. Dean St., Coquille, Coos County, Oregon.

Status **finished**. GERS `255bcbb5-b808-49e8-ba95-01a8f53b4d49`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002147.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Paulson, John E. and Christina, House (83002147) — Coquille**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2st+basement/attic Queen Anne 30x49ft steep gable cross-gables, rounded bay conical tower spire, wrap veranda NW Doric bowed corner, shiplap+patterned shingle gables/tower, faces W, photos W/NW
- Model: 2 modelled floors, eave 6.6 m, total 12.1 m, gable roof, principal-facade azimuth 270°
- Root: Overture footprint/GERS `255bcbb5-b808-49e8-ba95-01a8f53b4d49`, footprint area 212 m², queue height 5.064172267913818 m / floors None, match score 79.3 (medium), NRHP point distance 1.9 m
- Bespoke features: tower_corner(b,FRONT,1,3.2,10.5,3.2,mat='wall',octagon=True); porch_front(b,FRONT,0.85,2.2,3.2,6); bay_front(b,FRONT,2,EAVE,0.2,2.6); chimneys(b,1,TOTAL)
- Render1 → render2: Render1 conical tower on wrong corner; flipped to opposite front corner and raised.
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/83002147.py`, render1, render2, `models/oregon/by-gers/255bcbb5-b808-49e8-ba95-01a8f53b4d49/model.gltf`, `models/oregon/by-gers/255bcbb5-b808-49e8-ba95-01a8f53b4d49/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: rounded corner tower moved to NW veranda corner and enlarged, wrap veranda deepened per Sec7/photos. Regenerated bespoke script (no procedural generator), render3 saved: render3.
