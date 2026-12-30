---
nrhp_ref: '86003182'
nrhp_refs_all:
- '86003182'
name: Independence National Bank
state: oregon
county: Polk
county_slug: polk
city: Independence
address: 302 S. Main St.
gers_id: 4c1f039d-c6c3-4620-957e-0ab00556600a
status: finished
publishable: true
held_reason: null
lon: -123.18485592857142
lat: 44.85099331428571
eave_height_m: 8.2
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003182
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
source_script: pipeline/manual/86003182.py
model_file: models/oregon/polk/models-by-gers/4c1f039d-c6c3-4620-957e-0ab00556600a.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.18485592857142
  lat: 44.85099331428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000da9da4afd6cb5ec07ffc00ffef6c4640a4fd0fb0d6cb5ec081368309ed6c464028ffa4ebd3cb5ec057b7d507ed6c4640bdbe7becd3cb5ec011a1b6b2e96c4640a07df66dd2cb5ec07de1dfb1e96c464077fe486cd2cb5ec0567d53fdef6c4640da9da4afd6cb5ec07ffc00ffef6c4640
  bbox:
  - -123.1849785
  - 44.8508818
  - -123.1847182
  - 44.8510741
  index_anchor_offset_m: 9.87
---

# 86003182 — Independence National Bank

302 S. Main St., Independence, Polk County, Oregon.

Status **finished**. GERS `4c1f039d-c6c3-4620-957e-0ab00556600a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003182.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86003182 — Independence National Bank, Independence**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Independence National Bank 1891 High Victorian Italianate 2st 23x100ft stucco brick,diagonal NE corner entrance pyramidal tower pressed-tin diamond,flat roof decorated parapet N/E,segmental-arch entry Ionic cols balcony round window BANK frieze,photo NE corner
Model: eave 8.2 m, total 13.5 m, 2 modelled floor(s), flat roof; GERS 4c1f039d-c6c3-4620-957e-0ab00556600a; Overture footprint area 288 m2, queue height 5.874614715576172, floors None, match score 84.1. Bespoke features in script: tower_corner(b,FRONT,-1,3.4,9.6,3.9); band(b,7.5,8.25,'trim',0.18)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/86003182.py; models/oregon/by-gers/4c1f039d-c6c3-4620-957e-0ab00556600a/model.gltf; models/oregon/by-gers/4c1f039d-c6c3-4620-957e-0ab00556600a/metadata.json; render1; render2; 86003182-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: tower cap steeper/taller per diagonal corner photo, parapet band strengthened. Regenerated bespoke script (no procedural generator), render3 saved: render3.
