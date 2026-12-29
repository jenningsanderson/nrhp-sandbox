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
lon: -111.042718
lat: 45.6787206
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
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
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
