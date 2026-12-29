---
nrhp_ref: '90000650'
nrhp_refs_all:
- '90000650'
name: Labor Temple
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 208 E. Main St.
gers_id: 7fe9e72a-ebcb-4df1-970c-3d5316e13663
status: finished
publishable: true
held_reason: null
lon: -113.9923729
lat: 46.8707939
eave_height_m: 7.76
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000650.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000650.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000650
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000650.py
model_file: models/montana/missoula/models-by-gers/7fe9e72a-ebcb-4df1-970c-3d5316e13663.gltf
index: models/montana/missoula/index.yaml
---

# 90000650 — Labor Temple

208 E. Main St., Missoula, Missoula County, Montana.

Status **finished**. GERS `7fe9e72a-ebcb-4df1-970c-3d5316e13663`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000650.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, three-story brick commercial building with five front bays, projecting metal cornice, brick pilasters and terra cotta capitals between upstairs bays
- molded metal cornice features large modillions; front upstairs window openings have been infilled with glass blocks
- west side has a stepped parapet, low-fire stretcher bond brick, second- and third-floor double-hung windows with three-tiered header relief arches
- sign painted on the brick at the top of the building reads Labor Temple, faded Murphy Motors sign under it
- rear second floor header relief arched windows filled with brick; first floor centered recessed entry flanked by large paneled entry and recessed door with grated windows

## Gaps

- MAJOR FOOTPRINT MISMATCH: Overture polygon is a merged commercial block ~98x63m (28 vertices), not this building. Model is inferred 14m-wide x 30m-deep Labor Temple segment centered at NRHP-point projection on south (E. Main) edge; segment position/depth inference needs coordinator review before manifest merge.
- Three-story text vs front photo two levels: upper glass-block panels modeled spanning floors 2-3; west/rear two window rows modeled per text.
- Painted Labor Temple / Murphy Motors and Union Hall signs as blank panels/blade, no lettering geometry. East party-wall fenestration inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
