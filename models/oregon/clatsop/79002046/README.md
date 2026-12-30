---
nrhp_ref: '79002046'
nrhp_refs_all:
- '79002046'
name: Astor, John Jacob, Hotel
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 1401 Commercial St.
gers_id: 56905d6b-a227-4522-a0bc-e45e7afb4e97
status: held
publishable: false
held_reason: HELD footprint solid 34x39m rectangle fills L-plan courtyard/notch; 8st solid block misrepresents
  L massing
lon: -123.8283194
lat: 46.188745
eave_height_m: 25.3
total_height_m: 26.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002046.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002046.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002046
quality:
  verdict: held
  held_reason: HELD footprint solid 34x39m rectangle fills L-plan courtyard/notch; 8st solid block misrepresents
    L massing
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint solid 34x39m rectangle fills L-plan courtyard/notch; 8st solid block
    misrepresents L massing
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/79002046.py
model_file: models/oregon/clatsop/models-by-gers/56905d6b-a227-4522-a0bc-e45e7afb4e97.gltf
index: models/oregon/clatsop/index.yaml
---

# 79002046 — Astor, John Jacob, Hotel

1401 Commercial St., Astoria, Clatsop County, Oregon.

Status **held** — held: HELD footprint solid 34x39m rectangle fills L-plan courtyard/notch; 8st solid block misrepresents L massing. GERS `56905d6b-a227-4522-a0bc-e45e7afb4e97`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002046.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint solid 34x39m rectangle fills L-plan courtyard/notch; 8st solid block misrepresents L massing

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002046 — Astor, John Jacob, Hotel, Astoria**

Verdict: held
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 8st L-plan reinforced concrete Gothic-decorated hotel,tripartite upper openings,strip pilasters to coronet parapet,retail ground floor,photo W/S
Model: eave 25.3 m, total 26.2 m; GERS 56905d6b-a227-4522-a0bc-e45e7afb4e97; Overture footprint area 1136 m2, queue height 25.326416015625, floors 8, match score 71.4. Bespoke script pipeline/manual/79002046.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: HELD footprint solid 34x39m rectangle fills L-plan courtyard/notch; 8st solid block misrepresents L massing
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/79002046.py; models/oregon/by-gers/56905d6b-a227-4522-a0bc-e45e7afb4e97/model.gltf; models/oregon/by-gers/56905d6b-a227-4522-a0bc-e45e7afb4e97/metadata.json; render1; render2; 79002046-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed (solid footprint fills L courtyard); coronet parapet crests enlarged and mezzanine Tudor-arch band added per W/S photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD footprint solid 34x39m rectangle fills L-plan courtyard/notch; 8st solid block misrepresents L massing
