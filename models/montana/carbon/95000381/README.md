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
lon: -109.2418812
lat: 45.21941382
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
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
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
anchor:
  lon: -109.2418812
  lat: 45.21941382
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000140000000ed1329c7c4f5bc00dda50d6149c4640d28a6f287c4f5bc0baf59a1e149c46400d897b2c7d4f5bc08c971359109c46405c5a0d897b4f5bc0bd0743780f9c464003e7316f7a4f5bc04ffd288f139c464003bcbb84794f5bc002bc0512149c4640276728ee784f5bc049f20126159c4640da87612c784f5bc03d8cfff1149c46402e58aa0b784f5bc00112f2e6159c4640337106da784f5bc0cbb6781d169c4640fefe83fe784f5bc0959d7e50179c4640f783cb74794f5bc07ccb4175189c464003fe3a817a4f5bc06a74bd23199c4640c73e12407b4f5bc0dbe7e73c199c4640d22e4be07b4f5bc01d4d3ff2189c4640ae9ae7887c4f5bc071935165189c46405b0fbadf7c4f5bc0b26e72ae179c46402bd0381e7d4f5bc0d1a1c2c7169c46408ac168fb7c4f5bc05ae729bc159c46400ed1329c7c4f5bc00dda50d6149c4640
  bbox:
  - -109.242015
  - 45.2192221
  - -109.241702
  - 45.2195202
  index_anchor_offset_m: 4.34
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
