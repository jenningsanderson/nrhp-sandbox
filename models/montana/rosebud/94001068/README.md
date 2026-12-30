---
nrhp_ref: '94001068'
nrhp_refs_all:
- '94001068'
name: Ingomar Public School
state: montana
county: Rosebud
county_slug: rosebud
city: Ingomar
address: Second Ave.
gers_id: f0d646cb-9ecc-4372-9b73-6857ae054259
status: finished
publishable: true
held_reason: null
lon: -107.37287128571428
lat: 46.5768411
eave_height_m: 3.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001068
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94001068.py
model_file: models/montana/rosebud/models-by-gers/f0d646cb-9ecc-4372-9b73-6857ae054259.gltf
index: models/montana/rosebud/index.yaml
anchor:
  lon: -107.37287128571428
  lat: 46.5768411
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/rosebud-chouteau-churn/phase1.json
  footprint_wkb_hex: 01030000000100000007000000ddefabcddad75ac07c45b75ed34947400d8b51d7dad75ac01a1131cad8494740fafce6b4ddd75ac0b5d5f6c0d8494740a6fe8bb1ddd75ac0037976f9d649474070552305e0d75ac0c8bce9f1d6494740c9586dfedfd75ac0468e194dd3494740ddefabcddad75ac07c45b75ed3494740
  bbox:
  - -107.3730481
  - 46.5767609
  - -107.3727297
  - 46.5769284
  index_anchor_offset_m: 0.71
---

# 94001068 — Ingomar Public School

Second Ave., Ingomar, Rosebud County, Montana.

Status **finished**. GERS `f0d646cb-9ecc-4372-9b73-6857ae054259`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94001068.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Porch/tower positions inferred within L footprint from S photos
- Interior not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**94001068 Ingomar Public School — REVIEW (Rosebud/Chouteau churn 2026-12-28)**

Match: matched GERS f0d646cb-9ecc-4372-9b73-6857ae054259 assumptive=True tier B distanceM 69.3 areaM2 381.4
Evidence: Nearest 258fd211 (22.7m, 120.2m2, contains 501 First Avenue) rejected: house NE, not L-plan school on Second Ave; Reassigned f0d646cb (69.3m, 381.4m2 L-plan, 403 Second Avenue at S edge) : L-shaped plan, S entrance/bell-tower/window-bank composition matches photos; boundary excludes gymnasium W; 59a416ab (523m2 NW, 306 Third Street) rejected: 1965 steel gymnasium excluded by nomination boundary

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001068.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001068.pdf (cache conflation/rosebud-chouteau-churn/cache/94001068-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 initial bespoke sculpt rooted in latest-Overture footprint, compared vs nomination photos
- render2 judge fixes: Ingomar steeper hips/taller tower; Engine smaller bell tower/door+dormer reposition; Grand Union denser windows; Lonetree SE gable windows; BLE/Pumping unchanged (passed)
- render3 same-agent critical judge re-render, no further change

### Critical judge (same-agent second pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 4, 'features': 4.5, 'materials': 4, 'footprintFit': 4} mean 4.1. Footprint-fit >=2.5 required to publish.

### Gaps
- Porch/tower positions inferred within L footprint from S photos
- Interior not modeled

Result: finished models/montana/rosebud/models-by-gers/f0d646cb-9ecc-4372-9b73-6857ae054259.gltf bytes=81823 sha256=50c225af487928291668137aedec0ceb3445b059ac999e3a1b7ad55f7cceb06f
