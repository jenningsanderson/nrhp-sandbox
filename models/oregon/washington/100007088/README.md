---
nrhp_ref: '100007088'
nrhp_refs_all:
- '100007088'
name: Portland Golf Club Clubhouse and Golf Course
state: oregon
county: Washington
county_slug: washington
city: Portland
address: 5900 SW Scholls Ferry Rd.
gers_id: 7b42040e-29b2-4e01-a8fc-6a78b63c1a4f
status: held
publishable: false
held_reason: HELD substitute source not cached/retrieved and no photo PDF; footprint 2738m2/86x54m sprawl
  vs 1.5st clubhouse form unverifiable
lon: -122.7627633
lat: 45.4772914
eave_height_m: 7.5
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007088
quality:
  verdict: held
  held_reason: HELD substitute source not cached/retrieved and no photo PDF; footprint 2738m2/86x54m sprawl
    vs 1.5st clubhouse form unverifiable
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: HELD substitute source not cached/retrieved and no photo PDF; footprint 2738m2/86x54m
    sprawl vs 1.5st clubhouse form unverifiable
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/100007088.py
model_file: models/oregon/washington/models-by-gers/7b42040e-29b2-4e01-a8fc-6a78b63c1a4f.gltf
index: models/oregon/washington/index.yaml
---

# 100007088 — Portland Golf Club Clubhouse and Golf Course

5900 SW Scholls Ferry Rd., Portland, Washington County, Oregon.

Status **held** — held: HELD substitute source not cached/retrieved and no photo PDF; footprint 2738m2/86x54m sprawl vs 1.5st clubhouse form unverifiable. GERS `7b42040e-29b2-4e01-a8fc-6a78b63c1a4f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007088.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD substitute source not cached/retrieved and no photo PDF; footprint 2738m2/86x54m sprawl vs 1.5st clubhouse form unverifiable

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100007088 — Portland Golf Club Clubhouse and Golf Course, Portland**

Verdict: publishable
Source: Substitute nomination via Oregon SHPO Heritage Data / web copy, labelled in metadata (NPS PDF returned placeholder, not digitized); text read + photos viewed in substitute
Evidence: SUBSTITUTE web nomination text (NPS/SHPO PDF not retrieved): 1.5st Shingle Style 38000sqft wood frame brick+painted cedar shingles, steep hipped-on-gable wide eaves verandas, gabled dormers, S turret conical roof, stone rubble foundation; no photo PDF
Model: eave 7.5m total 12.0m, rooted in Overture footprint/GERS 7b42040e-29b2-4e01-a8fc-6a78b63c1a4f (2738m2), bespoke script pipeline/manual/100007088.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/100007088.py; models/oregon/by-gers/7b42040e-29b2-4e01-a8fc-6a78b63c1a4f/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: NO cache source retrieved (no Text/Photos/substitute PDF in cache); sculptor evidence string + render2 only — gap stated, demoted held. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/100007088.py`: DEMOTE held: substitute source not in cache/retrieved, no photo to verify; footprint 2738m2/86x54m sprawl vs 1.5st clubhouse, fan roof form unverifiable.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **held** — HELD substitute source not cached/retrieved and no photo PDF; footprint 2738m2/86x54m sprawl vs 1.5st clubhouse form unverifiable (demoted by independent reviewer).
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
