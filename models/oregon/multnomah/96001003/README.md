---
nrhp_ref: '96001003'
nrhp_refs_all:
- '96001003'
name: Morgan Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 720 Washington St., SW
gers_id: 306bfebd-71cb-4b85-bbb6-3c74080fa4f7
status: finished
publishable: true
held_reason: null
lon: -122.679537
lat: 45.520621
eave_height_m: 28
total_height_m: 29.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001003.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001003.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001003
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96001003.py
model_file: models/oregon/multnomah/models-by-gers/306bfebd-71cb-4b85-bbb6-3c74080fa4f7.gltf
index: models/oregon/multnomah/index.yaml
---

# 96001003 — Morgan Building

720 Washington St., SW, Portland, Multnomah County, Oregon.

Status **finished**. GERS `306bfebd-71cb-4b85-bbb6-3c74080fa4f7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001003.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96001003 — Morgan Building, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Morgan 1913 8st+mezzanine E-plan light courts,red tapestry brick+cream terra cotta,base 1st/mezz/2nd terra cotta rusticated cols glass,central 2st segmental-arch entrance Washington,Chicago windows 2nd,rusticated 3rd-4th belt,photo N/W/E elevations heavy cornice
Model: eave 28 m, total 29.2 m, 8 modelled floor(s), flat roof; GERS 306bfebd-71cb-4b85-bbb6-3c74080fa4f7; Overture footprint area 1940 m2, queue height 30.1, floors 9, match score 95.0. Bespoke features in script: band(b,0,9.5,'trim',0.13); band(b,12.5,13.4,'trim',0.16); band(b,26.8,28.1,'trim',0.22)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/96001003.py; models/oregon/by-gers/306bfebd-71cb-4b85-bbb6-3c74080fa4f7/model.gltf; models/oregon/by-gers/306bfebd-71cb-4b85-bbb6-3c74080fa4f7/metadata.json; render1; render2; 96001003-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: terra-cotta base lowered to 1st/mezz/2nd (~8m) so brick shaft dominates as photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
