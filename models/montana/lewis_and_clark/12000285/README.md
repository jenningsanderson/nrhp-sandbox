---
nrhp_ref: '12000285'
name: Unemployment Compensation Commission Building
state: montana
county: Lewis and Clark
city: Helena
address: 1315 Lockey Ave.
gers_id: a13e1528-10d5-4d05-9ab1-c73e9154f919
status: finished
publishable: true
held_reason: null
lon: -112.01721409285713
lat: 46.58466535
eave_height_m: 11.88
total_height_m: 20.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000285.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000285.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000285
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.01721409285713
  lat: 46.58466535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000e00000087e0b88c1b015cc073fad577d94a4740d3d050ed1d015cc09d798379d94a4740bb8e82f11d015cc05e74c300d34a47407ab9991b1d015cc0cab4ecffd24a47407ab9991b1d015cc0002a0b15d24a4740338001ce1c015cc095e9e115d24a47406a1261681a015cc06565451ed24a4740fed137691a015cc0cf6bec12d54a4740145b41d312015cc04ce9f417d54a4740a91a18d412015cc06ee7b11cd74a4740021e62cd12015cc0317bd976da4a47409ff7109e1a015cc0d8778f7dda4a47409ff7109e1a015cc0de3aff76d94a474087e0b88c1b015cc073fad577d94a4740
  bbox:
  - -112.0174526
  - 46.5845362
  - -112.0167726
  - 46.5847928
  index_anchor_offset_m: 7.76
---

# 12000285 Unemployment Compensation Commission Building — sculpting candidate

1315 Lockey Ave., Helena (Walt Sullivan Building). Candidate only; index untouched.
TEXT-ONLY: no Photos PDF in cache; bay counts/colours/proportions inferred from
Section 7 narrative + footprint. Provisional/low-confidence match (name agrees).

## Evidence (index.yaml + old docstring)
- "five-story L-shaped" building, originally rectangular, 1974 west wing;
  "corrugated aluminum panels, and corrugated aluminum vertical louvers";
  "concrete foundation and a flat, built-up roof".
- "heavy cornice projects above the original curtain wall building";
  "vertical tower... anchors the east end", rises ~one story above; continuous vertical
  ribbon of fixed lights near northern edge of tower east face; name lettering on tower
  north wall (blank panel modeled, lettering omitted).
- North ground central recessed; "vertical corrugated aluminum panels separate the
  three bays of ribbon windows on each floor"; "wide, solid aggregate band... separates
  each floor"; south louvers cover each floor of curtain wall; west 3 long bays +
  short bay, wide pilaster, covered SW entry projecting beyond footprint.

## Materials
Aggregate/concrete ashlar-textured wall, light aluminium trim/cornice/fins, dark
blue-grey curtain-wall glass accent, grey flat roof.

## Anchor / footprint
GERS a13e1528-10d5-4d05-9ab1-c73e9154f919, anchor (-112.0172141, 46.5846654) verified.
Axis-aligned L footprint 52.0x28.4 m x[-18.25,33.78] y[-14.28,14.09] matches text L.
Tower built slightly proud east (x to 34.6) and covered entry proud south, per text.
Heights: cornice 17.9 (5 stories), tower 20.6 (+~1 story); Overture ML 11.88 rejected
vs 5-story text, flagged. Grade slope (west/south reveal) not modeled; flat datum.

## Stages / improvements
1. Massing: east block, west wing, south projection, tower, cornice.
2. Openings: ribbon windows, spandrel bands, south glass, entries, tower ribbon/panel.
3. Refinement: corrugated fins, south louver fins, west pilaster, coping, entry canopy.

## Gaps
Text-only inference throughout; louver zigzag simplified to vertical fins; exact entry
locations inferred; OCR of Section 7 partly garbled in cache per index.

## Judge reviews

# JUDGE - 12000285 Unemployment Compensation Commission Building (tranche C)

Independent blind critical judge; sculptor 91207d39-e19f-4f52-9340-e82ad4bf1228.
Rubric (scored from nomination text/photos + renders + footprint/anchor registry
BEFORE reading sculptor README claims; z-buffer re-render used because the
painter-sorted iteration-3.png occludes windows/storefronts that exist in geometry):
Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5.
Pass bar: footprint >=3, no category <3, mean >=3.5.
No overwrite: models-by-gers/ and county index.yaml untouched; sculpt.py and
candidate.gltf untouched. Judge additions only: JUDGE.md, iteration-4-judge.png,
and where noted judge_stage4.py + candidate-judge.gltf.

## Blind scores (stage 3)
Footprint 4 | Massing 3.5 | Openings 4 | Detail 3.5 | Mean 3.750
L-plan 5-story, flat roof/heavy cornice, ribbon windows, south louvers, tower ribbon read in z-buffer (painter render garbled louvers). Tower mass/cornice projection weak.

## Sculptor-claim check (after blind scoring)
Text-only/provisional labels correct; height 17.9/20.6 vs ML 11.88 flagged and justified by 5-story text. Grade slope not modeled.

## Stage-4 largest fix
No geometry fix; z-buffer verification render. Largest residual: east tower prominence.

## Final verdict
Final scores F/M/O/D: 4 / 3.5 / 4 / 3.5 = 3.75
**PASS**
