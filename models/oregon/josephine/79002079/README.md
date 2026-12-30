---
nrhp_ref: '79002079'
nrhp_refs_all:
- '79002079'
name: Redwoods Hotel
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 310 NW 6th St
gers_id: 3b01448f-8803-4bb1-b4d8-c0e5f3eac74e
status: held
publishable: false
held_reason: 'HELD independent review: footprint rectangle 483m2/34x26m is ground floor incl rear 1st
  ell and old Josephine remnant; Sec7 upper five stories 2500sqft each (half ground 5000), uniform 6st
  rooted extrusion doubles upper mass - rematch/stepped massing needed'
lon: -123.326254
lat: 42.4411057
eave_height_m: 20
total_height_m: 23
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002079
quality:
  verdict: held
  held_reason: 'HELD independent review: footprint rectangle 483m2/34x26m is ground floor incl rear 1st
    ell and old Josephine remnant; Sec7 upper five stories 2500sqft each (half ground 5000), uniform 6st
    rooted extrusion doubles upper mass - rematch/stepped massing needed'
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'HELD independent review: footprint rectangle 483m2 includes rear 1st ell; upper
    floors half footprint area'
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: held (demoted from publishable in independent
    review)'
sculpt: sculpt.py
source_script: pipeline/manual/79002079.py
model_file: models/oregon/josephine/models-by-gers/3b01448f-8803-4bb1-b4d8-c0e5f3eac74e.gltf
index: models/oregon/josephine/index.yaml
---

# 79002079 — Redwoods Hotel

310 NW 6th St, Grants Pass, Josephine County, Oregon.

Status **held** — held: HELD independent review: footprint rectangle 483m2/34x26m is ground floor incl rear 1st ell and old Josephine remnant; Sec7 upper five stories 2500sqft each (half ground 5000), uniform 6st rooted extrusion doubles upper mass - rematch/stepped massing needed. GERS `3b01448f-8803-4bb1-b4d8-c0e5f3eac74e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002079.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD independent review: footprint rectangle 483m2 includes rear 1st ell; upper floors half footprint area

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: held (demoted from publishable in independent review)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002079 — Redwoods Hotel (Grants Pass, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1925-26 6st Redwoods Hotel facing E, white stucco eclectic facade, stone ground arcade/storefronts, paired arched windows upper floors, shaped parapet crests, rear 1st ell in footprint (upper floors smaller, gap); photos viewed

Model: Overture footprint/GERS `3b01448f-8803-4bb1-b4d8-c0e5f3eac74e` roots shape/orientation/size; eave 20 m, total 23 m; model bbox approx 34.7 x 25.9 m plan, 20.7 m high. Packet `models/oregon/by-gers/3b01448f-8803-4bb1-b4d8-c0e5f3eac74e/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/79002079.py`, render1, render2, `models/oregon/by-gers/3b01448f-8803-4bb1-b4d8-c0e5f3eac74e/model.gltf`, `models/oregon/by-gers/3b01448f-8803-4bb1-b4d8-c0e5f3eac74e/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: held (demoted from publishable in independent review)
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Held reason: HELD independent review: footprint rectangle 483m2/34x26m is ground floor incl rear 1st ell and old Josephine remnant; Sec7 upper five stories 2500sqft each (half ground 5000), uniform 6st rooted extrusion doubles upper mass - rematch/stepped massing needed
Largest discrepancy fix: DEMOTED publishable->held: footprint rectangle 483m2 is ground floor incl rear 1st ell/old Josephine remnant, upper floors 2500sqft (half), uniform 6st extrusion doubles upper mass; shaped parapet crests + paired arches strengthened on held model. Regenerated bespoke script (no procedural generator), render3 saved: render3.
