---
nrhp_ref: '81000486'
nrhp_refs_all:
- '81000486'
name: Boslough-Claycomb House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 1 Hillcrest St.
gers_id: 8bca5bae-bcd8-4a83-82e9-9bb926f748ab
status: finished
publishable: true
held_reason: null
lon: -122.71276814285714
lat: 42.193360285714284
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000486.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000486.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000486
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
source_script: pipeline/manual/81000486.py
model_file: models/oregon/jackson/models-by-gers/8bca5bae-bcd8-4a83-82e9-9bb926f748ab.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71276814285714
  lat: 42.193360285714284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000007000000deee9bb19ead5ec05c566133c0184540fc4c62b59ead5ec07b473250be184540103a8d599bad5ec004cf1841be184540693dd7529bad5ec08573b279c1184540ccdc32969fad5ec050ea268cc11845408b1bb7989fad5ec044149337c0184540deee9bb19ead5ec05c566133c0184540
  bbox:
  - -122.712866
  - 42.1933061
  - -122.7126052
  - 42.1934066
  index_anchor_offset_m: 5.55
---

# 81000486 — Boslough-Claycomb House

1 Hillcrest St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `8bca5bae-bcd8-4a83-82e9-9bb926f748ab`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000486.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000486 — Boslough-Claycomb House (Ashland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/81000486-Text.pdf, 81000486-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 1st Bungalow 36x60ft, longitudinal gable crossed by 2 north gables, east front porch shed roof on tapered cobblestone columns, shingle+weatherboard light paint, stone chimney; photo low bungalow porch

Model: bespoke `pipeline/manual/81000486.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 205 m2, GERS `8bca5bae-bcd8-4a83-82e9-9bb926f748ab`).
Eave 3.4 m, total 5.6 m, roof `gable`, floors/opening rows 1,
front azimuth ~91deg. Features written in script: porch_wide, gablets:2, chimneys:1, stonebase.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/81000486.py`; packet `models/oregon/by-gers/8bca5bae-bcd8-4a83-82e9-9bb926f748ab/model.gltf` +
`metadata.json` (68479 bytes, sha256 54b9b6cb1668…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/81000486-Text.pdf`), nomination photos viewed (`81000486-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: east front porch columns were thin trim posts; tapered cobblestone porch columns and dominant front cross-gable per Sec7/photo added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
