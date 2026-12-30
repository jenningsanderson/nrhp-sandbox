---
nrhp_ref: '74001711'
nrhp_refs_all:
- '74001711'
name: Portland City Hall
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1220 SW 5th Ave.
gers_id: f69a1f47-4e3b-41a7-a081-9efb39e57b88
status: finished
publishable: true
held_reason: null
lon: -122.679059540625
lat: 45.5150087
eave_height_m: 17.0
total_height_m: 18.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001711.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001711.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001711
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001711.py
model_file: models/oregon/multnomah/models-by-gers/f69a1f47-4e3b-41a7-a081-9efb39e57b88.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.679059540625
  lat: 45.5150087
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000020000000fe2c962279ab5ec096d63accf2c1464027c0b0fc79ab5ec0d39e37baefc146405c74b2d47aab5ec07925242df0c146409156c6d07bab5ec0bd3ac780ecc14640c1ddfe017bab5ec0c3b57f0aecc1464061a417b57bab5ec0ac376a85e9c14640857afa087cab5ec011a1b6b2e9c14640d8d1dd1a7dab5ec0de0f2ed3e5c14640b8b7b64b76ab5ec07a281b20e2c14640e2f7808a74ab5ec0e021d62ce1c146405a00097973ab5ec07ff3870be5c146402fc03e3a75ab5ec0aeb9a3ffe5c14640ffaecf9c75ab5ec0e49e5335e6c146402976340e75ab5ec0485e8c37e8c1464048a9842774ab5ec0000eebd7e7c146409560713873ab5ec08fc8d2e2e7c14640d769a4a572ab5ec0a7c2e96ee8c146408ae6012c72ab5ec07d57a945e9c14640c0417bf571ab5ec0e2a65027eac14640efc517ed71ab5ec0b73b10feeac14640ba6a9e2372ab5ec03a0087f5ebc146404eb4ab9072ab5ec0daaf9696ecc14640cbbbea0173ab5ec0d434de0cedc1464042ec4ca173ab5ec04b091c64edc1464084f57f0e73ab5ec062fdfa7cefc1464048ddcebe72ab5ec050920953efc146409797570971ab5ec05c887a66eec146408b1de8fc6fab5ec019a1e936f2c146403d635fb271ab5ec00dab7823f3c146402ecbd76578ab5ec04c18cdcaf6c146402103797679ab5ec090ff5dfaf2c14640fe2c962279ab5ec096d63accf2c14640
  bbox:
  - -122.6795108
  - 45.5146843
  - -122.6787102
  - 45.515344
  index_anchor_offset_m: 4.24
---

# 74001711 — Portland City Hall

1220 SW 5th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f69a1f47-4e3b-41a7-a081-9efb39e57b88`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001711.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001711 — Portland City Hall, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 4st Renaissance Revival granite 200x110ft, articulated floors entablature bracketed cornice balustrade urns, porte-cochere loggia, apsidal wing pavilions; photo W front
Model: eave 17.0m total 18.6m, rooted in Overture footprint/GERS f69a1f47-4e3b-41a7-a081-9efb39e57b88 (2500m2), bespoke script pipeline/manual/74001711.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/74001711.py; models/oregon/by-gers/f69a1f47-4e3b-41a7-a081-9efb39e57b88/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/74001711.py`: parapet deck cap + bracketed cornice/balustrade band + porte-cochere columns + urns.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
