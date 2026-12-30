---
nrhp_ref: '72001078'
nrhp_refs_all:
- '72001078'
name: Philomath College
state: oregon
county: Benton
county_slug: benton
city: Philomath
address: Main St.
gers_id: 8289af05-00d9-44cf-92ce-596b11215b06
status: finished
publishable: true
held_reason: null
lon: -123.37061946153845
lat: 44.541240384615385
eave_height_m: 8.0
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001078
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
source_script: pipeline/manual/72001078.py
model_file: models/oregon/benton/models-by-gers/8289af05-00d9-44cf-92ce-596b11215b06.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.37061946153845
  lat: 44.541240384615385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000097033dd4b6d75ec00b0e2f88484546407fc16ed8b6d75ec0cea78e554a454640060fd3beb9d75ec0fe2b2b4d4a4546401e51a1bab9d75ec03a92cb7f48454640d53c47e4bbd75ec06a16687748454640ed7e15e0bbd75ec0d0436d1b464546401e51a1bab9d75ec0a1bfd023464546401e51a1bab9d75ec09088299144454640677fa0dcb6d75ec060048d99444546404f3dd2e0b6d75ec0fa0ad28c45454640ebabab02b5d75ec0fa0ad28c45454640d369dd06b5d75ec0db8992904845464097033dd4b6d75ec00b0e2f8848454640
  bbox:
  - -123.370843
  - 44.541155
  - -123.370423
  - 44.541331
  index_anchor_offset_m: 1.09
---

# 72001078 — Philomath College

Main St., Philomath, Benton County, Oregon.

Status **finished**. GERS `8289af05-00d9-44cf-92ce-596b11215b06`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/72001078.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**72001078 — Philomath College (Philomath)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1866 Philomath College brick central pavilion 40x60ft 2-story stone foundation, gable roof box cornice lunettes, 3 bays brick pilasters, hooded lintels many-pane sash, 1905/07 wings cruciform segmental-arch coupled windows, octagonal louvered belfry shallow dome forward of center; photo front

Model: bespoke `pipeline/manual/72001078.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 445 m2, GERS `8289af05-00d9-44cf-92ce-596b11215b06`).
Eave 8.0 m, total 12.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
belfry underscaled; enlarged belvedere. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/72001078.py`; packet `models/oregon/by-gers/8289af05-00d9-44cf-92ce-596b11215b06/model.gltf` +
`metadata.json` (172911 bytes, sha256 5e9017547f1b…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/72001078-Text.pdf), nomination photos viewed (72001078-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to south front (render2 showed rear); octagonal belfry shrunk, lowered and moved forward of center with shallow dome, central pediment gable widened/lowered.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
