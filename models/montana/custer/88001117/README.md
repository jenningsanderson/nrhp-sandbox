---
nrhp_ref: '88001117'
nrhp_refs_all:
- '88001117'
name: Olive Hotel
state: montana
county: Custer
county_slug: custer
city: Miles City
address: 501 Main St.
gers_id: a0c740d2-3723-410d-9f59-0dc1e5181cf9
status: finished
publishable: true
held_reason: null
lon: -105.85153958000001
lat: 46.40607401
eave_height_m: 9.8
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001117.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001117.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001117
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001117.py
model_file: models/montana/custer/models-by-gers/a0c740d2-3723-410d-9f59-0dc1e5181cf9.gltf
index: models/montana/custer/index.yaml
anchor:
  lon: -105.85153958000001
  lat: 46.40607401
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000a00000071ccb22781765ac0b99bf1c7fe334740cf9d054683765ac096838f77fd3347402fac76a881765ac01c8ef85ff833474070e01f0082765ac07b681f2bf833474000fd63c680765ac006161b4ef4334740a37f38fe7a765ac034187ecbf73347406e0db6227b765ac045df933df8334740ae6cd5647c765ac055247035fc334740ada580b47f765ac0b0a3bb35fa33474071ccb22781765ac0b99bf1c7fe334740
  bbox:
  - -105.8517623
  - 46.4058931
  - -105.8512569
  - 46.4062128
  index_anchor_offset_m: 5.34
---

# 88001117 — Olive Hotel

501 Main St., Miles City, Custer County, Montana.

Status **finished**. GERS `a0c740d2-3723-410d-9f59-0dc1e5181cf9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001117.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- hotel was built between 1898-1899, and enlarged in 1908 with a new front section, including a recessed entry
- soft red brick was used in the construction of the 1890's, three-story portion
- Window lintels are brownstone and three-course, header brick relieving arches are present above the second story, one-over-one, double hung windows
- third floor windows share a continuous brownstone sill set above a dentilated belt course
- linked chain frieze of corbelled brick encircles the original portion of the building at the cornice level
- front, east, and north portions of the hotel were constructed in 1908 of pressed Hebron brick of light yellow, brown and olive green tints

## Gaps

- Water tank: text says perched above courtyard opening but it is not visible in pp.1/5/7; modeled low over courtyard north edge, height inferred, flagged.
- Two brick tones (soft red original west/rear vs Hebron buff front/east) collapsed to one wall material; belt/frieze/cornice carry the distinction. No photo textures, sign lettering omitted (plain sign panel).
- Courtyard/east/north fenestration inferred from text patterns (no photo of courtyard); garages across alley excluded as separate resources not in footprint.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
