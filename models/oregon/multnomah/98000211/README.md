---
nrhp_ref: '98000211'
nrhp_refs_all:
- '98000211'
name: Roosevelt Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1005 SW. Park Ave.
gers_id: 75695d69-242c-4138-8506-3a1170898fcf
status: finished
publishable: true
held_reason: null
lon: -122.68267822222222
lat: 45.51773246666667
eave_height_m: 26.0
total_height_m: 26.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000211.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000211.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000211
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/98000211.py
model_file: models/oregon/multnomah/models-by-gers/75695d69-242c-4138-8506-3a1170898fcf.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68267822222222
  lat: 45.51773246666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000002ea7a90ab2ab5ec03509de9046c246408146448cb2ab5ec077267ed646c24640c896e5ebb2ab5ec07155d97745c24640995a0064b2ab5ec0487a072e45c24640107459f1b2ab5ec0ba3b212a43c246400d874ac8acab5ec08662e1da3fc246408461c092abab5ec066ad574744c2464064eb19c2b1ab5ec0ed84f29947c246402ea7a90ab2ab5ec03509de9046c24640
  bbox:
  - -122.6827968
  - 45.5175737
  - -122.682347
  - 45.5178101
  index_anchor_offset_m: 9.44
---

# 98000211 — Roosevelt Hotel

1005 SW. Park Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `75695d69-242c-4138-8506-3a1170898fcf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000211.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture height 11.9m contradicted by 8 stories in text/photo (floors=8 agrees) - height from story count, not Overture; light court modelled as footprint notch only, court interior not volumed; sign lettering as trim strip

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**98000211 Roosevelt Hotel, Portland — REVIEW**

Status: **publishable**

Evidence: Cache Text read + Photos viewed (NE corner, S elevation, cornice detail, interior). 1924 8-story red comb-faced brick + cream terra cotta, 50x100ft to lot lines, east 3-bay + north 6-bay facades, belt above 2nd on pilasters, belt above 7th, classical cornice, paired 10/1 upper windows, 8/8 2nd, elaborate ground floor, arched entry+canopy, recessed 8th panels, blade sign NE, fire escape, utilitarian S/W, light court. Footprint main 31.4x16.0m.

Iteration (render1 -> render2, vs photo/substitute): Render1: fire-escape platforms read as checker column. Render2: platforms thinned/halved; 8-story brick grid, pale belts/cornice, storefront base read vs corner photo.

Gaps/held: Overture height 11.9m contradicted by 8 stories (floors=8 agrees) - eave 26.0m from story count; light court as footprint notch only; sign lettering as trim strip.

Script: `pipeline/manual/98000211.py` · Renders: render1, render2

### Iteration 3 — Independent review (reviewer did not sculpt)
Re-read cache Text Sec.7, viewed Photos pp.1-8 (N/W corner, E entrance, N elevation x2) and render2. Largest discrepancies: fire escape only on east every other floor (photos show it on north facade too, every floor), blade sign flat against east face instead of projecting at NE corner, recessed 8th panels wrongly on north and reading as windows, upper windows short, cornice thin. Fixed: fire-escape platforms every floor east + both ends of north facade, blade sign reoriented projecting east at NE corner, recessed panels east-between-bays only and smaller, taller upper/2nd windows, heavier cornice. Rerun script arg 3, render3 viewed vs N/E photos: 8-story brick grid, belts/cornice, storefront base, fire escapes read correctly.

Metadata: iterations=3, independentReview recorded, renders include render3. Held: no. Verdict: **publishable**.
