---
nrhp_ref: '96000618'
nrhp_refs_all:
- '96000618'
name: Woodmen of the World Hall
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 291 W. 8th Ave.
gers_id: e8567578-a6bd-45b4-adf2-5546fab3c008
status: finished
publishable: true
held_reason: null
lon: -123.09711641999999
lat: 44.0512071
eave_height_m: 6.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000618.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000618.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000618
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
source_script: pipeline/manual/96000618.py
model_file: models/oregon/lane/models-by-gers/e8567578-a6bd-45b4-adf2-5546fab3c008.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09711641999999
  lat: 44.0512071
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000007ed23f7738c65ec0273f98ca91064640d7d5897038c65ec0f04a372e880646401a75633035c65ec06dc83f33880646408bd1843735c65ec00ffdc9ce910646407ed23f7738c65ec0273f98ca91064640
  bbox:
  - -123.0971964
  - 44.0510309
  - -123.0969964
  - 44.0513247
  index_anchor_offset_m: 3.6
---

# 96000618 — Woodmen of the World Hall

291 W. 8th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `e8567578-a6bd-45b4-adf2-5546fab3c008`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000618.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000618 — Woodmen of the World Hall, Eugene**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Woodmen Hall 1932 Art Deco/Spanish stucco concrete,1st auditorium tall volume,S primary facade 8th Ave,central arched entry stepped/gabled parapet,small windows,photo S/E elevations white stucco
Model: eave 6.8 m, total 7.8 m, 1 modelled floor(s), flat roof; GERS e8567578-a6bd-45b4-adf2-5546fab3c008; Overture footprint area 518 m2, queue height 8.441961288452148, floors None, match score 82.9. Bespoke features in script: pediment_front(b,FRONT,6.8,7.9,0.34,0.5); band(b,6.2,6.85,'trim',0.15)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/96000618.py; models/oregon/by-gers/e8567578-a6bd-45b4-adf2-5546fab3c008/model.gltf; models/oregon/by-gers/e8567578-a6bd-45b4-adf2-5546fab3c008/metadata.json; render1; render2; 96000618-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: stepped/gabled parapet pediment enlarged, arched entry emphasized. Regenerated bespoke script (no procedural generator), render3 saved: render3.
