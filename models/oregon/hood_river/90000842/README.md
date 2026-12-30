---
nrhp_ref: '90000842'
nrhp_refs_all:
- '90000842'
name: Valley Theater
state: oregon
county: Hood River
county_slug: hood_river
city: Parkdale
address: 4945 Baseline Rd.
gers_id: 880b5e5b-cc78-4748-99de-b10a72c51497
status: finished
publishable: true
held_reason: null
lon: -121.59517226
lat: 45.51944406
eave_height_m: 5.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000842.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000842.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000842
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
source_script: pipeline/manual/90000842.py
model_file: models/oregon/hood_river/models-by-gers/880b5e5b-cc78-4748-99de-b10a72c51497.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.59517226
  lat: 45.51944406
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000060178f9c16665ec0f4b006de7fc246405f56725f18665ec07733fed87fc24640c47aa35618665ec0d496df0e79c24640c53bc09316665ec0bc54111379c2464060178f9c16665ec0f4b006de7fc24640
  bbox:
  - -121.5952376
  - 45.5193194
  - -121.595128
  - 45.5195272
  index_anchor_offset_m: 2.44
---

# 90000842 — Valley Theater

4945 Baseline Rd., Parkdale, Hood River County, Oregon.

Status **finished**. GERS `880b5e5b-cc78-4748-99de-b10a72c51497`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000842.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000842 — Valley Theater (Parkdale)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1937 false-front Valley Theater 30x70ft, wood siding, simple gable behind arched false front, central entry flanking windows; photo north front

Model: bespoke `pipeline/manual/90000842.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 193 m2, GERS `880b5e5b-cc78-4748-99de-b10a72c51497`).
Eave 5.6 m, total 7.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
arched false front read as plain gable; arched front panel enlarged. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/90000842.py`; packet `models/oregon/by-gers/880b5e5b-cc78-4748-99de-b10a72c51497/model.gltf` +
`metadata.json` (56885 bytes, sha256 a0cf6fd2b6fe…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/90000842-Text.pdf`), nomination photos viewed (`90000842-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: segmental-arched false front enlarged to span facade and rise above roof, marquee instead of floating awning, azimuth to north front. Regenerated bespoke script (no procedural generator), render3 saved: render3.
