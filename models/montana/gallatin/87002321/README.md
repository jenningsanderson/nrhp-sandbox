---
nrhp_ref: '87002321'
nrhp_refs_all:
- '87002321'
name: Johnson House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 506 N. Bozeman
gers_id: eb99ee1f-86e8-4e03-a1f1-6ac6f66e0eca
status: finished
publishable: true
held_reason: null
lon: -111.03409638000001
lat: 45.6842245
eave_height_m: 5.8
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002321.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002321.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002321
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
source_script: pipeline/manual/87002321.py
model_file: models/montana/gallatin/models-by-gers/eb99ee1f-86e8-4e03-a1f1-6ac6f66e0eca.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03409638000001
  lat: 45.6842245
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 010300000001000000050000000cb2c0b22dc25bc0f686b13b93d74640fb5dd89a2dc25bc0e8cc87b196d74640bec6890a30c25bc0003d68d196d7464005bb062230c25bc038763f5d93d746400cb2c0b22dc25bc0f686b13b93d74640
  bbox:
  - -111.0341878
  - 45.6841807
  - -111.0340335
  - 45.6842901
  index_anchor_offset_m: 1.64
---

# 87002321 — Johnson House

506 N. Bozeman, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `eb99ee1f-86e8-4e03-a1f1-6ac6f66e0eca`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002321.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- L-plan ell filled in Overture square footprint; porch/trigable read approximated
- Greenhouse addition S (1987, under construction) not modeled
- Colours: blue roof from text, brick from photo/text

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87002321 Johnson House — REVIEW (Tier C tranche 2 Gallatin 2026-12-28)**

Match: matched GERS eb99ee1f-86e8-4e03-a1f1-6ac6f66e0eca assumptive=False tier C distanceM 221.0
Evidence: Queue point 18.1km W of nomination UTM 12/497420/5058750 (Churchill/Anderson Rd candidates rejected, wrong site); Corrected +1km envelope at nomination UTM: eb99ee1f CONTAINS exact 506 North Bozeman Avenue address point, 135.9m2; square footprint = L-plan+porch+rear addition merged. Identity not assumptive

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002321.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002321.pdf (cache conflation/tierc-t2/cache/87002321-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: dormer/porch/vestibule/cupola/viewpoint)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 4, 'footprintFit': 3} mean 3.5. Footprint-fit >=2.5 required to publish.

### Gaps
- L-plan ell filled in Overture square footprint; porch/trigable read approximated
- Greenhouse addition S (1987, under construction) not modeled
- Colours: blue roof from text, brick from photo/text

Result: finished models/montana/gallatin/models-by-gers/eb99ee1f-86e8-4e03-a1f1-6ac6f66e0eca.gltf bytes=65395 sha256=6980fd3a45b607f07d323a5eda0ab41b82dc4dacf98a1d6cb98ee0ef9c9a1566
