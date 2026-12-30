---
nrhp_ref: '80002404'
nrhp_refs_all:
- '80002404'
name: Chouteau County Courthouse
state: montana
county: Chouteau
county_slug: chouteau
city: Fort Benton
address: 1308 Franklin St.
gers_id: 0e8a2d76-b328-45ff-8aa0-5c389cf099c1
status: finished
publishable: true
held_reason: null
lon: -110.67151067741936
lat: 47.81759031935484
eave_height_m: 9.4
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002404.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002404.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002404
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002404.py
model_file: models/montana/chouteau/models-by-gers/0e8a2d76-b328-45ff-8aa0-5c389cf099c1.gltf
index: models/montana/chouteau/index.yaml
anchor:
  lon: -110.67151067741936
  lat: 47.81759031935484
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/rosebud-chouteau-churn/phase1b.json
  footprint_wkb_hex: 0103000000010000001f00000004bf57bef8aa5bc03b3eb555a4e847407bc44373f8aa5bc03be2900da4e847404b129557f8aa5bc047489341a4e84740bd299b28f8aa5bc0be1cd198a4e84740813ffcfcf7aa5bc023b42feaa4e84740a55d96c0f7aa5bc09fbb6e5ba5e847409998d30af8aa5bc00b58bca2a5e84740fe8ef2ddf7aa5bc02e2e9ff6a5e84740469a7807f8aa5bc0815a0c1ea6e847402209b1e9f7aa5bc0757e4056a6e8474069143713f8aa5bc05d6a847ea6e847409337c0ccf7aa5bc0a5e83702a7e847404524af73f8aa5bc0459847a3a7e847401028f62bf8aa5bc04b557f29a8e847409111ab9afbaa5bc0a8ad6c7aabe8474056e2f038fbaa5bc0fb912232ace84740ea9b8fc6fcaa5bc0425255b2ade84740a2ec2de5fcaa5bc0b96e4a79ade84740786ae4a9fdaa5bc0b34fb637aee84740eed9290c00ab5bc09748b3c3a9e84740bf44bc75feaa5bc0800c1d3ba8e847404e44bfb6feaa5bc0c84851c2a7e84740546353f8fdaa5bc075649b0aa7e84740f1d7648dfaaa5bc06b0a09bda3e84740eb76514ffaaa5bc0a650cc30a4e847406e2af7a7f9aa5bc006a1bc8fa3e84740e62fe35cf9aa5bc088dbfc1aa4e84740d4c4f132f9aa5bc0a0efb8f2a3e84740e6d3be14f9aa5bc029d3c32ba4e84740d468cdeaf8aa5bc0ac27a902a4e8474004bf57bef8aa5bc03b3eb555a4e84740
  bbox:
  - -110.6718779
  - 47.8174915
  - -110.6713716
  - 47.8178167
  index_anchor_offset_m: 9.98
---

# 80002404 — Chouteau County Courthouse

1308 Franklin St., Fort Benton, Chouteau County, Montana.

Status **finished**. GERS `0e8a2d76-b328-45ff-8aa0-5c389cf099c1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002404.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Polygon merges 62x88ft main + rear addition; roof slab longer than main block
- Tower dome pyramidal approximation, 1884 pediment not lettered
- Colours from B/W photos + brick text

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80002404 Chouteau County Courthouse — REVIEW (Tier C tranche5 east/north 2026-12-28)**

Match: matched GERS 0e8a2d76-b328-45ff-8aa0-5c389cf099c1 assumptive=True tier C distanceM 441.1
Evidence: Nearest Front St candidates 117-157m (River Market 2d0b854f, Chamber a1dcaef5 claimed Engine House, Capital Theatre, Governor's Keep) rejected named other buildings; NRHP point offset ~440m E of 1308 Franklin St; Reassigned named 0e8a2d76 'Chouteau County Courthouse' (441m, 695.5m2, rotated grid polygon main+rear addition merged); places Chouteau County Clerk of Court + MSU Extension at 1308 Franklin St at building. Assumptive: polygon merges main+addition, tower/bay positions inferred

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002404.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002404.pdf (cache conflation/tierc-t5/cache/80002404-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: tower/dormer/garage/gable/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3} mean 3.3. Footprint-fit >=2.5 required to publish.

### Gaps
- Polygon merges 62x88ft main + rear addition; roof slab longer than main block
- Tower dome pyramidal approximation, 1884 pediment not lettered
- Colours from B/W photos + brick text

Result: finished models/montana/chouteau/models-by-gers/0e8a2d76-b328-45ff-8aa0-5c389cf099c1.gltf bytes=163551 sha256=1b88924bf817b7f6935610a2af7e60583f4da03eebbc6d6a13ea660911606701
