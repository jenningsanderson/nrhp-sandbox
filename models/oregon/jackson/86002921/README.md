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
  judge_summary: 'Review verdicts: Verdict: held | Verdict: held independentReviewNote: same-agent critical
    judge second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/86002921.py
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

Status **finished**. GERS `4ebff3d6-494b-4725-b8af-d1d9cd4c540a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002921.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Eagles/pilaster detail abstracted unlettered
- Colours from B&W photos + limestone text

## Judge / review summary

Review verdicts: Verdict: held | Verdict: held independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002921 — Jackson County Courthouse, Medford**

Verdict: held
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 3st+basement/attic Art Deco limestone courthouse 197x75ft,flat roof small parapet,stepped roofline,fluted pilasters,eagles,NE facade,photo facade
Model: eave 13.5 m, total 14.2 m; GERS 06dbf032-0e00-4e9e-939e-5da6d1de6d57; Overture footprint area 727 m2, queue height 7.748457431793213, floors None, match score 71.3. Bespoke script pipeline/manual/86002921.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: HELD footprint 38x34m/723m2 is fragment of 197x75ft (60x23m) building; modelled volume would misstate length/plan
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/86002921.py; models/oregon/by-gers/06dbf032-0e00-4e9e-939e-5da6d1de6d57/model.gltf; models/oregon/by-gers/06dbf032-0e00-4e9e-939e-5da6d1de6d57/metadata.json; render1; render2; 86002921-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed (footprint fragment of 197x75ft main volume+annex); fluted-pilaster cornice band and stepped parapet crests added per NE photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD footprint 38x34m/723m2 is fragment of 197x75ft (60x23m) building; modelled volume would misstate length/plan
