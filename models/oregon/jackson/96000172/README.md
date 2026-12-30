---
nrhp_ref: '96000172'
nrhp_refs_all:
- '96000172'
name: Medford Central Firehall
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 110 E. Sixth St.
gers_id: 8ad64b3f-39c6-4cc5-8651-d1b766a93d41
status: finished
publishable: true
held_reason: null
lon: -122.87337504
lat: 42.327408059999996
eave_height_m: 8.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000172
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 1030m2/47x42m vs nomination 50x100ft=465m2;
    footprint merges adjacent volume(s), rematch/split needed independentReviewNote: same-agent critical
    judge second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/96000172.py
model_file: models/oregon/jackson/models-by-gers/8ad64b3f-39c6-4cc5-8651-d1b766a93d41.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87337504
  lat: 42.327408059999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000005000000440c8519e4b75ec046387705ec294540ac962a07e9b75ec0bf0af0dde62945408af4914ae7b75ec092da7a3ce3294540ebc9575de2b75ec018080264e8294540440c8519e4b75ec046387705ec294540
  bbox:
  - -122.8735979
  - 42.3272472
  - -122.8731912
  - 42.3275153
  index_anchor_offset_m: 3.37
---

# 96000172 — Medford Central Firehall

110 E. Sixth St., Medford, Jackson County, Oregon.

Status **finished**. GERS `8ad64b3f-39c6-4cc5-8651-d1b766a93d41`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000172.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Address renumbering assumptive
- Tower cap simplified

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 1030m2/47x42m vs nomination 50x100ft=465m2; footprint merges adjacent volume(s), rematch/split needed independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Medford Central Firehall (96000172) — Medford**

- Verdict: **held** — HELD footprint 1030m2/47x42m vs nomination 50x100ft=465m2; footprint merges adjacent volume(s), rematch/split needed
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2st brick fire hall 50x100ft red common bond corbeled corner tower cast-concrete stringcourse, apparatus doors arched upper windows, phases 1908/1921; HELD footprint 1030m2 vs 465m2 plan, photos W/S historic
- Model: 2 modelled floors, eave 8.8 m, total 9.6 m, flat roof, principal-facade azimuth 270°
- Root: Overture footprint/GERS `6d56009e-f9d6-4374-8324-485fb4a86556`, footprint area 1030 m², queue height 7.189736843109131 m / floors None, match score 78.9 (medium), NRHP point distance 3.2 m
- Bespoke features: storefront; arch; tower_corner(b,FRONT,1,3.0,9.6,0.8,mat='wall',octagon=False); band(b,4.4,4.75,'trim',0.14)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/96000172.py`, render1, render2, `models/oregon/by-gers/6d56009e-f9d6-4374-8324-485fb4a86556/model.gltf`, `models/oregon/by-gers/6d56009e-f9d6-4374-8324-485fb4a86556/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: held — HELD footprint 1030m2/47x42m vs nomination 50x100ft=465m2; footprint merges adjacent volume(s), rematch/split needed
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: HELD confirmed: corner tower enlarged + apparatus-door/sign band per Sec7/historic photos; merged footprint held stands. Regenerated bespoke script (no procedural generator), render3 saved: render3.
