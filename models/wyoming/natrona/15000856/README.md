---
nrhp_ref: '15000856'
name: Turner--Cottman Building
state: wyoming
county: Natrona
city: Casper
address: 120-130 W. 2nd St.
gers_id: 84539ff3-411f-415c-acbe-a443b3b3dfba
status: finished
footprint_problem: none
lon: -106.3258928125
lat: 42.8489516
eave_height_m: 9.2
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000856.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000856.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000856
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.3258928125
  lat: 42.8489516
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000090000005b142cc4d9945ac0a7fd20dcae6c45407632384ade945ac02fb319f1ae6c4540a0c8ee5dde945ac0e1d80ea1a56c454055545804da945ac0ede2ec8ca56c4540ba7889fbd9945ac0b5615e91a96c454078c8de9cdb945ac0f11deb98a96c4540c5aa4198db945ac0d88d2dbaab6c45400211e2cad9945ac00712cab1ab6c45405b142cc4d9945ac0a7fd20dcae6c4540
  bbox:
  - -106.3260722
  - 42.8488022
  - -106.3257914
  - 42.8490888
publishable: true
held_reason: null
---

# 15000856 - Turner--Cottman Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement); candidate = stage 3, hash-verified.
Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE view) and compared with
the nomination photos. No generic generator, no photo textures, no
Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's;
not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (Section 7 read; photos viewed)

Text+Photos fetched sequentially (paced) to the shared Wyoming NPS cache
2026-12-30. Photos PDF is a 1-page placeholder; the colour photos embedded
in the Text PDF (south facade, canopy, south-east, north rear, facade
detail, interiors) were viewed. Section 7: 1924 by Leon Goodrich, two
storeys + full basement (designed for eight), about 100 ft N-S x 75 ft
E-W, C-shaped second floor (~5,800 sq ft) around a lower central courtyard
roof (~875 sq ft, two original skylights), facade south on Second St.
South: two storefronts with off-centre recessed entries flanking a central
entry bay (double doors, sidelights, transoms) under the original lighted
copper canopy with T.C. initials; terra-cotta floral tile outlining the
openings, scalloped/egg-and-dart terra-cotta cornice serving as
second-floor sill, tan brick above with replacement casement/awning units,
no decorative top cornice, flat PVC roof. West: red brick + exposed
concrete grid, ghost sign for Stockman's Supply, openings only in a small
central inset (3/3 metal double-hung). East abuts a one-storey neighbour;
upper red brick/concrete grid, deeply inset courtyard with eleven 3/3
windows. North rear: concrete grid in four bays, upper 3/3 each, three
bays with centred arched entry flanked by six-pane windows and two
mezzanine nine-pane windows, eastern bay with arched entry + plank-covered
loading arch.

## Match decision / footprintProblem

Top candidate accepted: point-in-footprint, Overture name exactly
'Turner-Cottman Building', score 115.0, 635.6 m2, bbox 22.9 x 31.7 m
(75 x 104 ft vs documented 75 x 100 ft), east courtyard notch matching the
C-plan. footprintProblem: **none** (single value). Anchor is the footprint
ring vertex-mean and falls in the courtyard void: unverified.

## Stages

1. Massing: C-plan decomposed on the Overture outline (west strip +
   south-east/north-east arms), flat roofs with plain parapets, lower
   courtyard roof with two skylights, central copper canopy.
2. Openings/features: south storefront glass + reinstated transoms,
   recessed entries, central doors, six second-floor casement units; west
   inset 3/3 windows; east upper windows; north four-bay arched entries,
   mezzanine windows, planked loading arch; eleven courtyard windows.
3. Materials/refinement: terra-cotta cornice-sill + tile piers, canopy
   fascia/tie rods, exposed concrete grid west/north, ghost-sign band
   (lettering not modelled), storefront bulkheads. Candidate = stage 3.

## Palette / heights

Tan brick walls (brick texture), dark glass, terra-cotta-cream trim,
grey-brown flat roof/canopy. Parapet 9.2 m from photo proportion against
the 75 ft facade (no Overture height); courtyard roof 4.6 m, canopy 3.6 m.

## Gaps

- West inset is not in the Overture outline; its windows sit on the west
  wall plane.
- T.C. canopy initials and ghost-sign lettering not modelled as text.
- Render triangulation shards in storefront glass are painter-sort
  artefacts of the flat renderer, not geometry; openings are regular
  rectangles in the model.

## Judge reviews

# Judge — 15000856 Turner-Cottman Building (stage 3)

Independent judge, did not sculpt. Evidence: README (Section 7 + colour
photos embedded in nomination Text PDF: south facade, canopy, south-east,
north rear, facade detail), sculpt.py, render.png (SE view). No Overpass.

Identity: CORRECT — single Overture footprint, exact name
'Turner-Cottman Building', GERS 84539ff3-411f-415c-acbe-a443b3b3dfba,
point-in-footprint at 120-130 W. 2nd St., Casper; east courtyard notch
matches documented C-plan. Anchor ring vertex-mean in courtyard void,
unverified.

footprintProblem: none

Verified candidate.gltf byte-identical to rounds/stage-3.gltf
(sha256 1eadcc7f1195d1ddb71339ccd71518e1750ce075beb6383884ef7f65d6b56fe9).

| Category | Score /5 |
|---|---:|
| Massing | 4.0 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.0 |
| Footprint | 4.5 |
| **Mean** | **3.7** |

Verdict: PASS

Pass-bar: mean 3.7 >= 3.5, no category < 3, footprint 4.5 >= 3 — met.

## Largest discrepancy

Material differentiation is washed out in render: tan south brick,
red-brick/concrete-grid west/north/east elevations, terra-cotta tile and
copper canopy all read as one grey-tan mass with cream trim, so the
facade-vs-rear contrast that identifies the building is lost at map
scale. Secondary: west central inset flattened onto west wall plane
(not in outline); T.C. canopy initials and ghost-sign lettering absent;
storefront glass divisions coarse, canopy thin/small against photo.

## Fixes (optional, not pass-blocking)

1. Separate wall tones: warmer tan south, redder west/north/east,
   copper-brown canopy, stronger terra-cotta cornice-sill/piers.
2. Recess west inset windows / suggest inset reveal on west wall.
3. Enlarge canopy fascia legibility; add T.C./ghost-sign as raised
   ticks if lettering remains unmodelled.

Regression/detail check: stage 3 adds terra-cotta bands/piers, canopy
fascia/tie rods, concrete grid, ghost-sign band, bulkheads over stage 2
— no silhouette regression, no invented ornament; regular storefront/
casement/3/3 rhythms match evidence, plain parapet (no top cornice)
and lower courtyard roof with two skylights correct in kind.
