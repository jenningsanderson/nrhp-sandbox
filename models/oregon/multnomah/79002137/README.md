---
nrhp_ref: '79002137'
nrhp_refs_all:
- '79002137'
name: Nicholas-Lang House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2030 SW Vista Ave.
gers_id: b1917c69-5f30-4306-9448-c3b7f6c5c222
status: finished
publishable: true
held_reason: null
lon: -122.69711247777778
lat: 45.51213938888889
eave_height_m: 9.0
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002137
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
source_script: pipeline/manual/79002137.py
model_file: models/oregon/multnomah/models-by-gers/b1917c69-5f30-4306-9448-c3b7f6c5c222.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69711247777778
  lat: 45.51213938888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001b000000aab0636d9dac5ec010c182458fc14640d38b35b79dac5ec004b7a4598fc146405c131ca89dac5ec0225a86938fc14640622c78769eac5ec03f598c1590c146402c47c8409eac5ec02d0208c490c146403260240f9fac5ec027874f3a91c14640e407f87f9fac5ec0f279c5538fc14640eab0c22d9fac5ec06fc9bb348fc146407f9eab529fac5ec04031b2648ec146400266be839fac5ec03a2cc36e8ec146407820578fa0ac5ec0367bfbce8ac146407fcf59b09eac5ec0e30c0fab89c146402ce807bf9eac5ec01335875a89c14640a4946b659dac5ec00d4a3db088c146407a747ee59cac5ec0efb490db8ac14640cdb7f41e9dac5ec0062571fb8ac1464045bde0d39cac5ec0957dfc4a8cc14640572b6e379cac5ec06ba22a018cc14640fe6fdbad9bac5ec0ed7a0ed18dc14640bd83e9c59aac5ec0ffd192228dc14640db40704b9aac5ec0640795b88ec146406fe305c79bac5ec05d16139b8fc14640f2c1210a9cac5ec082f22d628ec1464009490b3c9cac5ec02e22e5828ec1464051f86c1d9cac5ec0dbadc0eb8ec1464032384a5e9dac5ec02e64647f8fc14640aab0636d9dac5ec010c182458fc14640
  bbox:
  - -122.6972998
  - 45.5119839
  - -122.6969174
  - 45.5122445
  index_anchor_offset_m: 4.37
---

# 79002137 — Nicholas-Lang House

2030 SW Vista Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b1917c69-5f30-4306-9448-c3b7f6c5c222`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002137.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002137 — Nicholas-Lang House, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 3st Queen Anne wood/stone basement asymmetrical roof, pyramidal observation tower, wrap veranda/porch, bays, massive W end chimney, flare-top chimneys; photo N/W historic
Model: eave 9.0m total 12.8m, rooted in Overture footprint/GERS b1917c69-5f30-4306-9448-c3b7f6c5c222 (395m2), bespoke script pipeline/manual/79002137.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/79002137.py; models/oregon/by-gers/b1917c69-5f30-4306-9448-c3b7f6c5c222/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/79002137.py`: observation tower REMOVED c.1924 per S7: no new tower; wrap veranda + massive end chimney instead.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
