---
nrhp_ref: '85003210'
name: Woods Landing Dance Hall
state: wyoming
county: Albany
city: Woods Landing
address: 2731 WY 230
gers_id: db202c27-9609-4046-9928-d4784f4bbe73
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.01269876
lat: 41.11043661
eave_height_m: 3.5
total_height_m: 6.4
footprintProblem: wrong-shape
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003210
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.01269876
  lat: 41.11043661
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000b000000c55cad6ed0805ac0cae1934e248e44403b42bc64d2805ac0a667d542248e4440ac87d459d2805ac0de167662208e444013faf433d0805ac02b10e26f208e44408a5b0531d0805ac04f1a0f5b1f8e444049d16f04ce805ac09d137b681f8e444097cadb11ce805ac07c163a65248e444007978e39cf805ac0d619845e248e444090357e3ccf805ac0ab0a687d258e4440185b0872d0805ac0704edb75258e4440c55cad6ed0805ac0cae1934e248e4440
  bbox:
  - -106.0128414
  - 41.1103319
  - -106.0125743
  - 41.1105191
publishable: false
---

# 85003210 - Woods Landing Dance Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round =
candidate, byte-identical verified). Renders are orthographic z-buffer views
matching the nomination photos (`render.png` NW cf. Photo 1, `render-se.png`
SE rear cf. Photo 2), compared with the photos. No generic generator, no
photo textures, no Overpass. Index/county README are the coordinator's; not
touched here. Status: **HELD** (stage-3 judge mean 3.00), stage-5 fix round
**pending-rejudge**. Nomination Text+Photos PDFs fetched cache-first
sequentially with pauses from NPS pdfhost (200, no 429), Section 7 read,
photos viewed; Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: 1932 hand-hewn log hall 40x67.5 ft, tongue-and-groove logs no chinking; clipped-gable shingle roof, shed extension over front porch; clipped gablet over entry on log columns, porch columns + simple log balustrade, porch covers 3/4 of front, massive wooden door off-centre; large double-hung 6/6 windows, smaller six-light at opposite end, double bays front, irregular elsewhere, log-trimmed plain surrounds, fitted-plank doors; stone/cement foundation; large stone fireplace west wall. Kitchen rear 12x34.5 ft added two years later, cinder-block storage 8x8 ft later, neither visible from front.
- Photos viewed: front/north exterior (porch east 2/3, entry gablet, stone chimney west end, CAFE sign not modelled), rear exterior (kitchen/storage, raised storage box), interiors (log trusses/stage, not modelled).

## Match decision

Top candidate `db202c27` accepted: exact Overture name 'Woods Landing Dance Hall', 356.7 m2, 3.0 m from NRHP point, score 62.0. Footprint problem (wrong-shape): single outline merges hall+porch/entry protrusion+kitchen/storage as one solid; hall front wall set back for porch strip and entry porch modelled in north protrusion, kitchen/storage in south-east protrusion, per text dimensions/photos. Anchor unverified.

## Stages

1. Massing: log hall, clipped-gable roof (hip inset), rear kitchen+storage shed roofs, porch deck/shed roof, entry gablet in protrusion, west stone chimney.
2. Openings/features: off-centre massive door, front double bays, smaller west six-light, irregular south windows/door, end windows, kitchen openings, log porch columns/balustrades/steps.
3. Materials/refinement: wood texture, stone foundation, hand-hewn log course bands, log door head.
5. Judge fix round (below). Candidate = stage 5, pending-rejudge.

## Palette / heights

Brown log walls, dark shingle roof, muted stone/block kitchen and chimney, wood-clad raised storage, stone foundation. Eave 3.5 m, ridge 6.4 m, chimney 7.0 m, entry gablet 4.55 m (photo/text-proportioned).

## Gaps

- Clipped gable approximated by hip inset; entry porch now shallower than the merged footprint protrusion (judge-directed), so the protrusion outline is not fully filled.
- CAFE signage, interior stage/trusses/dance floor not modelled.

## Stage 5 — fix round (2026-12-30, pending-rejudge)

Stage-3 judge (JUDGE.md, unedited): mean 3.00 HELD (3.5/2.5/3.0/3.0/3.0);
largest discrepancy the documented front elevation not legible. Fixes
implemented by hand in `sculpt.py`, largest first: (1) openings rebuilt as
clean rectangles tiled from panes and mullions with no overlapping backing
fans (the stage-3 pinched triangles): large 6/6 double-hung double bays on
the front, smaller six-light at the west end, irregular south windows, and a
readable off-centre massive plank door (dark fitted-plank leaf, log surround
and head); wall panelization fined to 0.75 m so openings stay legible in
painter renders too. (2) Front porch strengthened to the documented
3/4-width deck on log columns with simple log balustrade (opening at the
entry), clipped entry gablet centred on the door, entry porch shallower than
the merged-footprint protrusion within the outline. (3) West chimney made
massive stone (1.8 m stepped base, stone-toned, capped, 7.0 m) and the rear
segmented: muted block-tone kitchen with eave band and corner strip vs
raised wood-clad storage box on posts, so the rear no longer reads as one
pale block. Embedded FOOTPRINTS and the footprint-ring vertex-mean anchor
unchanged; wall texture still carries the log colour. Candidate =
`rounds/stage-5.gltf` (byte-identical), stages 1-3 retained. Status
**pending-rejudge**; verdict remains HELD until re-judged.

## Judge reviews

# Independent Judge — 85003210 Woods Landing Dance Hall, stage 3

Independent judge; did not sculpt. Evidence: README Section 7 summary
(nomination Text/Photos PDFs linked there), `render.png` viewed enlarged.
Candidate verified byte-identical to `rounds/stage-3.gltf`
(sha256 f347b02aac6df6017f239cd781efe60ec5fe95b3394b705a2a6d31f2f9acddd3).
No Overpass used. Ship-everything: verdict records quality, not withholding.

Identity: confirmed — long log hall under a broad clipped-gable roof, west
stone chimney, rear kitchen/storage, front porch with entry gablet on log
columns match the nomination. Single allowed footprintProblem: single
outline merging hall, north porch/entry protrusion and south-east
kitchen/storage; internal breaks from nomination dimensions/photos. No
second footprint problem counted.

| Category | Score /5 | Basis |
|---|---:|---|
| Massing | 3.5 | Hall, clipped-gable roof, rear kitchen/storage and entry gablet present; roof plane dominates and porch/entry reads only at the far edge of the render. |
| Openings | 2.5 | Windows/doors render as pinched black triangles; large 6/6 double-hung bays, smaller six-light end window and off-centre massive door are not legible as such. |
| Features | 3.0 | Porch columns/balustrade, entry gablet and chimney present, but chimney is a tall pale shaft rather than a massive stone fireplace chimney, and the 3/4-width front porch is barely readable. |
| Materials | 3.0 | Brown log walls with course bands and dark shingle roof are right; pale kitchen/storage block dominates the rear elevation and reads as cinder-block throughout, flattening the log character. |
| Footprint | 3.0 | Modelled inside merged outline with hall front set back for porch; admitted porch/entry depth is deeper than photographed, so fit is approximate. |
| **Mean** | **3.00** | |

**Verdict: HELD** — bar is mean >= 3.5, no category < 3, footprint >= 3.
Mean 3.00 < 3.5 and Openings 2.5 < 3 (footprint = 3 passes).

## Largest remaining discrepancy

The defining front elevation — porch covering 3/4 of the front on log
columns with balustrade, clipped entry gablet, off-centre massive door and
double 6/6 window bays — is not legible in the model render, while the
pale rear kitchen/storage block and pinched triangular openings dominate.
The building reads as a generic log hall with an annex rather than the
documented dance hall front.

Fixes for next round:
1. Rebuild openings as clean rectangles: large 6/6 double-hung bays on the
   front, smaller six-light at the opposite end, irregular south windows,
   and a readable off-centre massive plank door.
2. Strengthen the front porch: full 3/4-width deck, log columns, simple
   log balustrade and clipped entry gablet at documented proportions,
   shallower than the merged-footprint protrusion if needed within outline.
3. Make the west chimney massive stone (wider, stone-toned, less tall and
   pale) and tone down/segment the kitchen vs cinder-block storage so the
   rear does not read as one pale block.

## Re-judge (stage 5)

Independent re-judge; did not sculpt. Evidence read/seen: nomination
Section 7 in the NPS Text PDF (fetched paced, HTTP 200, no 429) and
nomination photos viewed (front: log hall, rubble-stone west chimney,
porch over the eastern front on log columns with balustrade, open
clipped entry gablet in the roof slope, double window bays; rear:
cinder-block kitchen with prominent raised wood storage box on posts;
interior not modelled); README stage-5 notes; `render.png` (NW) and
`render-se.png` (SE rear) viewed. Candidate verified byte-identical to
`rounds/stage-5.gltf`
(sha256 a17128850b83aa69d65520a12ca6ce129821ddead30b79a07e0b3d0eb266d9a5).
No Overpass used. Ship-everything: verdict records quality, not withholding.

Identity: confirmed — long hand-hewn log hall under a broad clipped-gable
roof, west stone chimney, front porch with entry gablet on log columns
and rear kitchen/storage match the nomination.
Single allowed footprintProblem: `wrong-shape` — single outline merging
hall, north porch/entry protrusion and south-east kitchen/storage;
internal breaks from nomination dimensions/photos, entry porch shallower
than the protrusion. No second footprint problem counted.

| Category | Score /5 | Basis |
|---|---:|---|
| Massing | 3.5 | Hall, clipped-gable roof, rear kitchen/storage and porch present; roof plane is steep and dominates, and the entry gablet sits as a solid triangle rather than the photographed open clipped gablet in the roof slope. |
| Openings | 3.5 | Clean rectangular 6/6 double-hung double bays, smaller west six-light window and irregular rear windows now legible; the off-centre massive plank door is a plain brown panel that blends into the log wall, with plank/log surround barely readable. |
| Features | 3.5 | 3/4-width porch deck, log columns and balustrade with entry opening now read, and the west chimney is massive; chimney is smooth stepped grey blocks, not rubble stone, and the raised rear storage box is mostly hidden under the eave in the SE view. |
| Materials | 3.0 | Brown log walls with course bands and dark shingle roof are right; the smooth grey kitchen block still dominates the rear elevation and the chimney/storage lack stone/wood-clad texture, flattening the log character. |
| Footprint | 3.0 | Modelled inside the merged outline with hall front set back for the porch; porch shallower than the protrusion, so fit remains approximate. |
| **Mean** | **3.30** | |

**Verdict: HELD** — bar is mean >= 3.5, no category < 3, footprint >= 3;
no category below 3 and footprint = 3, but mean 3.30 < 3.5.
Ship-everything: held records quality, not withholding.

Largest remaining discrepancy: the rear elevation — the photographed
raised wood storage box on posts is a prominent rear element beside the
cinder-block kitchen, but in the model it is a small brown box largely
hidden under the roof eave, leaving one smooth grey kitchen block to
dominate; the solid, misplaced entry gablet and smooth block chimney
are the secondary tells on the front.

Regression vs stage 3: none. Stage-3 mean 3.00 HELD
(3.5/2.5/3.0/3.0/3.0) → stage-5 mean 3.30 HELD (3.5/3.5/3.5/3.0/3.0):
pinched triangular openings are clean gridded rectangles, the porch/
balustrade and massive chimney now read; massing, materials and
footprint unchanged, and the rear segmentation fix does not yet read
in the SE render.
