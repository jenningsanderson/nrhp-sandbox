---
nrhp_ref: 05000826
nrhp_refs_all:
- 05000826
name: Hiberian Hall
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 128 NE Russell
gers_id: 92244992-8254-49a8-9f9c-2751e98a124a
status: finished
publishable: true
held_reason: null
lon: -122.663501
lat: 45.540691316666674
eave_height_m: 9.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000826.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000826.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000826
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/05000826.py
model_file: models/oregon/multnomah/models-by-gers/92244992-8254-49a8-9f9c-2751e98a124a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.663501
  lat: 45.540691316666674
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000d6bcf44075aa5ec07d282c4c3ac54640ab31d75878aa5ec07d282c4c3ac54640ab31d75878aa5ec0b7bb62a131c54640ab31d75878aa5ec02fde8fdb2fc54640d6bcf44075aa5ec02fde8fdb2fc54640d6bcf44075aa5ec07d282c4c3ac54640
  bbox:
  - -122.6635954
  - 45.540523
  - -122.6634066
  - 45.5408416
  index_anchor_offset_m: 2.0
---

# 05000826 — Hiberian Hall

128 NE Russell, Portland, Multnomah County, Oregon.

Status **finished**. GERS `92244992-8254-49a8-9f9c-2751e98a124a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000826.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05000826 — Hiberian Hall (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/05000826-Text.pdf`, `05000826-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1914 Hibernian Hall Mission 2st rectangular hollow tile/stucco, distinctive front parapet, auditorium main/ballroom basement; photo Mission parapet arched windows entry

Model: bespoke `pipeline/manual/05000826.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 522 m2, GERS `92244992-8254-49a8-9f9c-2751e98a124a`).
Eave 9.0 m, total 10.6 m, roof `flat`, floors/opening rows 2.
Features written in script: mission, archwin, arch.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was front-edge/render-azimuth choice hiding the principal facade features
(and, where applicable, roof/feature placement noted in script comments).
Render2 after fix: render azimuth corrected to principal front elevation,
feature placement corrected where render1 put it on a long side.
Renders: render1, render2.

Gaps: Secondary elevations/additions simplified to footprint walls + principal
roof mass; fine ornament (brackets, cresting, patterned shingles/brick,
signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/05000826.py`; packet `models/oregon/by-gers/92244992-8254-49a8-9f9c-2751e98a124a/model.gltf` +
`metadata.json` (245186 bytes, sha256 42655198e469…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/05000826-Text.pdf`), nomination photos viewed (`05000826-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: Mission parapet read as low crenellation and front arch was marginal; parapet peak raised, arch enlarged to central portal, azimuth to north front. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
