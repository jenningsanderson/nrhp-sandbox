---
nrhp_ref: '76001583'
nrhp_refs_all:
- '76001583'
name: St. Mary's Roman Catholic Church
state: oregon
county: Marion
county_slug: marion
city: Mount Angel
address: Off OR 214
gers_id: 6a674bb7-b1a3-4d1e-8e7b-297792cae22f
status: held
publishable: false
held_reason: Footprint 2093 m2 includes large south parish/school block merged with cruciform church;
  nomination church alone is far smaller, rooted extrusion would misstate church mass
lon: -122.7940941
lat: 45.0672643
eave_height_m: 10
total_height_m: 30
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001583.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001583.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001583
quality:
  verdict: held
  held_reason: Footprint 2093 m2 includes large south parish/school block merged with cruciform church;
    nomination church alone is far smaller, rooted extrusion would misstate church mass
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint 2093 m2 includes large south parish/school block merged with cruciform
    church; nomination church alone is far smaller, rooted extrusion would misstate church mass
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — excluded from publishable set (sculptor review; independent
    review is a separate later pass, not claimed here). | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/76001583.py
model_file: models/oregon/marion/models-by-gers/6a674bb7-b1a3-4d1e-8e7b-297792cae22f.gltf
index: models/oregon/marion/index.yaml
---

# 76001583 — St. Mary's Roman Catholic Church

Off OR 214, Mount Angel, Marion County, Oregon.

Status **held** — held: Footprint 2093 m2 includes large south parish/school block merged with cruciform church; nomination church alone is far smaller, rooted extrusion would misstate church mass. GERS `6a674bb7-b1a3-4d1e-8e7b-297792cae22f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001583.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 2093 m2 includes large south parish/school block merged with cruciform church; nomination church alone is far smaller, rooted extrusion would misstate church mass

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: HELD — excluded from publishable set (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**76001583 — St. Mary's Roman Catholic Church (Mount Angel, OR)**

Verdict: HELD — excluded from publishable set (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1912 Late High Victorian Gothic St Mary's, cruciform brick church, polygonal apse, transepts, stained glass, tall W spire and smaller crossing spire, steep roofs; photos viewed. HELD footprint

Model: Overture footprint/GERS `6a674bb7-b1a3-4d1e-8e7b-297792cae22f` roots shape/orientation/size; eave 10 m, total 26 m; model bbox approx 54.9 x 55.4 m plan, 30.0 m high. Packet `models/oregon/by-gers/6a674bb7-b1a3-4d1e-8e7b-297792cae22f/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Held reason: Footprint 2093 m2 includes large south parish/school block merged with cruciform church; nomination church alone is far smaller, rooted extrusion would misstate church mass

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/76001583.py`, render1, render2, `models/oregon/by-gers/6a674bb7-b1a3-4d1e-8e7b-297792cae22f/model.gltf`, `models/oregon/by-gers/6a674bb7-b1a3-4d1e-8e7b-297792cae22f/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Held reason: Footprint 2093 m2 includes large south parish/school block merged with cruciform church; nomination church alone is far smaller, rooted extrusion would misstate church mass
Largest discrepancy fix: held confirmed (2093m2 parish/school merged); TOTAL corrected 26->30 to W spire, rose/arch added on held model. Regenerated bespoke script (no procedural generator), render3 saved: render3.
