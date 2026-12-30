---
nrhp_ref: '75001596'
nrhp_refs_all:
- '75001596'
name: Marks, Morris, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1501 SW Harrison St.
gers_id: fb1833cd-ad36-481d-a4d8-7295283a0cb5
status: finished
publishable: true
held_reason: null
lon: -122.69195484
lat: 45.5137738
eave_height_m: 7.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001596.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001596.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001596
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: full-height slant bays/portico narrowed (oversize glass
    slabs in render2), azimuth to street facade, total to chimney'
sculpt: sculpt.py
source_script: pipeline/manual/75001596.py
model_file: models/oregon/multnomah/models-by-gers/fb1833cd-ad36-481d-a4d8-7295283a0cb5.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69195484
  lat: 45.5137738
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000403b962d48ac5ec0df1ad82ac1c14640e7f5cc3747ac5ec024175234c5c146408db800344aac5ec0d0e4ac99c6c14640e5fdc9294bac5ec0f6285c8fc2c14640403b962d48ac5ec0df1ad82ac1c14640
  bbox:
  - -122.6920876
  - 45.5137075
  - -122.6918468
  - 45.5138733
  index_anchor_offset_m: 2.07
---

# 75001596 — Marks, Morris, House

1501 SW Harrison St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `fb1833cd-ad36-481d-a4d8-7295283a0cb5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001596.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: full-height slant bays/portico narrowed (oversize glass slabs in render2), azimuth to street facade, total to chimney

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**75001596 — Marks, Morris, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Italianate 2-story house creamy tan/rust sash originally (gray at nomination), recessed entry balustraded portico, full-height slant bays flanking, round/segmental windows bracketed cornice truncated hip; photo street facade

Model: bespoke `pipeline/manual/75001596.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 217 m2, GERS `fb1833cd-ad36-481d-a4d8-7295283a0cb5`).
Eave 7.0 m, total/ridge 8.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
band2(b,3.5,3.9,'trim',0.16); chimney_at(b,b.cx+3,b.cy,9.4). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/75001596.py`; packet `models/oregon/by-gers/fb1833cd-ad36-481d-a4d8-7295283a0cb5/model.gltf` +
`metadata.json` (182192 bytes, sha256 923ad0ad3901…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: full-height slant bays/portico narrowed (oversize glass slabs in render2), azimuth to street facade, total to chimney.

Render3: render3. Verdict: publishable.
