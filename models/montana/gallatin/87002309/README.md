---
nrhp_ref: '87002309'
nrhp_refs_all:
- '87002309'
name: Gallatin County High School
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 404 W. Main
gers_id: 54e62ea1-d303-422b-a54c-755b79a343b1
status: finished
publishable: true
held_reason: null
lon: -111.04278232258063
lat: 45.67874367419355
eave_height_m: 14.2
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002309
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Complex envelope: footprint 116x64m is whole four-section complex incl. SW gymnasium,
    which text says must be considered a single building; modeled as such. Section boundaries within polygon
    are interpretation (see gaps), not a footprint error per se.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87002309.py
model_file: models/montana/gallatin/models-by-gers/54e62ea1-d303-422b-a54c-755b79a343b1.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.04278232258063
  lat: 45.67874367419355
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 0103000000010000001f000000c85d8429cac25bc080dcd9b2d7d646403f575bb1bfc25bc020d4a0c3d7d6464027158db5bfc25bc037dcecb4dad6464028637c98bdc25bc08ada47b8dad6464040a54a94bdc25bc0bb229d26d8d64640befa78e8bbc25bc07a612129d8d64640befa78e8bbc25bc025b9b2fad9d6464018946934b9c25bc00d77e4fed9d6464000529b38b9c25bc04e603aaddbd64640e36c3a02b8c25bc078dfe7aedbd64640cc2a6c06b8c25bc016078662e1d64640f168e388b5c25bc06905e165e1d64640d926158db5c25bc032d2414de3d6464058ca32c4b1c25bc0440f2153e3d64640408864c8b1c25bc065e7c825e9d64640ea5dbc1fb7c25bc0292b3c1ee9d64640b4024356b7c25bc08214e1cbe9d64640a85489b2b7c25bc0c48da559ead646407e8d2441b8c25bc0355df4baead6464082ae7d01bdc25bc00bde46b9ead64640876bb587bdc25bc02fcece58ead646401cb5c2f4bdc25bc0bed06dd3e9d646408751103cbec25bc09b9e6637e9d646403e096ccec1c25bc089618731e9d64640554b3acac1c25bc086feae74e3d64640c80c54c6bfc25bc0d9fc0978e3d64640f790f0bdbfc25bc06c031ce7dbd6464078edd286c3c25bc05ac63ce1dbd6464078edd286c3c25bc00518963fdfd6464099d9e731cac25bc0765dae34dfd64640c85d8429cac25bc080dcd9b2d7d64640
  bbox:
  - -111.043591
  - 45.6784576
  - -111.0421
  - 45.6790384
  index_anchor_offset_m: 5.62
---

# 87002309 — Gallatin County High School

404 W. Main, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `54e62ea1-d303-422b-a54c-755b79a343b1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002309.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- composed of four main sections: the 1902 Romanesque/Classical Revival, original high school building with its large ca.1914 addition, and the attached 1937 Art Deco High School with its large gymnasium
- central projecting bay is two-and-one half stories high with a pedimented dormer with a fan light in the tympanium set in the center of the hipped roof
- Window openings are rectangular on the first floor, arched on the second, and square in the half-story
- Flanking wings with brick corner pilasters and pedimented roofs
- central arched entrance on the south facade. Stepped, small style light windows mark the ascension of the interior stairs
- projecting three-story center bay with curved two-story wings flanked by three bays of two stories to either side

## Footprint mismatch

Complex envelope: footprint 116x64m is whole four-section complex incl. SW gymnasium, which text says must be considered a single building; modeled as such. Section boundaries within polygon are interpretation (see gaps), not a footprint error per se.

## Gaps

- Internal boundaries between 1902/1914/1937/gym/connector sections interpreted from footprint notches; no plan in nomination.
- East flank bays of 1937 facade are absorbed by 1902 block in footprint; symmetry of 1937 front is therefore partial in model.
- Infilled window panels (1902/1914) modeled as dark glazing geometry, not panel-by-panel.
- Gymnasium roof form/material not described beyond poured concrete; flat slab assumed and labeled.
- Rear/south connector fenestration inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
