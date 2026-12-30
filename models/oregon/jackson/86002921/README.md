---
nrhp_ref: '86002921'
nrhp_refs_all:
- '86002921'
name: Jackson County Courthouse
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: S. Oakdale Ave. at Eighth St.
gers_id: 4ebff3d6-494b-4725-b8af-d1d9cd4c540a
status: finished
publishable: true
held_reason: null
lon: -122.87768596666666
lat: 42.323147871428574
eave_height_m: 12.6
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002921.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002921.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002921
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.4/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/jackson/models-by-gers/4ebff3d6-494b-4725-b8af-d1d9cd4c540a.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87768596666666
  lat: 42.323147871428574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000015000000ae6708c72cb85ec092ee42ce56294540d88d2dba2bb85ec03a0bd6935429454043ce56b92bb85ec03a0bd6935429454055c61a892bb85ec04cbe7e2d542945405d363ae727b85ec0261eabef572945407416ac2729b85ec0550ca1945a294540264b523e29b85ec00d18247d5a294540b5a3dd8d2ab85ec05376fa415d29454061495e422ab85ec0650ffe8f5d294540ea5a7b9f2ab85ec005ed1f555e294540d246bfc72ab85ec0f4812e2b5e294540010ddbbb2bb85ec081c0142f60294540d85f1b962bb85ec0d5ec81566029454072ae17f92bb85ec09944622761294540e954432c2cb85ec08dde5ff360294540c58f31772db85ec003c1d2af632945409b1084752db85ec02c4080b1632945403673edb02eb85ec08ab2124e662945402e03ce5232b85ec00351418f62294540ff14d8ad2fb85ec0d69ccdf45c294540ae6708c72cb85ec092ee42ce56294540
  bbox:
  - -122.8780715
  - 42.3228814
  - -122.8774355
  - 42.3234346
  index_anchor_offset_m: 5.69
---

# 86002921 — Jackson County Courthouse

S. Oakdale Ave. at Eighth St., Medford, Jackson County, Oregon.

Status **finished**. GERS `4ebff3d6-494b-4725-b8af-d1d9cd4c540a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Eagles/pilaster detail abstracted unlettered
- Colours from B&W photos + limestone text

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.4/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS 4ebff3d6-494b-4725-b8af-d1d9cd4c540a (all modelled GERS ['4ebff3d6-494b-4725-b8af-d1d9cd4c540a']) assumptive, old GERS 06dbf032-0e00-4e9e-939e-5da6d1de6d57
Rejection/reassignment/lobe evidence:
- REASSIGNED 4ebff3d6 named Jackson County Offices 1327m2 23.5x59.5m contains 10 S Oakdale vs text 22.9x60.0m
- Old 06dbf032 named courthouse 727m2 fragment rejected; 316f8c61 strip rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002921.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002921.pdf (cache conflation/oregon-jackson-marion/cache/86002921-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: 3st+basement/attic Art Deco limestone 197x75ft flat stepped roof fluted pilasters NE facade eagles

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=3.5 openingsBays=3.5 features=3 materials=3.5 footprintFit=3.5 mean=3.4. Footprint-fit >=2.5 required to publish.

### Gaps
- Eagles/pilaster detail abstracted unlettered
- Colours from B&W photos + limestone text

Result: finished models/oregon/jackson/models-by-gers/4ebff3d6-494b-4725-b8af-d1d9cd4c540a.gltf bytes=292100 sha256=5fdc8ef8993f0bd81998fa703c864a09cfaa149c48516dafbca8d12269afbb6f
