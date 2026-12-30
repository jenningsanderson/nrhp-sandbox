---
nrhp_ref: '80003357'
nrhp_refs_all:
- '80003357'
name: Auditorium and Music Hall
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 920, 924, 926, 928 SW 3rd Ave.
gers_id: 2fc637cc-ba53-4dc9-bf04-ebec0263d672
status: finished
publishable: true
held_reason: null
lon: -122.67613132
lat: 45.516449879999996
eave_height_m: 19.0
total_height_m: 20.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003357.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003357.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003357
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
source_script: pipeline/manual/80003357.py
model_file: models/oregon/multnomah/models-by-gers/2fc637cc-ba53-4dc9-bf04-ebec0263d672.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67613132
  lat: 45.516449879999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000007077b1343ab5ec081c4c0841bc24640ff03519c48ab5ec01a4f04711ec24640ab7587b949ab5ec0a5a0db4b1ac24640b378b13044ab5ec00c16985f17c2464007077b1343ab5ec081c4c0841bc24640
  bbox:
  - -122.6763748
  - 45.5163383
  - -122.675969
  - 45.516554
  index_anchor_offset_m: 3.19
---

# 80003357 — Auditorium and Music Hall

920, 924, 926, 928 SW 3rd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `2fc637cc-ba53-4dc9-bf04-ebec0263d672`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003357.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003357 — Auditorium and Music Hall (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 4st Auditorium/Music Hall 50x93ft, 68ft high, exuberant brick/stone facade, arched upper windows, cornice, storefronts; photo front elevation

Model: bespoke `pipeline/manual/80003357.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 423 m2, GERS `2fc637cc-ba53-4dc9-bf04-ebec0263d672`).
Eave 19.0 m, total 20.7 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
arched top floor absent; arch panels and bands added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003357.py`; packet `models/oregon/by-gers/2fc637cc-ba53-4dc9-bf04-ebec0263d672/model.gltf` +
`metadata.json` (294552 bytes, sha256 d3b32b3306cf…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/80003357-Text.pdf`), nomination photos viewed (`80003357-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: floating awning + ground arch removed, arched top-floor facade panels + crest/cornice added, azimuth to front. Regenerated bespoke script (no procedural generator), render3 saved: render3.
