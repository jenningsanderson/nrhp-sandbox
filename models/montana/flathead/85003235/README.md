---
nrhp_ref: '85003235'
nrhp_refs_all:
- '85003235'
name: Izaak Walton Inn
state: montana
county: Flathead
county_slug: flathead
city: Essex
address: Off US 2 adjacent to RR in Essex
gers_id: b5a98058-f105-4f04-972f-6d07de800cc7
status: finished
publishable: true
held_reason: null
lon: -113.6119036375
lat: 48.2786612125
eave_height_m: 6.85
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003235.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003235.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003235
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 4
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/85003235.py
model_file: models/montana/flathead/models-by-gers/b5a98058-f105-4f04-972f-6d07de800cc7.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.6119036375
  lat: 48.2786612125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/flathead-churn/phase1.json
  footprint_wkb_hex: 010300000001000000100000007aab09fd27675cc0c929f004b1234840bb7aba5f2a675cc022b7706ab1234840cc2ac7bf2a675cc042f6306aad2348402bd43f2d2b675cc00c6da57cad234840d2fe07582b675cc07352f3b0ab23484007fbc09f2b675cc02b8c88bdab234840d2fb6b1e2c675cc00a6c297ba6234840dff714a529675cc05ee04d12a623484026be7f9829675cc0ceddae97a62348403e48050429675cc05d6a847ea623484021a523ca28675cc04436ebe7a8234840d40d147827675cc05012b7afa82348400a80965327675cc0c1519731aa2348406971c63027675cc07957e2a6ab234840bc0dc57828675cc043fc68ddab2348407aab09fd27675cc0c929f004b1234840
  bbox:
  - -113.6120678
  - 48.2785056
  - -113.611767
  - 48.2788518
  index_anchor_offset_m: 36.86
---

# 85003235 — Izaak Walton Inn

Off US 2 adjacent to RR in Essex, Essex, Flathead County, Montana.

Status **finished**. GERS `b5a98058-f105-4f04-972f-6d07de800cc7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003235.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Clipped gable ends approximated by long-ridge hip prism
- Half-timber pattern simplified to rails/verticals; sign lettering not modeled
- Fire escapes simplified platforms at gable ends; east entrance porch partly behind footprint step

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85003235 Izaak Walton Inn — REVIEW (Flathead churn 2026-12-28)**

Match: matched GERS b5a98058-f105-4f04-972f-6d07de800cc7 assumptive=True tier B distanceM 26.83 areaM2 534.5
Evidence: Nearest b5a98058 (26.8m, 534.5m2, 3 floors, h7.04) accepted assumptive: name LOGE Glacier (inn's current brand), contains 290 Izaak Walton Inn Road address and Loge Glacier/Izaak Walton Inn places; long rectangular hotel massing fits 2.5-story inn; fd195d81 (47.1m, 62.9m2 ML rectangle) and da243670 (77.6m, 268.6m2) rejected: outbuilding scale / no inn name or address, south of inn

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003235.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003235.pdf (cache conflation/flathead-churn/cache/85003235-*.pdf, text read, photos viewed)

### Iterations
- render1 W view: shed dormers buried slits in roof slope, east chimney grey tower, half-timber sparse
- render2 dormers proud/taller, chimney brick, half-timber rails added
- render3 JUDGE same-agent: rails shortened/angled to follow facade (were floating over stepped west wall)

### Critical judge (same-agent second pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 4, 'footprintFit': 3.5} mean 3.6. Footprint-fit >=2.5 required to publish; Schoenberger held at 2.

### Gaps
- Clipped gable ends approximated by long-ridge hip prism
- Half-timber pattern simplified to rails/verticals; sign lettering not modeled
- Fire escapes simplified platforms at gable ends; east entrance porch partly behind footprint step

Result: finished models/montana/flathead/models-by-gers/b5a98058-f105-4f04-972f-6d07de800cc7.gltf bytes=275271 sha256=c4bc6693b2ed9a4daeb9b0238c1303a84bb0c595ee11be3ef708d7ae71646cec

### Independent critical judge (separate agent, 2026-12-28)
Re-read nomination cache text + viewed photo pages + render3. Scores /5 post-fix: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3.5} mean 3.50. INDEP JUDGE render4: half-timber verticals were reversed-slope (hidden S/floating N) - replotted on actual stepped facades + segmented rails; shed dormers enlarged 8.5->10.5m/4 lights; east chimney slimmed.
Render: render4
