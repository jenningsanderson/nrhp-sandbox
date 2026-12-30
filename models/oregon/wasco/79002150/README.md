---
nrhp_ref: '79002150'
nrhp_refs_all:
- '82003754'
- '79002150'
name: Columbia Southern Hotel
state: oregon
county: Wasco
county_slug: wasco
city: Shaniko
address: 4th and E Sts.
gers_id: 74b91205-5c87-4794-a183-c7545b8f63e9
status: finished
publishable: true
held_reason: null
lon: -120.75283560000001
lat: 45.00376001428572
eave_height_m: 6.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002150
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: district merged block
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002150.py
model_file: models/oregon/wasco/models-by-gers/74b91205-5c87-4794-a183-c7545b8f63e9.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -120.75283560000001
  lat: 45.00376001428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000d75647e92d305ec01b29006b7a8046409915e52d32305ec03870bd5c7a8046405238712832305ec08d4c7622778046406d08e9842b305ec0abc1453877804640aee06d942b305ec059a4897780804640d15158f32d305ec01ee8fc6f80804640d75647e92d305ec01b29006b7a804640
  bbox:
  - -120.7530627
  - 45.0036357
  - -120.7526562
  - 45.0039205
  index_anchor_offset_m: 11.12
---

# 79002150 — Columbia Southern Hotel

4th and E Sts., Shaniko, Wasco County, Oregon.

Status **finished**. GERS `74b91205-5c87-4794-a183-c7545b8f63e9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002150.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

district merged block

## Gaps

- Footprint wings ~11m wide vs text 9.1m (30ft) - rooted in Overture footprint as-is; corner truncation small in footprint, entry modelled diagonal at corner
- Later south shopfront (post-1920) not separately modelled

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002150 Columbia Southern Hotel, Shaniko — publishable**

Manual bespoke sculpt (`pipeline/manual/79002150.py`) from nomination Text read (Section 7/5) + Photos viewed (pdftoppm sheets), Overture footprint/GERS rooted via `_oregon_builder`/`_oregon_finish`. No generic generator, no photo textures, no NPS fetch (cached PDFs in `conflation/oregon/cache/`).

### Evidence
1900-02 L-shaped 2-story brick Italianate, 30x100 ft wings, round/segmental arches, truncated SE corner entry, wrap porch with deck/railing, quoins, corbelled belts/parapet, parapet stove flues.

### Render-vs-photo iteration (2)
- Render1: render1 viewed vs nomination photos.
- Render2: render2 viewed; fixes: Render2: porch railing solid panel -> top rail, posts thickened. Footprint wings ~11 m vs text 9.1 m, rooted as-is; Overture height 7.22 low vs 13 ft ceilings, eave 8.4 used.

### Gaps
See metadata.json `bestModel.gaps`/`evidence`, held flag and height note. Independent review completed (render3, below).

### Independent review (iteration 3, 2026-12-27)
Reviewer did not sculpt this model. Cache Text read, Photos viewed, render2/script/REVIEW/metadata checked. Largest discrepancy fixed: Wrap porch read as spindly posts with floating top rail vs photos 1/3 white deck, fascia, balustrade; parapet flues too many/tall. Deepened deck fascia, added mid-rails + balusters, stouter posts, flues spaced 6m at 9.55m total. Render3 viewed: porch deck/railing and flue row match SE corner photos.
- Render3: render3 viewed vs nomination photos.
- Verdict: **publishable**.
