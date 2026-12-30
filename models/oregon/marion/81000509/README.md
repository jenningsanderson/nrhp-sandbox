---
nrhp_ref: '81000509'
nrhp_refs_all:
- '81000509'
name: Minto, John and Douglas, Houses
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 841, 835 and 821 Saginaw St., S.
gers_id: 4be71a67-b3c1-4545-93d3-ba33db0fbe83
status: finished
publishable: true
held_reason: null
lon: -123.04565301176471
lat: 44.93314721764706
eave_height_m: 6.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000509.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000509.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000509
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.5/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/marion/models-by-gers/4be71a67-b3c1-4545-93d3-ba33db0fbe83.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04565301176471
  lat: 44.93314721764706
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000011000000116d6c1bebc25ec0f629c764717746403ad5100bebc25ec00cc28135737746404c9c267debc25ec0487e0e3d73774640a59f7076ebc25ec0c5e171f673774640932e47d9ecc25ec0cb14731074774640392bfddfecc25ec04eb10f5773774640da67df26edc25ec0cb2e185c7377464087808d35edc25ec07e3be4c1717746401b857f6cedc25ec067f915c6717746400976b28aedc25ec0c7dfac776e774640404a9121ecc25ec0c2acab5d6e7746404c6b781fecc25ec0334ee89a6e77464040362449ebc25ec02716f88a6e774640ff5d9f39ebc25ec0d23f77387077464070308ad4eac25ec09783ea3070774640e175a2c9eac25ec0e4ece75e71774640116d6c1bebc25ec0f629c76471774640
  bbox:
  - -123.0457484
  - 44.9330556
  - -123.0455803
  - 44.9332295
  index_anchor_offset_m: 1.57
---

# 81000509 — Minto, John and Douglas, Houses

841, 835 and 821 Saginaw St., S., Salem, Marion County, Oregon.

Status **finished**. GERS `4be71a67-b3c1-4545-93d3-ba33db0fbe83`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Per-house detailing simplified

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.5/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS 4be71a67-b3c1-4545-93d3-ba33db0fbe83 (all modelled GERS ['4be71a67-b3c1-4545-93d3-ba33db0fbe83', 'da5b30ee-641c-4137-8c69-366febb53b98', '868f89dc-b823-4168-bba6-66ad6c708332']) assumptive, old GERS 4be71a67-b3c1-4545-93d3-ba33db0fbe83
Rejection/reassignment/lobe evidence:
- ENSEMBLE old 4be71a67=821 + da5b30ee=835 + 868f89dc=841 exact Saginaw addresses
- 830 Saginaw opposite rejected; GERS=821, other GERS in metadata

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000509.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000509.pdf (cache conflation/oregon-jackson-marion/cache/81000509-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: Ensemble 841 John Minto L-plan gable porch, 835 Colonial Bungalow hip, 821 Douglas house

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=3.5 openingsBays=3.5 features=3.5 materials=3.5 footprintFit=3.5 mean=3.5. Footprint-fit >=2.5 required to publish.

### Gaps
- Per-house detailing simplified

Result: finished models/oregon/marion/models-by-gers/4be71a67-b3c1-4545-93d3-ba33db0fbe83.gltf bytes=98461 sha256=91b82d7049b234cfc3cb410f4c7486f9ebae99b8c841f8404f874aa173e9e6c2
