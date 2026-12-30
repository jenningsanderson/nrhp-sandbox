---
nrhp_ref: '88001312'
nrhp_refs_all:
- '88001312'
name: Young, John Eben, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 916 S.W. King St.
gers_id: 4d44339d-72c1-456f-9e03-01c4980e1864
status: finished
publishable: true
held_reason: null
lon: -122.69516388540056
lat: 45.521734327672114
eave_height_m: 7.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001312.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001312.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001312
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Held for
    rematch after independent review. independentReviewNote: same-agent critical judge render1-3 (depth
    2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/88001312.py
model_file: models/oregon/multnomah/models-by-gers/4d44339d-72c1-456f-9e03-01c4980e1864.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69516388540056
  lat: 45.521734327672114
  method: footprint centroid (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 01030000000100000005000000bbbe6ac07bac5ec0a06010a2c6c24640af9d83c27bac5ec0455156c2c9c24640a1116c5c7fac5ec00490dac4c9c24640f40fc75f7fac5ec0fa635a9bc6c24640bbbe6ac07bac5ec0a06010a2c6c24640
  bbox:
  - -122.6952743
  - 45.521686
  - -122.6950532
  - 45.5217825
  index_anchor_offset_m: 0.0
---

# 88001312 — Young, John Eben, House

916 S.W. King St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `4d44339d-72c1-456f-9e03-01c4980e1864`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001312.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- East 5m of rectangle is rear deck/extra mass, modelled low not as house
- Gambrel dormer simplified

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Held for rematch after independent review. independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001312 — Young, John Eben, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st Colonial Revival frame 40x34ft, intersecting hip roof 4 dormers (west facade gambrel dormer), 2 corbelled brick chimneys, patterned frieze; photo west facade

Model: bespoke `pipeline/manual/88001312.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 184 m2, GERS `4d44339d-72c1-456f-9e03-01c4980e1864`).
Eave 7.0 m, total 11.0 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: hip shallow, dormers buried; ridge raised, dormers enlarged. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/88001312.py`; packet `models/oregon/by-gers/4d44339d-72c1-456f-9e03-01c4980e1864/model.gltf` +
`metadata.json` (103574 bytes, sha256 63fac02f12a6…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held for rematch after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: DEMOTED: footprint 184m2/17.2x10.7m contradicts 40x34ft (126m2) house; gambrel west dormer enlarged, porch columns and corbelled chimneys added but held for rematch.

Regenerated from bespoke `pipeline/manual/88001312.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/88001312-*.pdf).

Evidence: 2.5st Colonial Revival stuccoed brick 40x34ft, intersecting hip, 4 dormers (west gambrel dormer), 2 corbelled chimneys, patterned frieze, rear east deck; photo west facade
Decision: Match: Old 4d44339d contains 916 SW King Ave but rectangle 17.3x10.8m/184m2 vs 12.2x10.4m house; delineated WEST lobe 12.2m deep, east 5m = rear deck/extra mass not modelled as house volume; 4b6c1ee0 840 King rejected neighbour
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 3.0} mean 3.2. Footprint-fit >=2.5 required to publish.
Result: FINISHED GERS 4d44339d-72c1-456f-9e03-01c4980e1864 models/oregon/multnomah/models-by-gers/4d44339d-72c1-456f-9e03-01c4980e1864.gltf bytes=88672 sha256=534e58df35103736ee5b89802f53d94a65cd2b4e8a0f43fbc3f1975bf6b67b1f
Gaps: East 5m of rectangle is rear deck/extra mass, modelled low not as house; Gambrel dormer simplified
Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.
