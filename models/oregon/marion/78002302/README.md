---
nrhp_ref: '78002302'
nrhp_refs_all:
- '78002302'
name: Reed Opera House and McCornack Block Addition
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 189 and 177 Liberty St., NE
gers_id: 9ec17e05-e5be-49bf-9d35-0c13729af53a
status: finished
publishable: true
held_reason: null
lon: -123.03888504
lat: 44.94100987
eave_height_m: 12.6
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002302.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002302.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002302
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/78002302.py
model_file: models/oregon/marion/models-by-gers/9ec17e05-e5be-49bf-9d35-0c13729af53a.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.03888504
  lat: 44.94100987
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000000a000000e30632f17dc25ec005df347d76784640b2e9526d81c25ec00a0cfe2378784640db79d10d83c25ec0fb8adaa271784640427ffc007fc25ec02c8b78a16f7846409b2622b27ec25ec0d858d3067178464027220db878c25ec0212baee06d784640819b204578c25ec0ebc9fca36f7846407c54b25277c25ec0a1af6a5a737846400299428c7cc25ec0297398d475784640e30632f17dc25ec005df347d76784640
  bbox:
  - -123.0392489
  - 44.9408532
  - -123.0385329
  - 44.9411664
  index_anchor_offset_m: 1.81
---

# 78002302 — Reed Opera House and McCornack Block Addition

189 and 177 Liberty St., NE, Salem, Marion County, Oregon.

Status **finished**. GERS `9ec17e05-e5be-49bf-9d35-0c13729af53a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002302.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002302 — Reed Opera House and McCornack Block Addition (Salem)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1869-70 Reed Opera House Italianate brick 3-story 57x164ft + ell, Liberty 2 large bays+central entrance, Court 7 bays, 3 round-arch windows/bay upper, dentil belt courses, rusticated pilasters, solid brick parapet (pediment/cornice removed), McCornack addition; historic photos east/north

Model: bespoke `pipeline/manual/78002302.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 1074 m2, GERS `9ec17e05-e5be-49bf-9d35-0c13729af53a`).
Eave 12.6 m, total 13.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
bay rhythm/bands too subtle; strengthened arches and belt courses. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/78002302.py`; packet `models/oregon/by-gers/9ec17e05-e5be-49bf-9d35-0c13729af53a/model.gltf` +
`metadata.json` (327776 bytes, sha256 5e0ba901fd39…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/78002302-Text.pdf), nomination photos viewed (78002302-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: front corrected east rear->Liberty St west facade, azimuth to Liberty/Court corner; upper windows made round-arched tripartite scale per Sec7/photos.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
