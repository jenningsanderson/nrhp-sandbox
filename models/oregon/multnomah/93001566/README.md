---
nrhp_ref: '93001566'
nrhp_refs_all:
- '93001566'
name: Frances Building and Echo Theater
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3628--3646 SE. Hawthorne Blvd.
gers_id: cfb5a462-5a99-44b5-b44e-7ac8ed59e7cd
status: held
publishable: false
held_reason: 'Footprint fragment: Overture polygon 286 m2 is only a strip of the 95x57 ft Frances Building
  and omits most of it and the Echo Theater (~890 m2 combined); true form sculpted, held for rematch'
lon: -122.6260669
lat: 45.5118435
eave_height_m: 7.6
total_height_m: 7.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001566.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001566.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001566
quality:
  verdict: held
  held_reason: 'Footprint fragment: Overture polygon 286 m2 is only a strip of the 95x57 ft Frances Building
    and omits most of it and the Echo Theater (~890 m2 combined); true form sculpted, held for rematch'
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: '{''footprintAreaM2'': 286, ''expectedAreaM2'': 890, ''note'': ''strip+spur fragment''}'
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93001566.py
model_file: models/oregon/multnomah/models-by-gers/cfb5a462-5a99-44b5-b44e-7ac8ed59e7cd.gltf
index: models/oregon/multnomah/index.yaml
---

# 93001566 — Frances Building and Echo Theater

3628--3646 SE. Hawthorne Blvd., Portland, Multnomah County, Oregon.

Status **held** — held: Footprint fragment: Overture polygon 286 m2 is only a strip of the 95x57 ft Frances Building and omits most of it and the Echo Theater (~890 m2 combined); true form sculpted, held for rematch. GERS `cfb5a462-5a99-44b5-b44e-7ac8ed59e7cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001566.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

{'footprintAreaM2': 286, 'expectedAreaM2': 890, 'note': 'strip+spur fragment'}

## Gaps

- Held for rematch to full Frances+Echo footprint; not publishable as sited on fragment
- Arched entry arch simplified to prism cap; storefront alteration state per 1993 photos

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001566 Frances Building and Echo Theater, Portland — HELD**

Manual bespoke sculpt (`pipeline/manual/93001566.py`) from nomination Text read (Section 7/5) + Photos viewed (pdftoppm sheets), Overture footprint/GERS rooted via `_oregon_builder`/`_oregon_finish`. No generic generator, no photo textures, no NPS fetch (cached PDFs in `conflation/oregon/cache/`).

### Evidence
1911 cream face brick; Frances 2-story 95x57 ft Hawthorne front, rusticated piers, sill belt, dentil cornice, flat roof, 4 storefronts, arched theater entry; Echo 1-story hip roof, 2 louvered dormers on 37th slope.

### Render-vs-photo iteration (2)
- Render1: render1 viewed vs nomination photos.
- Render2: render2 viewed; fixes: Queue footprint 286 m2 is a 29x9 m strip+spur fragment vs ~890 m2 combined text plan. True combined form aligned to footprint width/east edge; held=true. Render2 az145 Hawthorne view; roof diagonal is painter-sort artifact on flat quad. Needs rematch to full footprint.

### Gaps
See metadata.json `bestModel.gaps`/`evidence`, held flag and height note. Independent review completed (render3, below).

### Independent review (iteration 3, 2026-12-27)
Reviewer did not sculpt this model. Cache Text read, Photos viewed, render2/script/REVIEW/metadata checked. Largest discrepancy fixed: Frances flat roof was a painter-artifact quad merging with the theater hip, theater ridge (7.9m) exceeded the Frances cornice, and dormers faced west. Replaced with flat built-up roof slab, lowered theater hip ridge to 7.05m, enlarged dormers facing east/37th, narrowed storefront glass with piers/transoms. Render3 viewed: flat-vs-hip distinction and dormer read correctly (dark roof planes still overlap in painter-sort projection). Held preserved: 286m2 fragment footprint.
- Render3: render3 viewed vs nomination photos.
- Verdict: **HELD (preserved)**.
