---
nrhp_ref: '99000775'
nrhp_refs_all:
- '99000775'
name: Kootenai Creek Snowshoe Cabin
state: montana
county: Glacier
county_slug: glacier
city: St. Mary
address: Flattop Mtn., along Kootenai Creek
gers_id: 26fb5a96-3571-409b-9c57-c39345aa7c9a
status: held
publishable: false
held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held
  from manifest/map pending rematch (see gaps/independentReview).'
lon: null
lat: null
eave_height_m: 2.5
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000775.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000775.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000775
quality:
  verdict: held
  held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but
    held from manifest/map pending rematch (see gaps/independentReview).'
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/99000775.py
model_file: models/montana/glacier/models-by-gers/26fb5a96-3571-409b-9c57-c39345aa7c9a.gltf
index: models/montana/glacier/index.yaml
---

# 99000775 — Kootenai Creek Snowshoe Cabin

Flattop Mtn., along Kootenai Creek, St. Mary, Glacier County, Montana.

Status **held** — held: Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held from manifest/map pending rematch (see gaps/independentReview).. GERS `26fb5a96-3571-409b-9c57-c39345aa7c9a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000775.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000775 Kootenai Creek Snowshoe Cabin — manual review**

- GERS: `26fb5a96-3571-409b-9c57-c39345aa7c9a`  City: St. Mary
- Script: `pipeline/manual/99000775.py`  Model: `models/montana/by-gers/26fb5a96-3571-409b-9c57-c39345aa7c9a/model.gltf` (95229 bytes, 618 tris, eave 2.5m total 4.6m)
- Sources viewed: nomination Text PDF (Section 7 / inventory description, pdftotext) + Photos PDF pages rendered pdftoppm and viewed. Photos front NW + side S + Sec7.
- Renders: render1, render2 (z-buffer review render in script; builder painter render had diagonal artifacts)

### Evidence
- Text: spruce log saddle-notch, gable roof extends over full-width front porch, flagstone, stone piers, plank door, two 6-light windows, dark brown, stove chimney
- Photos front/side: log posts+beam porch, door left, wood box right, protruding log ends

### Iteration (render vs photo)
Render1: roof overhang excessive, front only. Fixed: reduced overhang/ridge, azimuth showing log courses+side window+porch posts/beam+wood box. MAJOR footprint mismatch flagged.
Render2 viewed and compared with nomination photo(s) above; largest discrepancies fixed. Remaining differences are simplification, not massing.

### Footprint / mismatch
MAJOR: footprint 364m2 22.3x17.6m vs small cabin; model 6x4.2m at centroid - footprint likely wrong/other feature, needs re-match review

### Gaps / inference (labeled)
- MAJOR footprint mismatch - see below
- Cabin dims estimated from photos/text 'small', no dims in nomination
- Window positions: one per long side inferred from two windows total

### Independent review 2026-12-24 — HELD
- Sources re-read/re-viewed: nomination text cache `conflation/batch2/cache/99000775.pdf` + NPS Photos PDF (fetched, pages rendered and viewed) + render2 + script/metadata.
- Model fixed: gable roof now extends over full-width front porch (was exposed gable + floating beam), protruding ridge/purlin ends, larger wood box, side windows toward front, readable plank door. VERDICT HELD: matched footprint 364m2 / 22.3x17.6m cannot be this small cabin (name sim 0.25); model is 6x4.2m at that polygon's centroid, so map placement is untrusted until re-match review. Do not publish as located model.
- Render3: render3 viewed against photo(s); metadata iterations=3, renders list updated.
