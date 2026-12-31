---
nrhp_ref: 05000926
name: Masonic Temple
state: wyoming
county: Natrona
city: Casper
address: 105 N. Center St.
gers_id: dba893fe-de3a-42bc-b94e-9622b4968af8
status: finished
held_reason: null
footprint_problem: too-small
footprint_evidence: top candidate is Overture-named 'Masonic Temple' (name-sim 1.00,
  point-in-footprint), rectangle 33.0x18.7 m against documented 103x63 ft (31.4x19.2
  m) main block at the NE corner of N. Center/E. First; the one-story east basement
  entrance addition and steel fire escape documented in Section 7 fall outside this
  rectangle and are modelled protruding east of it
lon: -106.3248313
lat: 42.8502644
eave_height_m: 15.2
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000926.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000926.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000926
sculpt: sculpt.py
anchor:
  lon: -106.3248313
  lat: 42.8502644
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 0103000000010000000500000059b1aec0c6945ac09ddbdf34d86c4540deaaeb50cd945ac05c1a6437d86c4540736ac251cd945ac05f189fb8d26c4540ee7085c1c6945ac0a0d91ab6d26c454059b1aec0c6945ac09ddbdf34d86c4540
  bbox:
  - -106.3250317
  - 42.8501804
  - -106.3246309
  - 42.8503484
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000926 - Masonic Temple

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SW view) and visually compared with the nomination SW-corner and west-facade photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 continuation read, photos viewed (SW corner, west facade head-on, east rear with fire escape and chimney, historic post-1914 view). 1914 brick masonry temple with raised basement, documented rectangular 63 ft N-S x 103 ft E-W on a poured concrete foundation, reading three-and-one-half/four stories outside (two main floors plus mezzanine/balcony inside), at the northeast corner of North Center and East First Streets, north side a windowless party wall covered since 1923 by the Townsend Hotel. West facade: three vertical bays of lighter tan brick inset by stepped courses between darker brick piers/frame; arched center entrance with segmented rusticated stone arch, engraved keystone, fanlight and paired two-panel door; paired narrow 1/1 double-hung basement windows; north/south bays paired 1/1 double-hung windows in the first three rows and paired single-pane fixed windows in the fourth, center bay single windows in rows 2-3 and a single pane at top, stone lintels and sills throughout; elongated suspended sign of seven white panels with Masonic symbols above the entrance; tan/charcoal-mottled foundation brick below a rough ashlar water table; light-brick cornice with centered sandstone "MASONIC TEMPLE" tablet, crenelated brick parapet capped with stone, roof sloping gently east, rectangular brick chimney at the southeast corner, 1914 cornerstone at the SE corner above the water table. South side repeats the facade pattern with seven bays of single 1/1 windows from basement through top story. East rear plain red brick: one-story flat-roofed cement-block basement entrance addition with two twelve-light windows and a metal fire door at its north end, steel fire escape to first- and second-floor fire doors, sparse double-hung windows (one large second-story, two short upper).

## Match decision / footprintProblem evidence

Top candidate dba893fe-de3a-42bc-b94e-9622b4968af8 v1 accepted: Overture-named "Masonic Temple" (name-sim 1.00, point-in-footprint, score 115), rectangle 33.0x18.7 m against the documented 103x63 ft (31.4x19.2 m) main block, west facade on N. Center, south side on E. First, north edge shared with the Townsend Justice Center/Hotel footprint to the north (rejected candidate ddd596ca). The documented east basement addition and fire escape fall outside the named rectangle, so footprintProblem: `too-small` (single value); both are modelled protruding east of the footprint and flagged here rather than silently absorbed. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: main rectangle prism, gently east-sloping roof behind parapet, one-story east cement-block addition. 2 Openings/features: west three-bay paired/single window rows over paired basement windows, arched center entrance, seven-bay south window rows basement-to-top, east sparse windows and fire doors, addition twelve-light windows and north-end fire door, steel fire-escape landings/stair runs, SE chimney, seven-panel suspended sign. 3 Materials: darker west/south piers, mottled foundation band, ashlar water table, light cornice with unlettered tablet, crenelated parapet with stone caps on west/south/east, stone lintel/sill ticks, SE cornerstone block. Render (SW) viewed: three-bay west facade with arched entry and sign, seven-bay south side, raised basement and crenellation read against the nomination photos; darker piers/foundation use the roof-tone material and read stronger than in the photos.

## Palette / heights

Lighter tan brick bays, darker brick piers/frame and foundation, pale stone water table/cornice/caps, dark sash, brown-grey roof. Heights photo-estimated: cornice 15.2 m, crenelated parapet 16.2 m, SE chimney 18.0 m (no Overture height).

## Gaps / unmodelled complex members

"MASONIC TEMPLE" tablet lettering, Masonic sign symbols, keystone/star/cross-in-crown carving and cornerstone inscriptions not modelled; stepped brick bay insets approximated by pier boxes; fire escape is a landing/stair approximation; north party wall left plain as documented; interior lodge/banquet rooms out of scope. East addition/fire escape protrude beyond the named footprint (see footprint evidence). No Mapillary needed; NPS photos were sufficient.

## Judge reviews

# Judge — 05000926 Masonic Temple (stage 3)

Independent judge, not the sculptor. Evidence: cached NPS nomination
Text/Photos (Section 7 + photo sheet: SW corner, west facade head-on, east
rear with fire escape/chimney, historic post-1914 view), README, sculpt.py,
and render.png (SW view). No Overpass used.

Identity: CORRECT — Overture-named "Masonic Temple"
(GERS dba893fe-de3a-42bc-b94e-9622b4968af8, name-sim 1.00,
point-in-footprint) at the NE corner of N. Center/E. First, north edge a
party wall against the Townsend Hotel footprint. Anchor is the footprint
ring vertex-mean, unverified.

footprintProblem: too-small

Verified candidate.gltf is byte-identical to rounds/stage-3.gltf
(sha256 9ef21fff696346daecf30188b28f650d8610180cb4d77fa7a8a4d7687ae80238).

| Category | Score /5 |
|---|---:|
| Massing | 4.0 |
| Openings | 4.0 |
| Features | 3.5 |
| Materials | 3.0 |
| Footprint | 3.5 |
| **Mean** | **3.6** |

Verdict: PASS

Pass-bar assessment: mean 3.6 >= 3.5, no category < 3, footprint 3.5 >= 3 —
pass bar met, narrowly on Materials. Ship honest: the documented east
basement addition and fire escape protrude east of the named footprint and
are modelled there, flagged rather than absorbed.

## Largest discrepancy

Tonal contrast is overdone: the darker brick piers/frame and the
tan/charcoal-mottled foundation band are sculpted in the solid roof tone
and read as flat chocolate-brown stripes and a heavy dark plinth against
near-white washed bays, where the photos show a subtle darker-brick frame
around lighter tan brick bays over a mottled foundation. The west three-bay
and south seven-bay compositions are right, but they read as applied
striping rather than brickwork, and the brown roof plane dominates the
SW render more than the gently east-sloping roof behind the parapet does
in the photos.

Other discrepancies: crenelated parapet merlons are chunky and oversize
against the photo crenellation; "MASONIC TEMPLE" tablet is an unlettered
band and the seven-panel suspended sign is a token vertical strip with no
Masonic symbols, partly obscuring the center bay; arched center entrance
with rusticated segmented arch, fanlight and engraved keystone reads small
and dark; stepped brick bay insets approximated by pier boxes; SE chimney
reads pale/small; fire escape is a landing/stair approximation on the east
(not visible in the SW render, present in code).

## Fixes

1. Give piers, frame and foundation a brick-textured darker-brick tone
   closer to the bay brick, and warm the bays, so the frame/bay/foundation
   layering matches the photo tonal range instead of chocolate-on-cream.
2. Slim the crenellation merlons and stone caps toward the photo scale;
   neutralise the roof tone so the parapet, not the roof plane, carries
   the silhouette.
3. Make the arched entrance, tablet band and suspended sign legible
   (arch/fanlight emphasis, lettering/symbol ticks) without enlarging them.

Regression/detail check: stage 3 adds piers, foundation band, water table,
cornice/tablet, crenellation, lintel/sill ticks and cornerstone over
stage-2 openings — no silhouette regression. West paired side bays +
single center bay over paired basement windows, south seven single bays
basement-to-top, sparse east rear and plain north party wall all match
Section 7/photos; window rhythm regular, no invented dormers or
over-complicated openings. Main rectangle 33.0 x 18.7 m against documented
103 x 63 ft (31.4 x 19.2 m) is a good fit; only the east addition/fire
escape fall outside it, hence the single footprintProblem value above.
