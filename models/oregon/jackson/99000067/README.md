---
nrhp_ref: '99000067'
nrhp_refs_all:
- '99000067'
name: Beeson--Foss Ranch
state: oregon
county: Jackson
county_slug: jackson
city: Talent
address: 6371 Wagner Creek Rd.
gers_id: b433bcfd-0b7b-48d0-8575-5108877d6aa5
status: finished
publishable: true
held_reason: null
lon: -122.79292849999999
lat: 42.2342138
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000067.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000067.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000067
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/99000067.py
model_file: models/oregon/jackson/models-by-gers/b433bcfd-0b7b-48d0-8575-5108877d6aa5.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.79292849999999
  lat: 42.2342138
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000eb837698c0b25ec044a51133fb1d45403fb37ff9bfb25ec0c8ebc1a4f81d4540bdf44075bdb25ec0e5fe34fff91d454069c53714beb25ec0ccf8ad8cfc1d4540eb837698c0b25ec044a51133fb1d4540
  bbox:
  - -122.7930051
  - 42.2341505
  - -122.7928136
  - 42.2342697
  index_anchor_offset_m: 1.63
---

# 99000067 — Beeson--Foss Ranch

6371 Wagner Creek Rd., Talent, Jackson County, Oregon.

Status **finished**. GERS `b433bcfd-0b7b-48d0-8575-5108877d6aa5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000067.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000067 — Beeson--Foss Ranch (Talent)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Beeson-Foss ranch house, Queen Anne/Italianate vernacular weatherboard, cross gables, porch, bay; historic photo front, model matched house only in ranch complex

Model: bespoke `pipeline/manual/99000067.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 124 m2, GERS `b433bcfd-0b7b-48d0-8575-5108877d6aa5`).
Eave 6.2 m, total 9.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
Complex/estate: only the matched building is modelled.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
cross-gable/porch weak; gablet, porch and bay added, complex caveat in gaps. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/99000067.py`; packet `models/oregon/by-gers/b433bcfd-0b7b-48d0-8575-5108877d6aa5/model.gltf` +
`metadata.json` (94514 bytes, sha256 2f977d33385f…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/99000067-Text.pdf`), nomination photos viewed (`99000067-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: porch narrowed, bay lowered to 1-story box window, cross-gable reduced. Regenerated bespoke script (no procedural generator), render3 saved: render3.
