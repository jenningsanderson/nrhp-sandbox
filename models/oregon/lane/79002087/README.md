---
nrhp_ref: '79002087'
nrhp_refs_all:
- '79002087'
name: Oregon Electric Railway Passenger Station
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 27 E. 5th St.
gers_id: 60701f1f-35ca-458b-bad1-4e372eb62723
status: finished
publishable: true
held_reason: null
lon: -123.09217755806452
lat: 44.054652935483865
eave_height_m: 5.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002087
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: footprint 56.4x32.9m vs station 140x36ft (42.7x11.0m)
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.5/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/lane/models-by-gers/60701f1f-35ca-458b-bad1-4e372eb62723.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09217755806452
  lat: 44.054652935483865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000001f0000007bc102f3ebc55ec0588748f2010746403a0087f5ebc55ec0bbdbab45fa0646400624ab6ce9c55ec0925cfe43fa064640d083166de9c55ec0c28476f3f9064640b44b659be5c55ec00346f2f0f9064640b44b659be5c55ec01be4e434fa064640d36de415e3c55ec0f1643733fa064640744ea214e3c55ec08aef7a1ffd0646409cf28d8de5c55ec0b46e2821fd0646409cf28d8de5c55ec0ef86d970fd064640ae15c847e6c55ec08446b071fd064640ae15c847e6c55ec07ef9090cfe0646402baad95ee6c55ec07ef9090cfe0646402baad95ee6c55ec01f4df564fe0646402b966c86e5c55ec01f4df564fe0646402b966c86e5c55ec02b71789cfd064640df32a7cbe2c55ec001f2ca9afd06464015d33bcbe2c55ec02552e45afe064640b0b1a60de2c55ec02552e45afe064640b0b1a60de2c55ec0cb62073aff064640d4b837bfe1c55ec0cb62073aff0646403ff960bee1c55ec0525447d8010746401b09d91ee2c55ec0525447d8010746408649021ee2c55ec0a5a88eb00307464072c9cc60e7c55ec0f8a6e9b3030746403c293861e7c55ec0b72d2526030746401b576d48edc55ec00a2c802903074640e6b6d848edc55ec0c32396390207464066d6f786e7c55ec0db6564350207464066d6f786e7c55ec00589edee010746407bc102f3ebc55ec0588748f201074640
  bbox:
  - -123.0926077
  - 44.0545026
  - -123.0919033
  - 44.0548005
  index_anchor_offset_m: 4.63
---

# 79002087 — Oregon Electric Railway Passenger Station

27 E. 5th St., Eugene, Lane County, Oregon.

Status **finished**. GERS `60701f1f-35ca-458b-bad1-4e372eb62723`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

footprint 56.4x32.9m vs station 140x36ft (42.7x11.0m)

## Gaps

- North complex not modelled; shared polygon split needed

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.5/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

County: Lane | 27 E. 5th St., Eugene
Match: GERS 60701f1f-35ca-458b-bad1-4e372eb62723 (previous 60701f1f-35ca-458b-bad1-4e372eb62723) distanceM 1.1 areaM2 1442.4 56.4x33.1m latest Overture 2026-12-16.0 +1km envelope
Rejection/reassignment/lobe: Current 60701f1f contains exact 27 E 5th Ave + Oregon Electric Station place; south strip 43.3x10.7m delineated station (text 140ft total) vs north adjacent complex rejected merged mass Eugene Depot/Amtrak named rejected other station

Evidence: Oregon Electric Station central 58x36ft 3 arches wings 41x30ft marquee balustrade hip roofs brick Georgian Revival
Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002087.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002087.pdf (cache conflation/oregon-clackamas-lane-yamhill/cache/79002087-*.pdf, text read, photos viewed; embedded-photo label where applicable)

### Iterations
- render1 bespoke re-sculpt from text/photos rooted in latest footprint/delineated lobe
- render2 same-agent critical judge fix (see script JUDGE r1 comment)

### Critical judge (same-agent, depth 2/2 — NOT independent review)
Scores /5 massingRoof/openingsBays/features/materials/footprintFit: (3.5, 3.5, 3.5, 3.5, 3.5) mean 3.5. Footprint-fit >=2.5 required to publish.

### Gaps
- North complex not modelled; shared polygon split needed

Result: finished models/oregon/lane/models-by-gers/60701f1f-35ca-458b-bad1-4e372eb62723.gltf bytes=63330 sha256=d57c859bc7abba9faa4786d57341194ab629f5b37f535cc340c9002c99991f9e
