---
nrhp_ref: '90000828'
nrhp_refs_all:
- '90000828'
name: Rosenberg, Dr. J. J., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1792 SW. Montgomery Dr.
gers_id: 9e9a654b-3126-4381-afa6-03f8ad9f3021
status: finished
publishable: true
held_reason: null
lon: -122.69731298947367
lat: 45.51560581052632
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000828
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
source_script: pipeline/manual/90000828.py
model_file: models/oregon/multnomah/models-by-gers/9e9a654b-3126-4381-afa6-03f8ad9f3021.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69731298947367
  lat: 45.51560581052632
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000013000000e4350aa49fac5ec0be9aa84a00c24640ded4f6659fac5ec05e8c37e801c24640dd860783a1ac5ec04630c4a002c246409b0aa7bba1ac5ec017b25f1c01c2464072e71d02a2ac5ec065abcb2901c2464042a89c40a2ac5ec0362d67a5ffc146408fcf1a72a2ac5ec024a8d02f00c246402a4c29f9a2ac5ec03795fbd3fcc1464013cb773aa1ac5ec0799e2e41fcc146407edd8e15a1ac5ec07fb78a0ffdc14640600c9bb7a0ac5ec0eac9a1eafcc14640d223a188a0ac5ec0bab59613fec14640192f27b2a0ac5ec001aa132bfec14640c0e6c182a0ac5ec0c55d1844ffc14640f09b0cd89fac5ec0adbf2500ffc14640ea23f0879fac5ec02a99524dffc14640970e8c729fac5ec065df15c1ffc14640d2e1218c9fac5ec077a62b3300c24640e4350aa49fac5ec0be9aa84a00c24640
  bbox:
  - -122.6974471
  - 45.5155107
  - -122.6972289
  - 45.5157052
  index_anchor_offset_m: 1.25
---

# 90000828 — Rosenberg, Dr. J. J., House

1792 SW. Montgomery Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9e9a654b-3126-4381-afa6-03f8ad9f3021`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000828.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000828 — Rosenberg, Dr. J. J., House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Tudor 1933 Herzog, asymmetrical N-S 66x33ft basement+2 floors east exposed, stucco/half-timber stone brick, wood shingle roof hip+gable, east 3-sided 3-story bay conservatory/study half-timber cloverleaf pyramidal roof finial, balconies bay windows stone archways, casements. Photos east bay half-timber, brick balcony

Model: bespoke `pipeline/manual/90000828.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 218 m2, GERS `9e9a654b-3126-4381-afa6-03f8ad9f3021`).
Eave 6.6 m, total 9.8 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gable scaled 0.85 and azimuth changed to show east bay.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/90000828.py`; packet `models/oregon/by-gers/9e9a654b-3126-4381-afa6-03f8ad9f3021/model.gltf` +
`metadata.json` (115715 bytes, sha256 2eb8723a4430c897…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/90000828.py`: three-story half-timbered bay read as a plain prism; added half-timber bands, balcony and arched entry. Regenerated; render3 viewed (render3). Verdict: Publishable.
