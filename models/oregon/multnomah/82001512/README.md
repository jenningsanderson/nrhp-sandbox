---
nrhp_ref: '82001512'
nrhp_refs_all:
- '82001512'
name: Grand Stable Building and Adjacent Commercial Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 415-421 SW 2nd Ave.
gers_id: a022c18e-1f3a-4ad6-88e7-46f7e0ca1038
status: held
publishable: false
held_reason: HELD listing is Grand Stable + Adjacent Commercial Building (two buildings);footprint single
  merged rectangle 452m2 cannot separate facades/heights
lon: -122.6739328
lat: 45.5197998
eave_height_m: 15.8
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001512.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001512.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001512
quality:
  verdict: held
  held_reason: HELD listing is Grand Stable + Adjacent Commercial Building (two buildings);footprint single
    merged rectangle 452m2 cannot separate facades/heights
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: two buildings merged
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: held — HELD listing is Grand Stable + Adjacent Commercial
    Building (two buildings);footprint single merged rectangle 452m2 cannot separate facades/heights |
    Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/82001512.py
model_file: models/oregon/multnomah/models-by-gers/a022c18e-1f3a-4ad6-88e7-46f7e0ca1038.gltf
index: models/oregon/multnomah/index.yaml
---

# 82001512 — Grand Stable Building and Adjacent Commercial Building

415-421 SW 2nd Ave., Portland, Multnomah County, Oregon.

Status **held** — held: HELD listing is Grand Stable + Adjacent Commercial Building (two buildings);footprint single merged rectangle 452m2 cannot separate facades/heights. GERS `a022c18e-1f3a-4ad6-88e7-46f7e0ca1038`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82001512.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

two buildings merged

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- Footprint mismatch: two buildings merged

## Judge / review summary

Review verdicts: Verdict: held — HELD listing is Grand Stable + Adjacent Commercial Building (two buildings);footprint single merged rectangle 452m2 cannot separate facades/heights | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82001512 — Grand Stable Building and Adjacent Commercial Building, Portland**

Verdict: held — HELD listing is Grand Stable + Adjacent Commercial Building (two buildings);footprint single merged rectangle 452m2 cannot separate facades/heights
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Grand Stable 1886-87 High Victorian Italianate 4st brick cast-iron,7-bay E facade symmetrical wide central bay,string courses bracketed cornice parapet central pediment,arched windows,adjacent commercial building included,photo facade horses + 1982
Model: eave 15.8 m, total 16.8 m, 4 modelled floor(s), flat roof; GERS a022c18e-1f3a-4ad6-88e7-46f7e0ca1038; Overture footprint area 452 m2, queue height 17.1, floors 4, match score 85.6. Bespoke features in script: pediment_front(b,FRONT,15.8,17.2,0.24,0.5); band(b,4.6,5.1,'trim',0.16); band(b,14.9,15.85,'trim',0.2)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Footprint mismatch: two buildings merged. Separate reviewer follows.
Files: pipeline/manual/82001512.py; models/oregon/by-gers/a022c18e-1f3a-4ad6-88e7-46f7e0ca1038/model.gltf; models/oregon/by-gers/a022c18e-1f3a-4ad6-88e7-46f7e0ca1038/metadata.json; render1; render2; 82001512-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed: adjacent commercial building merged in footprint; central pediment kept. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD listing is Grand Stable + Adjacent Commercial Building (two buildings);footprint single merged rectangle 452m2 cannot separate facades/heights
