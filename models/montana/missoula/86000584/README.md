---
nrhp_ref: '86000584'
nrhp_refs_all:
- '86000584'
name: Camp Paxson Boy Scout Camp (24MO77)
state: montana
county: Missoula
county_slug: missoula
city: Lolo National Forest
address: Seeley Lake
gers_id: 87224841-f1df-4258-b8c3-e6e78b87ca04
status: finished
publishable: true
held_reason: null
lon: -113.51817683333334
lat: 47.18825557333333
eave_height_m: 3.1
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000584.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000584.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000584
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000584.py
model_file: models/montana/missoula/models-by-gers/87224841-f1df-4258-b8c3-e6e78b87ca04.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.51817683333334
  lat: 47.18825557333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/missoula-singles-churn/phase1.json
  footprint_wkb_hex: 0103000000010000000f000000b1091f0027615cc040ad58b219984740dfb595a828615cc01b13bde71b984740569e40d829615cc0d52478431a9847404447bc862a615cc0e070d52b1b984740ea40d6532b615cc0c9be750f1a9847401907f2472c615cc05d1cf0541b98474060cac0012d615cc0e15c68531a9847401fe16a532b615cc0ca3a771618984740a8f287b02b615cc041fb4795179847407f6209102a615cc0f54fcb6a15984740506b3fbe29615cc072570adc1598474009a8700429615cc05bd3bce3149847404b6f247527615cc012bf620d17984740e5304e3228615cc01101e20918984740b1091f0027615cc040ad58b219984740
  bbox:
  - -113.518372
  - 47.1881375
  - -113.5180054
  - 47.1883516
  index_anchor_offset_m: 122.03
---

# 86000584 — Camp Paxson Boy Scout Camp (24MO77)

Seeley Lake, Lolo National Forest, Missoula County, Montana.

Status **finished**. GERS `87224841-f1df-4258-b8c3-e6e78b87ca04`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000584.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Main lodge only; other 19 contributing log structures not modeled
- Irregular ML polygon under-traces nominal 76x60ft lodge; roof prism simplified
- Entry porch slab/posts removed by judge (floating); door panels remain

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86000584 Camp Paxson Boy Scout Camp (24MO77) — REVIEW (Missoula+singles churn B 2026-12-28)**

County: Missoula (missoula)  Match: matched GERS 87224841-f1df-4258-b8c3-e6e78b87ca04 assumptive=True tier B distanceM 111.2
Evidence: Nearest cabins 9230056f/a3e9c96c/01755b5f (5-22m, 38-73m2) rejected as main lodge: small sleeping cabins of the 20-building complex; Reassigned 87224841 (111.2m, 340.2m2 irregular, 27.7x23.7m bbox, ML h5.39): contains exact 4200 Boy Scout Road + Camp Paxson Preservation Project place inside; only lodge-scale footprint in envelope, vs main lodge 76x60ft (23.2x18.3m, 424m2 nominal; ML under-traces log walls/west addition); Complex = 20 log structures; main lodge (building No.1) only modeled, other 19 contributing not modeled

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000584.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000584.pdf (cache conflation/missoula-singles-churn/cache/86000584-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 bespoke sculpt from Section 7 + photos, rooted in Overture 2026-12-16.0 footprint
- render2 largest render-vs-photo discrepancy fixed (roof/orientation/porch/viewpoint per script comments)
- render3 same-agent critical judge pass fix applied; scores below

### Critical judge (same-agent second pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 3, 'openingsBays': 2.5, 'features': 3, 'materials': 3.5, 'footprintFit': 3} mean 3.0. Footprint-fit <2.5 => held demote.

### Gaps
- Main lodge only; other 19 contributing log structures not modeled
- Irregular ML polygon under-traces nominal 76x60ft lodge; roof prism simplified
- Entry porch slab/posts removed by judge (floating); door panels remain

Result: finished models/montana/missoula/models-by-gers/87224841-f1df-4258-b8c3-e6e78b87ca04.gltf bytes=64784 sha256=5d42390379f73186388c03bb92535e1951eddaafdc9e0e0e3e978551f6f9c1ca
