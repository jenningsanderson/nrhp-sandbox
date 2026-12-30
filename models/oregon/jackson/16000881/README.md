---
nrhp_ref: '16000881'
nrhp_refs_all:
- '16000881'
name: Camp White Station Hospital Administration Building
state: oregon
county: Jackson
county_slug: jackson
city: White City
address: 8495 Crater Lake Hwy.
gers_id: 5473248f-7bbe-4346-a827-ee0629dd9bb2
status: held
publishable: false
held_reason: HELD footprint 86x86m merges admin building with connected station-hospital wings/hallways
  vs 52x140ft U; single volume misrepresents complex
lon: -122.8402832
lat: 42.4395414
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000881.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000881.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000881
quality:
  verdict: held
  held_reason: HELD footprint 86x86m merges admin building with connected station-hospital wings/hallways
    vs 52x140ft U; single volume misrepresents complex
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 86x86m merges admin building with connected station-hospital wings/hallways
    vs 52x140ft U; single volume misrepresents complex
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/16000881.py
model_file: models/oregon/jackson/models-by-gers/5473248f-7bbe-4346-a827-ee0629dd9bb2.gltf
index: models/oregon/jackson/index.yaml
---

# 16000881 — Camp White Station Hospital Administration Building

8495 Crater Lake Hwy., White City, Jackson County, Oregon.

Status **held** — held: HELD footprint 86x86m merges admin building with connected station-hospital wings/hallways vs 52x140ft U; single volume misrepresents complex. GERS `5473248f-7bbe-4346-a827-ee0629dd9bb2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/16000881.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 86x86m merges admin building with connected station-hospital wings/hallways vs 52x140ft U; single volume misrepresents complex

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**16000881 — Camp White Station Hospital Administration Building, White City**

Verdict: held
Source: SUBSTITUTE source labelled (NPS Photos/Text not digitized or embedded in Text); nomination text/description read where available
Evidence: 2st Colonial Revival brick admin building 52x140ft compressed U,gabled wings,1st gabled entry porch paired Doric columns W; Photos PDF not digitized, photos embedded in Text PDF viewed (substitute labelled)
Model: eave 7.6 m, total 10.6 m; GERS 5473248f-7bbe-4346-a827-ee0629dd9bb2; Overture footprint area 2298 m2, queue height None, floors None, match score 55.0. Bespoke script pipeline/manual/16000881.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: HELD footprint 86x86m merges admin building with connected station-hospital wings/hallways vs 52x140ft U; single volume misrepresents complex
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/16000881.py; models/oregon/by-gers/5473248f-7bbe-4346-a827-ee0629dd9bb2/model.gltf; models/oregon/by-gers/5473248f-7bbe-4346-a827-ee0629dd9bb2/metadata.json; render1; render2; 16000881-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and substitute/embedded photos viewed (Photos PDF not digitized, labelled substitute); render2 compared side-by-side.
Largest discrepancy fix: held confirmed (admin+connected hospital wings merged vs 52x140ft U); substitute embedded photos: green roof colour and paired-column entry porch strengthened. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD footprint 86x86m merges admin building with connected station-hospital wings/hallways vs 52x140ft U; single volume misrepresents complex
