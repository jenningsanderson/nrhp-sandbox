---
nrhp_ref: '73000653'
name: Hulihee Palace
state: hawaii
county: Hawaii
city: Kailua-Kona
address: Alii Dr.
gers_id: 837b2e9e-fc91-4ff9-b95f-695265ae27b4
status: finished
held_reason: null
lon: -155.99439212222222
lat: 19.639349844444446
eave_height_m: 7.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000653.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000653.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000653
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 9e281fb2-3f73-4f80-92dd-f4452e5ef1b5
  judge_agent: aa78388c-b528-442d-ab2e-ed74fe41e4d8
  fix_agent: 38ec9760-bff8-4020-ac6a-5475bba45c3c
  rejudge_agent: f6e98b4e-6892-47ac-bc27-a1009baccc75
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.99439212222222
  lat: 19.639349844444446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ebb01de7d17f63c0f4c53945a2a333404e85d3ddd07f63c0bda0cf91a6a333406eeef9abd17f63c034226294b1a3334083ac0210d27f63c0ff70fcf5afa3334053848a60d27f63c0f1ca3f44b4a333404acdc3aed27f63c05d6dc5feb2a333407af53b5ed27f63c06b1382b0aea333400b1a44b5d27f63c06c47cc47ada33340ebb01de7d17f63c0f4c53945a2a33340
  bbox:
  - -155.9944712
  - 19.6391948
  - -155.9942464
  - 19.6394694
publishable: true
---

# 73000653 - Hulihee Palace

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 5,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

Hulihee Palace (73000653), Alii Dr, Kailua-Kona. Evidence: rectangular two-story (plus basement
and unfloored attic) rubble lava-rock palace (1838), approx 62x32 ft with 13 ft lanai extending
from rear (west/makai), dashed-cement stucco over lava rock after Kalakaua renovations, Victorian
trim at doorways/windows/eaves, three bays on east front (axial doorway, two windows each side,
three rooms across), small entrance porches east and south, stoop north, koa interior. Photos:
front/west lanai, aerial from bay, pre-1884 view, east entrance 1930 viewed -- two-story west
lanai with arched ground openings, columns and rails, broad hip roof. Identity PROVEN: OSM name
'Hulihe'e Palace Museum' (name-sim 0.78), 41.6 m from NRHP point, between Alii Dr and Kailua Bay,
footprint 21.2x15.1 m main rectangle vs 62 ft (18.9 m) + 32+13 ft depth (13.7 m) incl lanai/porches;
north protrusion likely stoop/outbuilding merged. Overture ML height 3.68 m contradicts two
stories, ignored. Frame u NE (east front u+), v NW. Anchor = ring vertex-mean. No args.

## Match decision / identity caveats

identity proven by OSM museum name + location + dims; north protrusion merged stoop/outbuilding; ML height rejected. Overture footprint version 5 (hawaii-versions.json).

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai features.
3. Materials/refinement: trim bands, awning/canopy/columns/steps, palette.

## Palette / heights

Eave 7.0 m, total 9.2 m. Eave 7.0 m, hip ridge 9.2 m; two stories + attic. Overture height 3.68 m rejected.

## Gaps

See identity caveats above; undocumented rear/side fenestration is regular
inference, labelled as such for the judge. Photos digitized and viewed
for all five tranche-F buildings (see sculpt.py docstring).

## Stage 5 fix round (judge HELD, mean 3.10; re-judge pending)

Addressed judge's largest discrepancy first: north protrusion demoted from
blank annex block to a low stoop platform + steps (text allows only a north
stoop; remainder of the merged footprint protrusion not modelled, caveat
recorded here). Roof split: main hip over the core only, lower shallow lanai
roof on the west columns below the main eave, restoring the two-level west
silhouette; roof lightened toward the aerial photo. Ground-floor arches
moved into the lanai screen between columns (core wall behind now plain
windows), ground rail and south-end exterior stair added. East gothic window
is now paired pointed lights over a small balcony above the entrance porch.
South entrance porch and bracketed column capitals added; basement band
deepened to a readable level. Quality verdict unchanged pending re-judge.

## Judge reviews

# Judge review — 73000653 Hulihee Palace

Independent judge (did not sculpt). Evidence re-read: nomination
Section 7 (cached Text PDF) and Photos PDF (digitized, not text-only:
west lanai front, aerial from the bay, pre-1884 view, 1930 east
entrance looking west), `render.png`, plus 4-azimuth views
re-rendered from `candidate.gltf`, `sculpt.py`/`README.md` caveats.
Note: the PNG renderer ignores the wall base-color texture, so wall
color was judged from the sculpt palette plus roof/trim/accent.

## Scores (0–5, pass = mean ≥ 3.5, none < 3, footprint ≥ 3)

| Category | Score |
|---|---|
| Massing / roof | 2.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.10** |

**Verdict: HELD** (mean below 3.5; massing below 3).

## What matches

- Two-story stucco palace, three-bay east front with axial doorway,
  two windows each side per floor, and the pointed (gothic) window
  above the entrance from the 1930 photo; two-story west lanai with
  columns, upper rail and entablature bands; east entrance porch
  with steps; pale dashed-cement stucco palette. Identity is proven
  (OSM museum name, location between Alii Dr and Kailua Bay).

## Largest discrepancy

Massing at the north end and over the lanai. The footprint's north
protrusion — flagged in the README as a likely merged stoop/
outbuilding — is modelled as a solid 4.5 × 8.3 m, 2.6 m-high blank
block with a shed roof, which in north/west azimuths reads as a
large annex the palace does not have (the text allows only a north
stoop; the one-story kitchen wing was relocated under Kalakaua).
Over the west side, a single broad hip roof (7.0–9.2 m) covers core
and lanai together, whereas the photos show the main roof behind/
above a lower, shallower lanai roof carried on the lanai columns;
the modelled lanai is thus roofed at main-eave height and the
characteristic two-level west silhouette is lost. The hip also
leaves pale triangular gaps at its ends in several azimuths.

## Regression / detail pass

- Window regularity: east and side windows are regular and correctly
  counted; no irregular-window regression. But the west ground-floor
  arched openings are placed on the core wall behind the lanai,
  while the photos show arched openings in the lanai screen itself
  between columns, with a ground-floor rail and an exterior stair
  at the lanai end — none modelled. The gothic window is a single
  pointed light; the 1930 photo shows paired pointed lights over a
  small balcony, and the balcony is missing (the east porch roof
  sits at door-head height instead).
- Silhouette details: Victorian bracketed column capitals and eave
  trim in the photos are reduced to plain columns/bands; south
  entrance porch (text) is only a door, no porch; basement is a
  thin accent band rather than a readable basement level.
- Materials: stucco/trim tones are right; roof grey is darker than
  the light roof in the aerial photo; no differentiation of the
  lanai woodwork.

## Footprint / identity caveats

Identity proven, but modelled length 21.2 m vs 62 ft (18.9 m) text
and total depth 15.1 m vs 32+13 ft (13.7 m) including lanai — the
model is ~12% oversize in both directions, east porch projects
beyond the footprint, and the north protrusion is built as solid
mass (above). Overture ML height rightly rejected. Anchor
unverified.

## Specific fix instructions (next round)

1. Demote the north protrusion to a stoop (low platform + steps) or
   omit it with the merged-outbuilding caveat recorded; do not ship
   it as a blank annex block.
2. Split the roof: main hip/gable over the core only, with a lower
   shallow shed/hip lanai roof on the west columns below the main
   eave, matching the aerial and lanai photos; close hip-end gaps.
3. Put the ground-floor arches in the lanai screen between columns,
   add ground rail and the end stair; make the east gothic window
   paired lights over a small balcony above the entrance porch.
4. Add the south entrance porch and bracketed capitals; lighten the
   roof toward the aerial photo.

## Re-Judge (independent, stage-5 fix; did not sculpt or fix)

Evidence re-read: nomination description (digitized Text PDF, not
not-digitized: 62x32 ft, 13 ft rear lanai, east/south porches, north
stoop) and Photos PDF (west lanai front, aerial from bay, pre-1884,
1930 east entrance); `render.png`, 4-azimuth re-renders of
`candidate.gltf` (= stage-5, hash-verified) and of
`rounds/stage-3.gltf`. Palette: stucco 0.86/0.83/0.76, roof lightened
0.74/0.72/0.66, accent 0.14/0.22/0.20.

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 4.0 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.50** |

**Verdict: PASS** (mean = 3.5, none < 3, footprint = 3).

Fixes verified: north protrusion demoted from blank annex block
(stage-3) to low stoop platform + steps; roof split — main hip over
core only, lower shallow lanai roof on the west columns restoring the
two-level west silhouette, roof lightened toward the aerial; ground
arches now in the lanai screen between columns with ground rail and
end stair; east gothic window paired pointed lights over a small
balcony above the entrance porch; south porch and bracketed capitals
added; basement band deepened. No regression vs stage-3: east/side
window counts and regularity preserved.

Largest remaining discrepancy: overall scale/proportion — model still
~12% oversize in both directions vs 62x32 ft + 13 ft lanai text, the
main hip remains broad and steep over the core, and the north stoop
platform reads slightly detached from the wall in north azimuths;
basement/accent band is near-black-green vs stucco. Identity proven
(OSM museum name); east porch still projects beyond footprint. Next
fix if iterated: soften hip pitch/overhang and tie stoop to wall.
