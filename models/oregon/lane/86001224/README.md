---
nrhp_ref: '86001224'
nrhp_refs_all:
- '86001224'
name: University of Oregon Museum of Art
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: University of Oregon, off OR 99
gers_id: 067c50c2-ee60-4f99-91fc-48c9a60cb346
status: held
publishable: false
held_reason: 'HELD independent review: footprint 46x55m/2219m2 uniform 15.5m volume contradicts Sec7 53ft
  front stepping to 15ft at court/cloister wings - split/rematch'
lon: -123.0768289
lat: 44.0442639
eave_height_m: 15.5
total_height_m: 16.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001224.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001224.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001224
quality:
  verdict: held
  held_reason: 'HELD independent review: footprint 46x55m/2219m2 uniform 15.5m volume contradicts Sec7
    53ft front stepping to 15ft at court/cloister wings - split/rematch'
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'HELD independent review: footprint 46x55m/2219m2 uniform 15.5m volume contradicts
    Sec7 53ft front stepping to 15ft at court/cloister wings - split/rematch'
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: held (DEMOTED from publishable)'
sculpt: sculpt.py
source_script: pipeline/manual/86001224.py
model_file: models/oregon/lane/models-by-gers/067c50c2-ee60-4f99-91fc-48c9a60cb346.gltf
index: models/oregon/lane/index.yaml
---

# 86001224 — University of Oregon Museum of Art

University of Oregon, off OR 99, Eugene, Lane County, Oregon.

Status **held** — held: HELD independent review: footprint 46x55m/2219m2 uniform 15.5m volume contradicts Sec7 53ft front stepping to 15ft at court/cloister wings - split/rematch. GERS `067c50c2-ee60-4f99-91fc-48c9a60cb346`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86001224.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD independent review: footprint 46x55m/2219m2 uniform 15.5m volume contradicts Sec7 53ft front stepping to 15ft at court/cloister wings - split/rematch

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: held (DEMOTED from publishable)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86001224 — University of Oregon Museum of Art, Eugene**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st/basement brick museum 187x43ft front ~53ft,patterned brick facade,cast-stone string courses,arched entry/niches,Campbell Court cloister wings in H footprint,photo W facade
Model: eave 15.5 m, total 16.4 m; GERS 067c50c2-ee60-4f99-91fc-48c9a60cb346; Overture footprint area 2171 m2, queue height 9.997650146484375, floors None, match score 61.7. Bespoke script pipeline/manual/86001224.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/86001224.py; models/oregon/by-gers/067c50c2-ee60-4f99-91fc-48c9a60cb346/model.gltf; models/oregon/by-gers/067c50c2-ee60-4f99-91fc-48c9a60cb346/metadata.json; render1; render2; 86001224-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held (DEMOTED from publishable)
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: DEMOTED held: footprint 46x55m/2219m2 uniform 15.5m extrusion vs Sec7 front 53ft stepping down to 15ft at Campbell Court/cloister wings; windowless patterned-brick front with arched entry modelled per W photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD independent review: footprint 46x55m/2219m2 uniform 15.5m volume contradicts Sec7 53ft front stepping to 15ft at court/cloister wings - split/rematch
