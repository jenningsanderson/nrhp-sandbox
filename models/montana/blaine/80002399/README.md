---
nrhp_ref: '80002399'
nrhp_refs_all:
- '80002399'
name: Lohman Block
state: montana
county: Blaine
county_slug: blaine
city: Chinook
address: 239-225 Indiana St.
gers_id: 19923fd9-e1f1-41fd-8632-b2a1020bd13d
status: finished
publishable: true
held_reason: null
lon: -109.2310453
lat: 48.593158
eave_height_m: 8.49
total_height_m: 8.53
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002399.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002399.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002399
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: ML footprint is the 118x90ft two-storey main block only (east 35.6m, south 27.0m)
    and omits the documented/photographed one-storey SW wing extending ~50ft (15.2m) west along Third
    St; wing modeled from nomination text + Photos pp.7,11 and extends beyond the GERS polygon. West bump
    in polygon modeled as rear enclosed porch/balcony access projection.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002399.py
model_file: models/montana/blaine/models-by-gers/19923fd9-e1f1-41fd-8632-b2a1020bd13d.gltf
index: models/montana/blaine/index.yaml
---

# 80002399 — Lohman Block

239-225 Indiana St., Chinook, Blaine County, Montana.

Status **finished**. GERS `19923fd9-e1f1-41fd-8632-b2a1020bd13d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002399.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-storey commercial building of brick masonry construction, with a partial basement and a built-up composition roof
- The front of the building, which faces Indiana Street, is 118 feet long
- The south-facing side of the building runs 140 feet along Third Street, but the rear 50 feet is only one storey high
- Two window balconies, containing three double-hung windows framed by cathedral arches distinguish the second storey of the east-facing wall
- Ten double-hung windows framed by brick arches connect the south wall with the front of the building
- Five strips of horizontal metal trim, which continues around to the front, dramatically unify the line of windows on the south wall

## Footprint mismatch

ML footprint is the 118x90ft two-storey main block only (east 35.6m, south 27.0m) and omits the documented/photographed one-storey SW wing extending ~50ft (15.2m) west along Third St; wing modeled from nomination text + Photos pp.7,11 and extends beyond the GERS polygon. West bump in polygon modeled as rear enclosed porch/balcony access projection.

## Gaps

- Name/date lettering (A.S. LOHMAN-1900/1910) represented as panels, no text geometry
- Text says two window balconies, photo caption p.4 says three balconies; modeled three oriel balconies per photos pp.3,9,13
- Ground-floor storefront arrangement generalized from altered fronts in photos; exact tenant bays not surveyed
- North/west fenestration inferred regular arched bays; rear access projection simplified from footprint bump + p.11
- One-storey wing width 12.8m derived from ground-floor area arithmetic, not directly dimensioned

## Judge / review summary

_No judge/review summary recorded in index.yaml._
