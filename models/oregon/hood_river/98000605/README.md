---
nrhp_ref: '98000605'
nrhp_refs_all:
- '98000605'
name: Hood River County Library and Georgiana Smith Park
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 502 State St.
gers_id: 41f985af-689b-4f90-a81d-30a0a64cdfa1
status: held
publishable: false
held_reason: Footprint 908 m2 / 51m long vs nomination library 52x68 ft (328 m2); polygon merges park/deck/adjacent
  mass west of library, so rooted model would triple library size
lon: -121.515317
lat: 45.7083821
eave_height_m: 8
total_height_m: 11
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000605.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000605.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000605
quality:
  verdict: held
  held_reason: Footprint 908 m2 / 51m long vs nomination library 52x68 ft (328 m2); polygon merges park/deck/adjacent
    mass west of library, so rooted model would triple library size
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint 908 m2 / 51m long vs nomination library 52x68 ft (328 m2); polygon merges
    park/deck/adjacent mass west of library, so rooted model would triple library size
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — excluded from publishable set (sculptor review; independent
    review is a separate later pass, not claimed here). | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/98000605.py
model_file: models/oregon/hood_river/models-by-gers/41f985af-689b-4f90-a81d-30a0a64cdfa1.gltf
index: models/oregon/hood_river/index.yaml
---

# 98000605 — Hood River County Library and Georgiana Smith Park

502 State St., Hood River, Hood River County, Oregon.

Status **held** — held: Footprint 908 m2 / 51m long vs nomination library 52x68 ft (328 m2); polygon merges park/deck/adjacent mass west of library, so rooted model would triple library size. GERS `41f985af-689b-4f90-a81d-30a0a64cdfa1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000605.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 908 m2 / 51m long vs nomination library 52x68 ft (328 m2); polygon merges park/deck/adjacent mass west of library, so rooted model would triple library size

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: HELD — excluded from publishable set (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**98000605 — Hood River County Library and Georgiana Smith Park (Hood River, OR)**

Verdict: HELD — excluded from publishable set (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1913-14 Jacobethan Carnegie library 52x68ft, brick cast-stone trim, central gable roof lower flat wings, stepped parapet gables, Tudor-arch portico, leaded multi-pane windows; photos viewed. HELD footprint

Model: Overture footprint/GERS `41f985af-689b-4f90-a81d-30a0a64cdfa1` roots shape/orientation/size; eave 8 m, total 11 m; model bbox approx 51.5 x 22.4 m plan, 11.0 m high. Packet `models/oregon/by-gers/41f985af-689b-4f90-a81d-30a0a64cdfa1/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Held reason: Footprint 908 m2 / 51m long vs nomination library 52x68 ft (328 m2); polygon merges park/deck/adjacent mass west of library, so rooted model would triple library size

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/98000605.py`, render1, render2, `models/oregon/by-gers/41f985af-689b-4f90-a81d-30a0a64cdfa1/model.gltf`, `models/oregon/by-gers/41f985af-689b-4f90-a81d-30a0a64cdfa1/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Held reason: Footprint 908 m2 / 51m long vs nomination library 52x68 ft (328 m2); polygon merges park/deck/adjacent mass west of library, so rooted model would triple library size
Largest discrepancy fix: held confirmed (908m2 merged park/deck vs 52x68ft library); stepped parapet crests + Tudor-arch portico strengthened on held model. Regenerated bespoke script (no procedural generator), render3 saved: render3.
