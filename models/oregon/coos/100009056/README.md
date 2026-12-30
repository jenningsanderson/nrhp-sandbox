---
nrhp_ref: '100009056'
nrhp_refs_all:
- '100009056'
name: Liberty Theatre
state: oregon
county: Coos
county_slug: coos
city: North Bend
address: 2100 Sherman Ave.
gers_id: 02f16447-d75f-4f25-a134-27d538a4dadf
status: finished
publishable: true
held_reason: null
lon: -124.2244745888889
lat: 43.405014155555556
eave_height_m: 11.05
total_height_m: 14.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009056.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009056.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009056
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: **PUBLISHABLE (substitute sources)** (held=false) | Verdict:
    **PUBLISHABLE_SUBSTITUTE_SOURCES** (held=false) independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100009056.py
model_file: models/oregon/coos/models-by-gers/02f16447-d75f-4f25-a134-27d538a4dadf.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.2244745888889
  lat: 43.405014155555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000d54b42d85f0e5fc0d3927d46d8b345401d716d4d5f0e5fc0d3927d46d8b3454046f01a4f5f0e5fc029475c5bd3b3454053e9279c5d0e5fc09487855ad3b345408989bc9b5d0e5fc0b7fb0bf3d4b345407f04b463590e5fc063fdb0efd4b34540f665c460590e5fc05331df0bddb34540abcc94d65f0e5fc0d0aee710ddb34540d54b42d85f0e5fc0d3927d46d8b34540
  bbox:
  - -124.2245999
  - 43.4048875
  - -124.2242052
  - 43.4051839
  index_anchor_offset_m: 7.75
---

# 100009056 — Liberty Theatre

2100 Sherman Ave., North Bend, Coos County, Oregon.

Status **finished**. GERS `02f16447-d75f-4f25-a134-27d538a4dadf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100009056.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Nomination text/photos NOT read/viewed (not digitized) - bay counts from substitute photos only; west annex massing/height inferred from footprint; marquee is historic (1924/47) form, current reader-board/signage not modelled; lettering not modelled
- Render1: north side dominated, east Moorish facade compressed; render2 NE azimuth, domes enlarged, fan roof replaced with block slabs
- Independent review: Substitute-only; west annex height/roof inferred; LIBERTY lettering and blade sign omitted; dome top now 14.05m, flagpoles to ~20m excluded from total.

## Judge / review summary

Review verdicts: Verdict: **PUBLISHABLE (substitute sources)** (held=false) | Verdict: **PUBLISHABLE_SUBSTITUTE_SOURCES** (held=false) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100009056 Liberty Theatre, North Bend — manual model review**

Verdict: **PUBLISHABLE (substitute sources)** (held=false)

### Evidence
Cache Text/Photos .bad NOT digitized - nomination NOT read/viewed. Substitutes labelled in metadata: OPRD listing summary (1924 Moorish Revival, Tourtellotte & Hummel, incised-stucco towers, copper domes, arched entries) + Oregon ArtsWatch 1924 & 2025 exterior photos VIEWED + dome detail (8.5ft dia, NE/SE pilasters, 20ft flagpoles). Queue 893m2; Overture height 4.49m ML rejected vs photos.

### Iterations (render1 -> render2, both viewed)
R1 north side dominated, facade compressed, fan roof. Fixed NE/SE azimuth, enlarged domes, block roof slabs. R2 viewed vs 2025 photo: cream facade, red trim/frieze, LIBERTY panel, corner towers/domes, arched entries, marquee.

Renders: render1, render2. Script: `pipeline/manual/100009056.py` (bespoke, Overture footprint-rooted via B class, no generic generator, no photo textures).

### Gaps
Bay counts from substitute photos only; west annex height inferred; historic marquee modelled not current reader board; lettering omitted. Independent review should recheck if nomination digitized.

### Independent review (2026-12-27, reviewer did not sculpt)
Verdict: **PUBLISHABLE_SUBSTITUTE_SOURCES** (held=false)

Evidence: Cache Text/Photos .bad not digitized - nomination NOT read. Substitutes re-read/viewed: OPRD summary + Oregon ArtsWatch 1924/2025/dome-install photos.

Largest fix (render2 -> render3, render3 viewed): NW roof quadrant closed with segmented solid roof over whole footprint; tall verdigris cones replaced with shallow bright-copper saucer domes+finials per substitute photos; flagpoles segmented/taller west of towers; entries corrected to central double door + arched passage (was 3 equal doors), marquee shifted over entries; cream material restored.

Remaining gaps: Substitute-only; west annex height/roof inferred; LIBERTY lettering and blade sign omitted; dome top now 14.05m, flagpoles to ~20m excluded from total.
