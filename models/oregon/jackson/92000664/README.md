---
nrhp_ref: '92000664'
nrhp_refs_all:
- '92000664'
name: Sweeney, Dr. Charles T. and Mary, House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 2336 Table Rock Rd.
gers_id: f9e80d1f-dbe8-4c93-a614-a9e49ca3efb3
status: finished
publishable: true
held_reason: null
lon: -122.88464118571427
lat: 42.352115271428566
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000664.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000664.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000664
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED
    publishable->held by reviewer) independentReviewNote: same-agent critical judge second/third pass
    (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/92000664.py
model_file: models/oregon/jackson/models-by-gers/f9e80d1f-dbe8-4c93-a614-a9e49ca3efb3.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.88464118571427
  lat: 42.352115271428566
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000007000000383a9d1a9eb85ec0fcfecd8b132d454031a53f459fb85ec0f6419605132d4540614381889eb85ec06f0ed76a0f2d4540e56f8cae9cb85ec08764123f102d4540e510cc2c9db85ec002f04fa9122d454068791edc9db85ec05c97755a122d4540383a9d1a9eb85ec0fcfecd8b132d4540
  bbox:
  - -122.8847211
  - 42.352033
  - -122.8845631
  - 42.352159
  index_anchor_offset_m: 2.32
---

# 92000664 — Sweeney, Dr. Charles T. and Mary, House

2336 Table Rock Rd., Medford, Jackson County, Oregon.

Status **finished**. GERS `f9e80d1f-dbe8-4c93-a614-a9e49ca3efb3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000664.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Alcove merged in polygon
- Bullseye dormers simplified

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED publishable->held by reviewer) independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000664 — Sweeney, Dr. Charles T. and Mary, House (Medford)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st French Renaissance Sweeney house, asymmetrical mass, high hip roof clipped gables, bullseye dormers, brick/stucco, multilight casements; photo west front/south

Model: bespoke `pipeline/manual/92000664.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 242 m2, GERS `81e3ad6e-228f-422c-a8dc-99b039a61a4f`).
Eave 7.4 m, total 11.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
clipped gables/dormers missing; gablet, dormers, bay and chimney added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/92000664.py`; packet `models/oregon/by-gers/81e3ad6e-228f-422c-a8dc-99b039a61a4f/model.gltf` +
`metadata.json` (142913 bytes, sha256 051c564f88dc…).

### Independent review (separate agent, did not sculpt)
Verdict: held (DEMOTED publishable->held by reviewer)
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/92000664-Text.pdf`), nomination photos viewed (`92000664-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: DEMOTED by reviewer; chimney moved from floating edge to central corbelled position, bay lowered, clipped gable reduced. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason (reviewer demotion): Footprint 242m2 bbox about 21x26m contradicts nomination squarish 32x36ft house plus 8ft alcove (about 120m2); merges surrounding mass, needs rematch/split. Machine-readable held flag set in packet metadata.
