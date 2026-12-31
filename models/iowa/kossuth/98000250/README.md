---
nrhp_ref: '98000250'
name: Land and Loan Office Building
state: iowa
county: Kossuth
city: Algona
address: 123 W. State St.
gers_id: d6ce60a0-6a07-44cc-b9e8-419fbfbb2a84
overture_version: 1
status: finished
held_reason: null
lon: -94.23566693
lat: 43.0690622
eave_height_m: 6.7
total_height_m: 6.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000250.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000250.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000250
sculpt: sculpt.py
anchor:
  lon: -94.23566693
  lat: 43.0690622
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000c689af76148f57c079e51f22da884540fbf5f9de158f57c079e51f22da88454030968ede158f57c0527e52edd3884540c689af76148f57c0527e52edd3884540c689af76148f57c079e51f22da884540
  bbox: [-94.2357099, 43.0689675, -94.235624, 43.0691569]
publishable: true
footprint_problem: "none - CHECKED: identity verified Henry C. Adams Building = Land and Loan Office Building (Section 7); Overture name Henry Adams Building, footprint d6ce60a0-6a07-44cc-b9e8-419fbfbb2a84 7.0x20.9 m vs nomination 22x70 ft. No identity conflict."
quality:
  verdict: PASS
  mean: 3.80
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 4.0, materials_color: 3.5, footprint_fit: 4.0}
  footprint_problem: "none - CHECKED: identity verified Henry C. Adams Building = Land and Loan Office Building (Section 7); Overture name Henry Adams Building, footprint d6ce60a0-6a07-44cc-b9e8-419fbfbb2a84 7.0x20.9 m vs nomination 22x70 ft. No identity conflict."
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000250 - Land and Loan Office Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself
(final clean script = stage 3). Rounds `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (= candidate,
+materials/refinement). `render.png` via `pipeline/render_gltf_png.py`,
compared with nomination photos. No generic generator, no photo textures.
Status: **finished** (independent judge 2026-12-31, mean 3.80, PASS; see JUDGE.md). Index/county README are the coordinator's;
not touched here. Nomination PDFs cache-first from NPS npgallery
(sequential, no 429); Section 7 read, photos viewed as noted.

## Evidence
Section 7 + Photos PDF: Sullivan 1913, NW corner State/Moore, one story 22x22x70 ft, wire-cut brick, terra cotta plinth/cornice/medallions, checkerboard header cornice, parapet over sloping roof; south loggia 15x13.5 ft opening, green art-glass band, low walls/piers/urns; east nine openings, eight piers terra cotta capitals, continuous green sill, casements+art glass; W/N party walls. Mapillary not needed.

## Footprint / match
none - identity verified: Henry C. Adams Building = Land and Loan Office (Section 7); Overture name Henry Adams Building; footprint 7.0x20.9 m = 23x69 ft vs nomination 22x70 ft.

## Stages
1 block+parapet+shed roof; 2 east nine openings/piers/sill, south loggia/entry/art glass/urns; 3 checker cornice, terra cotta cornice/plinth, medallions.

## Gaps
Loggia modelled as recessed panel on facade plane, not true 6 ft depth; art glass restored colour assumed green opalescent per Section 7.

## Judge
Independent judge (did not sculpt) 2026-12-31: mean 3.80 (massing 4.0, openings 3.5, features 4.0, materials 3.5, footprint 4.0), verdict PASS, status finished. footprint_problem checked: none - CHECKED: identity verified Henry C. Adams Building = Land and Loan Office Building (Section 7); Overture name Henry Adams Building, footprint d6ce60a0-6a07-44cc-b9e8-419fbfbb2a84 7.0x20.9 m vs nomination 22x70 ft. No identity conflict. Full review in `JUDGE.md`.
