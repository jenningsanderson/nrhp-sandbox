---
nrhp_ref: '80003368'
nrhp_refs_all:
- '80003368'
name: Jefferson Substation
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 37 SW Jefferson St.
gers_id: 1cfd383b-a38b-4c75-ac6d-c04e941fc06b
status: held
publishable: false
held_reason: HELD footprint 80x78m/3656m2 solid rectangle merges substation+addition+yard/block vs 50x100ft
  original; uniform extrusion misrepresents plan
lon: -122.6751473
lat: 45.5138946
eave_height_m: 13
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003368
quality:
  verdict: held
  held_reason: HELD footprint 80x78m/3656m2 solid rectangle merges substation+addition+yard/block vs 50x100ft
    original; uniform extrusion misrepresents plan
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 80x78m/3656m2 solid rectangle merges substation+addition+yard/block
    vs 50x100ft original; uniform extrusion misrepresents plan
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/80003368.py
model_file: models/oregon/multnomah/models-by-gers/1cfd383b-a38b-4c75-ac6d-c04e941fc06b.gltf
index: models/oregon/multnomah/index.yaml
---

# 80003368 — Jefferson Substation

37 SW Jefferson St., Portland, Multnomah County, Oregon.

Status **held** — held: HELD footprint 80x78m/3656m2 solid rectangle merges substation+addition+yard/block vs 50x100ft original; uniform extrusion misrepresents plan. GERS `1cfd383b-a38b-4c75-ac6d-c04e941fc06b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003368.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 80x78m/3656m2 solid rectangle merges substation+addition+yard/block vs 50x100ft original; uniform extrusion misrepresents plan

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003368 — Jefferson Substation, Portland**

Verdict: held
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: reinforced concrete frame red-brick infill substation,paired 4/4+6/6 sash in concrete bays,original 50x100ft plus addition; photo NE 4st industrial
Model: eave 13 m, total 13.6 m; GERS 1cfd383b-a38b-4c75-ac6d-c04e941fc06b; Overture footprint area 3680 m2, queue height 12.6, floors 17, match score 73.5. Bespoke script pipeline/manual/80003368.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: HELD footprint 80x78m/3656m2 solid rectangle merges substation+addition+yard/block vs 50x100ft original; uniform extrusion misrepresents plan
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/80003368.py; models/oregon/by-gers/1cfd383b-a38b-4c75-ac6d-c04e941fc06b/model.gltf; models/oregon/by-gers/1cfd383b-a38b-4c75-ac6d-c04e941fc06b/metadata.json; render1; render2; 80003368-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed (footprint merges substation+addition+yard); industrial sash enlarged to full concrete-bay glass bands per NE photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD footprint 80x78m/3656m2 solid rectangle merges substation+addition+yard/block vs 50x100ft original; uniform extrusion misrepresents plan
