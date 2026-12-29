---
nrhp_ref: '95000381'
nrhp_refs_all:
- '95000381'
name: Kent Dairy Round Barn
state: montana
county: Carbon
county_slug: carbon
city: Red Lodge
address: US 212, 2 mi. N of Red Lodge
gers_id: 83365781-ed6c-4f02-85c4-fd843525c60f
status: finished
publishable: true
held_reason: null
lon: -109.2418726
lat: 45.219375
eave_height_m: 5.0
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000381
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Moderate: footprint circle diameter ~20.2m vs text outside diameter ~18.9m (60ft
    inside + 13in walls); modelled to footprint arc. Milkhouse wing runs SSW in footprint though text
    says south. East entry protrusion in footprint used. Heights from text (eave 4.88m, total 10.1m) override
    manifest area-default total 11.98m.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/95000381.py
model_file: models/montana/carbon/models-by-gers/83365781-ed6c-4f02-85c4-fd843525c60f.gltf
index: models/montana/carbon/index.yaml
---

# 95000381 — Kent Dairy Round Barn

US 212, 2 mi. N of Red Lodge, Red Lodge, Carbon County, Montana.

Status **finished**. GERS `83365781-ed6c-4f02-85c4-fd843525c60f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95000381.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- inside diameter of the barn was 60 feet
- walls were 16 feet in height and 13 inches thick
- 25 square-shaped windows on the first floor and 12 square windows on the second floor
- original wood-shingled roof was a gambrel 3-pitch roof
- cupola having eight windows was positioned on the top center of the roof
- three first floor entrances to the barn: the east, north, and south (to the milkhouse)

## Footprint mismatch

Moderate: footprint circle diameter ~20.2m vs text outside diameter ~18.9m (60ft inside + 13in walls); modelled to footprint arc. Milkhouse wing runs SSW in footprint though text says south. East entry protrusion in footprint used. Heights from text (eave 4.88m, total 10.1m) override manifest area-default total 11.98m.

## Gaps

- Modelled 1967-68 conical replacement roof as in 1993 photos, not original gambrel 3-pitch roof (historic photos pp.23,25 show original)
- North canopy modelled flat, photo shows arched canopy
- Window counts reduced where doors/wing interrupt; exact angular phase inferred
- NE/W upper doors not modelled as distinct openings
- Sign lettering not modelled (band only), no photo textures

## Judge / review summary

_No judge/review summary recorded in index.yaml._
