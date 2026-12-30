---
nrhp_ref: '82003742'
nrhp_refs_all:
- '82003742'
name: Burke-Clark House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2610 NW Cornell Rd.
gers_id: 5b26d15d-5c9f-4cea-9599-3ec389e83b8f
status: finished
publishable: true
held_reason: null
lon: -122.70506956190476
lat: 45.52970377142857
eave_height_m: 4.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003742.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003742.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003742
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82003742.py
model_file: models/oregon/multnomah/models-by-gers/5b26d15d-5c9f-4cea-9599-3ec389e83b8f.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70506956190476
  lat: 45.52970377142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 010300000001000000150000004ad3a0681ead5ec09180d1e5cdc3464079573d601ead5ec06c00db66cfc346401a4f04711ead5ec03caa5093cfc34640f011d66b1fad5ec0ef0c09cecfc34640c059efdc20ad5ec0a8ea7992cfc34640cb7ad6da20ad5ec02be33a21cfc34640cbd6fa2221ad5ec06ca4b61ecfc346405475ea2521ad5ec02b9b83b1cfc3464083948e2823ad5ec0a8ea7992cfc346406b3bb71a23ad5ec09d4830d5ccc34640e9a7ee8021ad5ec0cdfadef0ccc346406c41ef8d21ad5ec0395be5aecac346400d56f72320ad5ec01b1428bdcac3464090d8ee1e20ad5ec0e0151cb9c9c346402cd1feac1ead5ec0c2ce5ec7c9c34640a94e07b21ead5ec0fdcc6acbcac34640bb18b95d1ead5ec0276085a5cbc346406d3656621ead5ec03ee4d29dccc346407912222a1ead5ec08bdd3eabccc346404a777c201ead5ec04fbf55e8cdc346404ad3a0681ead5ec09180d1e5cdc34640
  bbox:
  - -122.7052709
  - 45.5295936
  - -122.7049638
  - 45.5297792
  index_anchor_offset_m: 1.97
---

# 82003742 — Burke-Clark House

2610 NW Cornell Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `5b26d15d-5c9f-4cea-9599-3ec389e83b8f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003742.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003742 — Burke-Clark House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Colonial Revival Dutch gambrel 1908 Doyle, 2st+basement+attic ridge N-S east principal, brick 1st/shingles upper, east 3 unequal bays recessed entry, Chicago windows north, polygonal bay south, flared gambrel pierced 2nd wall 3 dormers pediment/lunette, veranda east/south brick balusters, garage/squash west 1917, sawtooth gambrel south. Photos east dormers/bays, north/south gambrel

Model: bespoke `pipeline/manual/82003742.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 346 m2, GERS `5b26d15d-5c9f-4cea-9599-3ec389e83b8f`).
Eave 4.6 m, total 10.4 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gambrel scaled 0.80 to footprint.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/82003742.py`; packet `models/oregon/by-gers/5b26d15d-5c9f-4cea-9599-3ec389e83b8f/model.gltf` +
`metadata.json` (145491 bytes, sha256 e8e4bcc829469f6b…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/82003742.py`: east veranda and polygonal south bay were missing from the gambrel mass; added columned veranda and bay, dormers retained. Regenerated; render3 viewed (render3). Verdict: Publishable.
