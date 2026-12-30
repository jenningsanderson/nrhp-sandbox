---
nrhp_ref: '80003373'
nrhp_refs_all:
- '80003373'
name: Osborn Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 205 SE Grand Ave.
gers_id: 55147615-4a6f-43c4-b67c-470c07365ceb
status: finished
publishable: true
held_reason: null
lon: -122.66104737142858
lat: 45.521383785714285
eave_height_m: 11.9
total_height_m: 14.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003373.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003373.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003373
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable (not held). Script `pipeline/manual/80003373.py`,
    renders render1/render2/render3. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003373.py
model_file: models/oregon/multnomah/models-by-gers/55147615-4a6f-43c4-b67c-470c07365ceb.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66104737142858
  lat: 45.521383785714285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000061b8d3251aa5ec03381c75cbec246408398953751aa5ec042cb5fc6b9c24640e51137024caa5ec0b31078bbb9c2464027d3b2ff4baa5ec0d56a5908bcc2464068942efd4baa5ec0a5c6df51bec24640d227a8974eaa5ec0b603bf57bec24640061b8d3251aa5ec03381c75cbec24640
  bbox:
  - -122.6612071
  - 45.5212931
  - -122.660888
  - 45.5214344
  index_anchor_offset_m: 1.59
---

# 80003373 — Osborn Hotel

205 SE Grand Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `55147615-4a6f-43c4-b67c-470c07365ceb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003373.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Ground-floor storefronts altered (text) - modelled as generic storefront openings, original segmental sash lost
- Overture heightM 16.2 exceeds 3-story+parapet form in photos/text; modelled total 14.3 to chimney, eave 11.9 - lidar height unexplained, flagged
- Belvedere omitted as removed before nomination; corner bay simplified

## Judge / review summary

Review verdicts: Verdict: publishable (not held). Script `pipeline/manual/80003373.py`, renders render1/render2/render3. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003373 Osborn Hotel, Portland — manual review**

Verdict: publishable (not held). Script `pipeline/manual/80003373.py`, renders render1/render2/render3.
### Evidence read/viewed
- Nomination text Sec.7 (cache Text.pdf): 1893, 50x85 ft rectangle, 3 stories + full basement + low attic, load-bearing brick, Italianate/Second Empire, stucco-encased pilasters, slanted corner bay (belvedere removed), pent-roof cornice between 1st/upper stories, string cornices, pent-roofed upper cornice on coved scroll brackets, segmental 2nd-floor windows with hood moulds/keyblocks, square 3rd-floor windows, built-up asphalt roof sloping to rear, north-parapet brick chimneys, fire escapes front+north.
- Photos viewed (7-photo packet, contact sheet + individual): NE corner view (storefronts, corner bay, fire escape), south elevation, north cornice detail, interiors.
- Queue: footprint 15.5x24.9 m matches 50x85 ft; GERS 55147615-4a6f-43c4-b67c-470c07365ceb, heightM 16.2, area 386 m2, high confidence.
### Model
Footprint-rooted brick mass, eave 11.9 m, bracketed cornice + sloped mansardic pent parapet to flat roof 13.55 m, chimneys to 14.3 m; pilasters east/north, storefronts, segmental 2nd / square 3rd windows, chamfered NE corner bay, fire-escape platforms east+north, plainer south/west.
### Iterations
1. Render1 (az35, SE): principal NE corner hidden, storefront glass oversized, corner bay protruded, parapet read as dark slab.
2. Render2 (az125, NE photo viewpoint): storefronts narrowed, corner bay shrunk/inset, sloped pent parapet + inset flat roof, thinner fire escapes. Compared vs photo 1: massing, bay rhythm, cornice and corner now read correctly.
### Gaps
- Ground-floor storefronts altered per text; modelled as generic storefront openings, original segmental sash lost.
- Overture heightM 16.2 conflicts with 3-story+parapet form in text/photos; not adopted, flagged in metadata heightNote.
- Belvedere omitted (removed pre-nomination); bracket scrollwork simplified to cornice band.

### Independent review (iteration 3)
Reviewer did not sculpt this model. Re-read cache nomination Text (Sec.7), viewed cache Photos packet (contact sheet), render2, script and metadata; fixed largest discrepancy, reran script for render3, viewed render3.
- Verdict: publishable (not held) — preserved.
- Fix: Pilasters were 4 fins per half-edge; text says elevations divided into three bays bounded by pilasters — reset to 3-bay divisions E+N, slimmer/prouder less; upper windows shortened/narrowed (render2 near floor-to-floor); fire-escape solid rail slabs replaced with open rails+posts; roof lightened; corner-bay glass moved proud of diagonal face (was buried).
- Residual gaps: Corner bay still reads as a plain chamfered pier in painter render; storefronts generic (altered, per text); Overture heightM 16.2 conflict remains flagged.
