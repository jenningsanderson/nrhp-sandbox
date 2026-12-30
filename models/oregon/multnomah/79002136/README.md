---
nrhp_ref: '79002136'
nrhp_refs_all:
- '79002142'
- '79002136'
name: Multnomah County Courthouse
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1021 SW 4th Ave.
gers_id: 64ecdd7f-fb33-4882-afe2-18559454939e
status: finished
publishable: true
held_reason: null
lon: -122.67820595
lat: 45.51634765
eave_height_m: 30.0
total_height_m: 32.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002136.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002136.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002136
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: HELD footprint 3685m2/79x78m exceeds 160ft-square (2378m2) courthouse and fills
    light court/grounds; oversize merged polygon
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable, held=false preserved. Footprint 60.8m square
    = text 200ft square, exact address/name evidence; Photos pp.1/3 (S+E, E+N) checked. Duplicate-GERS
    flag: queue also claims this GERS for 79002142 U.S. Courthouse (score 55, point-only) vs this ref
    score 126.7 exact-address - trap is… independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002136.py
model_file: models/oregon/multnomah/models-by-gers/64ecdd7f-fb33-4882-afe2-18559454939e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67820595
  lat: 45.51634765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000452c62d861ab5ec0b6bddd921cc246400fd7c5c86dab5ec09b9141ee22c2464066b15e5672ab5ec06873412212c246406666666666ab5ec0839fddc60bc246406886432564ab5ec07f390e1714c24640452c62d861ab5ec0b6bddd921cc24640
  bbox:
  - -122.6788536
  - 45.5159844
  - -122.677847
  - 45.516691
  index_anchor_offset_m: 10.23
---

# 79002136 — Multnomah County Courthouse

1021 SW 4th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `64ecdd7f-fb33-4882-afe2-18559454939e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002136.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 3685m2/79x78m exceeds 160ft-square (2378m2) courthouse and fills light court/grounds; oversize merged polygon

## Gaps

- Central courtyard/1951 annex interior to solid Overture footprint, not modelled (hidden by attic mass); ornament (lions heads/rondels) omitted; AC units in photo omitted
- Independent review render2->3: Attic box 52m->55m (recess 4.4m->2.9m = 9.5ft, text 8-10ft), hip flattened (eave 22.55, ridge 22.91, ridge_frac 0.85; text 'very slightly hipped', was pyramid), attic windows enlarged. Remaining: Courtyard/1951 annex interior to solid footprint, ornament omitted (labelled).

## Judge / review summary

Review verdicts: Verdict: Publishable, held=false preserved. Footprint 60.8m square = text 200ft square, exact address/name evidence; Photos pp.1/3 (S+E, E+N) checked. Duplicate-GERS flag: queue also claims this GERS for 79002142 U.S. Courthouse (score 55, point-only) vs this ref score 126.7 exact-address - trap is… independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002136 Multnomah County Courthouse (Portland) — MANUAL REVIEW**

Publishable (held=false). GERS 64ecdd7f-fb33-4882-afe2-18559454939e, 3,709 m² ≈ text 200 ft square, heightM 22.91 total.
Evidence: nomination Text read: 8-story Neoclassical Revival, granite 2-story pedestal (9 bays), limestone columns/pilasters/entablature, terra cotta, E/W 4-story colonnade 6 Ionic columns / 7 triple-window bays, N/S 3 wide + 2 narrow pilaster bays with 2-story windows, recessed plaster 7th–8th floors, slight-hip ribbed metal roof, 64×100 ft courtyard + 1951 3-story annex. Photos viewed (pp.1,3 + captions): S+E, E+N exteriors, tall pedestal windows, colonnade, entablature, recessed attic.
Iterations: render1 attic windows floated on outer footprint edges, attic box top fan showed as tan slopes, columns thin; render2 attic windows on inset box faces, walls-only attic + gray hip roof, thicker columns — matches photo massing.
Gaps: central courtyard/1951 annex interior to solid Overture footprint, not modelled (hidden under attic mass, labelled); carved ornament omitted; photo AC units omitted.
NOTE: pre-existing packet metadata nrhp field says 79002142 U.S. Courthouse 620 SW Main (preserved by finish()); queue/bestModel/model slug are 79002136 Multnomah County Courthouse — parent to reconcile packet nrhp field.

### INDEPENDENT REVIEW (render3)
Reviewer did not sculpt. Cache Text re-read; Photos viewed where digitized, labelled SHPO substitute re-read where cache .bad (photos NOT viewed there). Render2/script/REVIEW/metadata checked.
Largest fix: Attic box 52m->55m (recess 4.4m->2.9m = 9.5ft, text 8-10ft), hip flattened (eave 22.55, ridge 22.91, ridge_frac 0.85; text 'very slightly hipped', was pyramid), attic windows enlarged.
Verdict: Publishable, held=false preserved. Footprint 60.8m square = text 200ft square, exact address/name evidence; Photos pp.1/3 (S+E, E+N) checked. Duplicate-GERS flag: queue also claims this GERS for 79002142 U.S. Courthouse (score 55, point-only) vs this ref score 126.7 exact-address - trap is on 79002142, not this model. Stale packet nrhp block (79002142) corrected to 79002136.
Remaining gaps: Courtyard/1951 annex interior to solid footprint, ornament omitted (labelled).
Iterations: 3. Renders: render1, render2, render3.
