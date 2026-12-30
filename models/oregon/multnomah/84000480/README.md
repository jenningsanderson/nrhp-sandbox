---
nrhp_ref: '84000480'
nrhp_refs_all:
- '84000480'
name: Albers Brothers Milling Company
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1118-1130 Front Ave.
gers_id: e5ce45bb-c40f-4ef2-90a4-f60be9ea0b71
status: held
publishable: false
held_reason: HELD footprint 3459m2/86x80m merges main mill,office wing,east concrete/wood additions over
  river; uniform 6st extrusion misstates stepped massing
lon: -122.6760704
lat: 45.5312137
eave_height_m: 19
total_height_m: 20
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000480.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000480.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000480
quality:
  verdict: held
  held_reason: HELD footprint 3459m2/86x80m merges main mill,office wing,east concrete/wood additions
    over river; uniform 6st extrusion misstates stepped massing
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: merged mill complex
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 3459m2/86x80m merges main mill,office
    wing,east concrete/wood additions over river; uniform 6st extrusion misstates stepped massing | Verdict:
    held'
sculpt: sculpt.py
source_script: pipeline/manual/84000480.py
model_file: models/oregon/multnomah/models-by-gers/e5ce45bb-c40f-4ef2-90a4-f60be9ea0b71.gltf
index: models/oregon/multnomah/index.yaml
---

# 84000480 — Albers Brothers Milling Company

1118-1130 Front Ave., Portland, Multnomah County, Oregon.

Status **held** — held: HELD footprint 3459m2/86x80m merges main mill,office wing,east concrete/wood additions over river; uniform 6st extrusion misstates stepped massing. GERS `e5ce45bb-c40f-4ef2-90a4-f60be9ea0b71`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000480.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged mill complex

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- Footprint mismatch: merged mill complex

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 3459m2/86x80m merges main mill,office wing,east concrete/wood additions over river; uniform 6st extrusion misstates stepped massing | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84000480 — Albers Brothers Milling Company, Portland**

Verdict: held — HELD footprint 3459m2/86x80m merges main mill,office wing,east concrete/wood additions over river; uniform 6st extrusion misstates stepped massing
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: 6st brick/RC utilitarian mill 1909-11 flat roofs,W facade 8 bays+large end bay,3st office wing left,loading dock sliding doors shed roof,3/3 sash+side lights,corbelled frieze,photo NW + E river elevation water tower frame
Model: eave 19 m, total 20 m, 6 modelled floor(s), flat roof; GERS e5ce45bb-c40f-4ef2-90a4-f60be9ea0b71; Overture footprint area 3459 m2, queue height 12.4, floors 6, match score 95.0. Bespoke features in script: awning_front(b,FRONT,3.6,0.9,2.0); band(b,17.8,18.6,'trim',0.12); b.box('accent',b.cx,b.cy,20,23,4,4)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Footprint mismatch: merged mill complex. Separate reviewer follows.
Files: pipeline/manual/84000480.py; models/oregon/by-gers/e5ce45bb-c40f-4ef2-90a4-f60be9ea0b71/model.gltf; models/oregon/by-gers/e5ce45bb-c40f-4ef2-90a4-f60be9ea0b71/metadata.json; render1; render2; 84000480-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed: merged mill/office/additions; added water-tower tank from E photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD footprint 3459m2/86x80m merges main mill,office wing,east concrete/wood additions over river; uniform 6st extrusion misstates stepped massing
