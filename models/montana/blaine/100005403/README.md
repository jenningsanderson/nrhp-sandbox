---
nrhp_ref: '100005403'
nrhp_refs_all:
- '100005403'
name: St. Paul’s Mission Church
state: montana
county: Blaine
county_slug: blaine
city: Hays
address: 1 Mission Dr.
gers_id: 875e29d8-ff0c-4876-8ae4-cfbaeb1a9393
status: finished
publishable: true
held_reason: null
lon: -108.67350645555555
lat: 47.97667655555556
eave_height_m: 5.29
total_height_m: 13.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005403.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005403.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005403
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: Overture footprint ~24x11m fits nave+tower; irregular west end read as tower/steps/shed,
    straight east end as rear gable; tower protrudes ~1.7m west of nave front within footprint notch.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100005403.py
model_file: models/montana/blaine/models-by-gers/875e29d8-ff0c-4876-8ae4-cfbaeb1a9393.gltf
index: models/montana/blaine/index.yaml
anchor:
  lon: -108.67350645555555
  lat: 47.97667655555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000900000035f169a9172b5bc04a3db08806fd47408c27277f1c2b5bc0819e61c504fd4740f2063d401c2b5bc08d38ae9003fd47406249b9fb1c2b5bc0e1dae44b03fd4740aaca08b91c2b5bc023febc0402fd474039888cfd1b2b5bc03a9caf4802fd474069de16d11b2b5bc0a6c86b6f01fd4740dc07c5fb162b5bc06f67ba3203fd474035f169a9172b5bc04a3db08806fd4740
  bbox:
  - -108.673644
  - 47.9766063
  - -108.6732778
  - 47.9767619
  index_anchor_offset_m: 4.57
---

# 100005403 — St. Paul’s Mission Church

1 Mission Dr., Hays, Blaine County, Montana.

Status **finished**. GERS `875e29d8-ff0c-4876-8ae4-cfbaeb1a9393`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005403.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- simple yet direct beauty of the stone St. Paul's Mission. Built in 1898, this Gothic style building replaced earlier log buildings used by the Jesuits (Montana's Historic Landscapes)
- St. Paul's Mission Church, 1 Mission Dr., Hays vicinity, SG100005403 (NPS pending list)

## Footprint mismatch

Minor: Overture footprint ~24x11m fits nave+tower; irregular west end read as tower/steps/shed, straight east end as rear gable; tower protrudes ~1.7m west of nave front within footprint notch.

## Gaps

- NPS Text/Photos PDFs are 'Unknown Asset' placeholders; nomination text not read - sculpted from 1984/1988 Montana's Historic Landscapes photos + footprint, labelled
- Heights photo-proportioned (eave 5.6 near Overture ML 5.29; ridge 9.2; tower cap 12.7; cross 13.85)
- North nave windows and east gable window inferred (unseen); NR style Mission/Spanish Revival vs Gothic read in photos - modelled as photographed
- Small north shed addition from front photo; its date/contributing status unknown

## Judge / review summary

_No judge/review summary recorded in index.yaml._
