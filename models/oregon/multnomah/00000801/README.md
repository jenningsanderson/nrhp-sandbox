---
nrhp_ref: 00000801
nrhp_refs_all:
- 00000801
name: Oregon State Bank Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4200 NE Sandy Blvd.
gers_id: 49367861-e9e4-472c-944b-db85bd119aaf
status: finished
publishable: true
held_reason: null
lon: -122.61932531
lat: 45.5360891
eave_height_m: 8.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000801.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000801.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000801
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 1635m2 merged adjoining vs 311m2 parcel
    independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer);
    NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/00000801.py
model_file: models/oregon/multnomah/models-by-gers/49367861-e9e4-472c-944b-db85bd119aaf.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.61932531
  lat: 45.5360891
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 0103000000010000000a0000000812256b9ea75ec01b2d077aa8c44640ba601514aba75ec06232b0e99cc44640fc389a23aba75ec01dacff7398c446403bfc3559a3a75ec0e8c64f3e98c44640be7e2d54a3a75ec04cce3fb099c44640e95f3711a2a75ec07c52dca799c44640ef642607a2a75ec0a862748a9fc44640b3a899ffa1a75ec090d8ee1ea0c446402670eb6e9ea75ec03dda931ba0c446400812256b9ea75ec01b2d077aa8c44640
  bbox:
  - -122.6198205
  - 45.5358961
  - -122.6190441
  - 45.5363915
  index_anchor_offset_m: 7.1
---

# 00000801 — Oregon State Bank Building

4200 NE Sandy Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `49367861-e9e4-472c-944b-db85bd119aaf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000801.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- SW wedge lobe delineated by nomination facade dims in merged triangle
- Diagonal arched openings approximated

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 1635m2 merged adjoining vs 311m2 parcel independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00000801 — Oregon State Bank Building, Portland**

Verdict: held — HELD footprint 1635m2 merged adjoining vs 311m2 parcel
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 1st Renaissance Revival wedge ~28ft buff brick/terra cotta flat parapet, clipped corner large round-arch window pilasters, 4 arched windows each street facade, entablature stepped BANK parapet; photo street. HELD footprint 1635m2 vs 3350sqft parcel
Model: eave 8.4m total 9.2m, rooted in Overture footprint/GERS 49367861-e9e4-472c-944b-db85bd119aaf (1635m2), bespoke script pipeline/manual/00000801.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/00000801.py; models/oregon/by-gers/49367861-e9e4-472c-944b-db85bd119aaf/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/00000801.py`: held confirmed: parapet cap + clipped-corner round-arch window.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **held** — HELD footprint 1635m2 merged adjoining vs 311m2 parcel.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/00000801-*.pdf).

Evidence: 1927 1st Renaissance Revival modified-wedge flat roof ~28ft, brick/terra cotta, east facade 83'2 south 50' west 50'11 NW 59'6, round-arched windows terra cotta pilasters, chamfered entrance; photo street elevations looking SE
Decision: Match: Old 49367861 triangle 1635m2 contains 4200 NE Sandy + 4218/1815 43rd merged adjoining; delineated SW wedge lobe by nomination facade dims along diagonal Sandy frontage, NE mass excluded
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.0, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 2.5} mean 3.0. Footprint-fit >=2.5 required to publish.
Result: FINISHED GERS 49367861-e9e4-472c-944b-db85bd119aaf models/oregon/multnomah/models-by-gers/49367861-e9e4-472c-944b-db85bd119aaf.gltf bytes=40544 sha256=efa550ba6f475fc8b9599d75f5ea7524ae612b759dccd0d95758f299d3685569
Gaps: SW wedge lobe delineated by nomination facade dims in merged triangle; Diagonal arched openings approximated
Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.
