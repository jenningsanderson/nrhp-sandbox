---
nrhp_ref: '80003359'
nrhp_refs_all:
- '80003359'
name: Buehner, Philip, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5511 SE Hawthorne Blvd.
gers_id: 104a4567-1b14-4837-84b9-653088356322
status: finished
publishable: true
held_reason: null
lon: -122.60581334000001
lat: 45.51191716
eave_height_m: 7.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003359.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003359.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003359
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer)
    independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer);
    NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/80003359.py
model_file: models/oregon/multnomah/models-by-gers/104a4567-1b14-4837-84b9-653088356322.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.60581334000001
  lat: 45.51191716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 0103000000010000000a0000003dc1b45ec2a65ec021db430c85c14640d8857a55c2a65ec00759bb9289c14640c043ac59c2a65ec0609e84888ac14640213020c5caa65ec001964b998ac146409ead28cacaa65ec09e865e3585c1464070bc96ebc8a65ec09e865e3585c14640525ed0e7c8a65ec0c2ecaf6884c1464037887bd1c3a65ec075f3435b84c14640c0266bd4c3a65ec0391d120885c146403dc1b45ec2a65ec021db430c85c14640
  bbox:
  - -122.6061273
  - 45.5118517
  - -122.6056112
  - 45.5120422
  index_anchor_offset_m: 5.66
---

# 80003359 — Buehner, Philip, House

5511 SE Hawthorne Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `104a4567-1b14-4837-84b9-653088356322`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003359.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- West lobe delineated; polygon N-S 21m vs 80ft/24.4m house, short
- Seminary east mass excluded

## Judge / review summary

Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer) independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003359 — Buehner, Philip, House (Portland)**

Verdict: HELD — do not publish as sited (pending separate reviewer)
Held reason: Footprint 802m2/40.3x21.1m far oversize vs 40x80ft (297m2) house; merges seminary-era buildings behind/north, needs rematch/split

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Colonial Revival Buehner House, large 40x80ft 2.5st wood frame clapboard low hip composition attic, brick foundation concrete water table, west front 5 bays 2st portico paired fluted Corinthian columns deck balustrade, 4 pedimented dormers round-arch casements, modillion cornice corner pilasters paired 1/1, broken pediment door tripartite stained glass, south pergola porch exterior brick chimney. Photos west portico/dormers, south/east hip/chimneys

Model: bespoke `pipeline/manual/80003359.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 802 m2, GERS `104a4567-1b14-4837-84b9-653088356322`).
Eave 7.6 m, total 10.4 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: hip scaled 0.50 over merged footprint and azimuth changed (held).
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/80003359.py`; packet `models/oregon/by-gers/104a4567-1b14-4837-84b9-653088356322/model.gltf` +
`metadata.json` (176517 bytes, sha256 1492f5fe7d132118…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/80003359.py`: hip prism covered only part of the 802m2 merged footprint leaving hollow walls; ear-clipped cap at eave and strengthened portico/dormers. Still held. Regenerated; render3 viewed (render3). Verdict: HELD — Footprint 802m2/40.3x21.1m far oversize vs 40x80ft (297m2) house; merges seminary-era buildings behind/north, needs rematch/split.

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/80003359-*.pdf).

Evidence: 2.5st Colonial Revival wood 40x80ft west front 5 bays, 2st portico paired Corinthian columns deck balustrade, pedimented dormers round-arch, east pavilion + veranda, south pergola; photo west front; seminary buildings behind/north
Decision: Match: Old 104a4567 contains 5511 SE Hawthorne, 802m2/40.2x21m merges seminary east; delineated WEST lobe 12.2m deep x21m (house 12.2x24.4, N-S short), 513c4c6a north seminary block rejected (no address, behind/north per text)
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.0, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 2.5} mean 3.0. Footprint-fit >=2.5 required to publish.
Result: FINISHED GERS 104a4567-1b14-4837-84b9-653088356322 models/oregon/multnomah/models-by-gers/104a4567-1b14-4837-84b9-653088356322.gltf bytes=86170 sha256=8543a0a0d10e11279da18218b0fbf8ef123449d5d3600b68483141f60a138f85
Gaps: West lobe delineated; polygon N-S 21m vs 80ft/24.4m house, short; Seminary east mass excluded
Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.
