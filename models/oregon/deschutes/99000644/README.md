---
nrhp_ref: '99000644'
nrhp_refs_all:
- '99000644'
name: Gerking, Jonathan N.B., Homestead
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 65725 Gerking Market Rd.
gers_id: 13e32769-c15d-4c3f-ac38-2ddb6f4d3cfb
status: held
publishable: false
held_reason: Footprint 415 m2 stepped polygon is far larger than the Foursquare house+porch+ell in nomination/photos;
  appears merged with outbuilding(s)/yard mass, so model would misstate house size
lon: -121.344131
lat: 44.1855155
eave_height_m: 6.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000644.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000644.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000644
quality:
  verdict: held
  held_reason: Footprint 415 m2 stepped polygon is far larger than the Foursquare house+porch+ell in nomination/photos;
    appears merged with outbuilding(s)/yard mass, so model would misstate house size
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: Footprint 415 m2 stepped polygon is far larger than the Foursquare house+porch+ell
    in nomination/photos; appears merged with outbuilding(s)/yard mass, so model would misstate house
    size
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — excluded from publishable set (sculptor review; independent
    review is a separate later pass, not claimed here). | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/99000644.py
model_file: models/oregon/deschutes/models-by-gers/13e32769-c15d-4c3f-ac38-2ddb6f4d3cfb.gltf
index: models/oregon/deschutes/index.yaml
---

# 99000644 — Gerking, Jonathan N.B., Homestead

65725 Gerking Market Rd., Bend, Deschutes County, Oregon.

Status **held** — held: Footprint 415 m2 stepped polygon is far larger than the Foursquare house+porch+ell in nomination/photos; appears merged with outbuilding(s)/yard mass, so model would misstate house size. GERS `13e32769-c15d-4c3f-ac38-2ddb6f4d3cfb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000644.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 415 m2 stepped polygon is far larger than the Foursquare house+porch+ell in nomination/photos; appears merged with outbuilding(s)/yard mass, so model would misstate house size

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: HELD — excluded from publishable set (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000644 — Gerking, Jonathan N.B., Homestead (Bend, OR)**

Verdict: HELD — excluded from publishable set (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: c1906 American Foursquare 2st, E enclosed shed porch, hip roof wide eaves, drop siding, 1/1 sash, rear kitchen ell; photos viewed. HELD footprint

Model: Overture footprint/GERS `13e32769-c15d-4c3f-ac38-2ddb6f4d3cfb` roots shape/orientation/size; eave 6.5 m, total 9.5 m; model bbox approx 23.0 x 30.9 m plan, 9.5 m high. Packet `models/oregon/by-gers/13e32769-c15d-4c3f-ac38-2ddb6f4d3cfb/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Held reason: Footprint 415 m2 stepped polygon is far larger than the Foursquare house+porch+ell in nomination/photos; appears merged with outbuilding(s)/yard mass, so model would misstate house size

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/99000644.py`, render1, render2, `models/oregon/by-gers/13e32769-c15d-4c3f-ac38-2ddb6f4d3cfb/model.gltf`, `models/oregon/by-gers/13e32769-c15d-4c3f-ac38-2ddb6f4d3cfb/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Held reason: Footprint 415 m2 stepped polygon is far larger than the Foursquare house+porch+ell in nomination/photos; appears merged with outbuilding(s)/yard mass, so model would misstate house size
Largest discrepancy fix: held confirmed (415m2 merged footprint vs Foursquare+ell); enclosed E porch glass + frieze band strengthened on held model. Regenerated bespoke script (no procedural generator), render3 saved: render3.
