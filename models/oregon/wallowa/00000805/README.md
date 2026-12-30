---
nrhp_ref: 00000805
nrhp_refs_all:
- 00000805
name: Wallowa County Courthouse
state: oregon
county: Wallowa
county_slug: wallowa
city: Enterprise
address: 101 S. River St.
gers_id: 943d760c-b397-4539-84fd-71f441f0467a
status: finished
publishable: true
held_reason: null
lon: -117.27689782
lat: 45.425097
eave_height_m: 11.25
total_height_m: 19.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000805.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000805.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000805
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **PUBLISHABLE | Verdict: **PUBLISHABLE preserved independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/00000805.py
model_file: models/oregon/wallowa/models-by-gers/943d760c-b397-4539-84fd-71f441f0467a.gltf
index: models/oregon/wallowa/index.yaml
anchor:
  lon: -117.27689782
  lat: 45.425097
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d8f5662fb6515dc0c356bf886cb64640ed365e70bc515dc0fe124c906cb64640a054fb74bc515dc0bac61d2565b646408b130434b6515dc07f0a911d65b64640d8f5662fb6515dc0c356bf886cb64640
  bbox:
  - -117.2771275
  - 45.4249608
  - -117.2767447
  - 45.4251881
  index_anchor_offset_m: 3.9
---

# 00000805 — Wallowa County Courthouse

101 S. River St., Enterprise, Wallowa County, Oregon.

Status **finished**. GERS `943d760c-b397-4539-84fd-71f441f0467a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000805.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Dormer count/placement approximate; paired-window rhythm simplified to even bays
- Shed additions modelled at documented E/N locations, simplified

## Judge / review summary

Review verdicts: Verdict: **PUBLISHABLE | Verdict: **PUBLISHABLE preserved independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00000805 — Wallowa County Courthouse — REVIEW**

Verdict: **PUBLISHABLE**
Script: `pipeline/manual/00000805.py` · Renders: render1, render2 (viewed)
Sources: Wikipedia structure section + Wikimedia photo viewed (substitute). Nomination PDFs were NOT in `conflation/oregon/cache/` and NPS was not fetched per instruction; substitute sources are labelled in metadata materials. No claim of nomination photo review.

### Evidence used
1909-10 Bowlby stone 92x76ft, west facade; 2st+attic+basement; segmental paired windows; white cornice; charcoal hip roof; gable projections w/ semicircular windows + diamond shingles; dormers; west cupola, top 65ft; 3 brick chimneys

### Iterations (render vs substitute photo)
Render1: gable triangles oversized, dormers floating, chimneys tall, hip roof flat. Fix: smaller gablets, dormers lowered, chimneys shortened, ridge 15.2->16.3m, manual pyramid cupola cap. Render2: stone mass/paired arched windows/cornice/tower match photo; cupola cap + far dormers show painter-sort flattening (renderer artifact, depth-tested glTF unaffected).

### Gaps / held reason
Nomination cache ABSENT, NPS not fetched — nomination NOT read/photo-reviewed. N/E elevations text-only; dormer placement approximate. Footprint 29.8x25m vs documented 28x23m — acceptable.

### Independent review (2026-12-27, reviewer did not sculpt)
Verdict: **PUBLISHABLE preserved**
Sources now in cache: Nomination Text Sec.7 read; Photos pp.1-10 viewed (photos 1-5). This supersedes the sculptor's cache-absent/substitute-only claim above.
Render2 viewed vs nomination; largest discrepancies fixed, script rerun as iteration 3, render3 viewed:
- Hip roof ridge lowered 16.3 -> 14.9 (below cupola base) + lesser upper hip section per Sec.7
- Gable triangles corrected: two gabled projections each on W/E flanking entries with semicircular windows; N/S are hip-roofed projections (low caps), not gables
- Tower narrowed to documented 14x14ft; solid dark cupola glass replaced with open posts + horn mass + pyramid cap/finial to 19.85m (65ft); semicircular tower window + COURT HOUSE panel
- Chimneys repositioned (centre + pair on E gable roofs); ca.1960 shed additions added E/N; dormers shrunk
Remaining gaps: Paired-window rhythm simplified to even bays; dormer placement approximate. Render3 painter shows far gablets/shed through roof (artifact).
