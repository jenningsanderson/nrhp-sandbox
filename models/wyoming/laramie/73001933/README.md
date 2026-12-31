---
nrhp_ref: '73001933'
name: Atlas Theatre
state: wyoming
county: Laramie
city: Cheyenne
address: 213 W. 16th St.
gers_id: fc6e3d37-78f5-4d8e-b45f-5426c7071b77
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: wrong-building
footprint_evidence: REJECTED supplied top candidate 8d730da5-7080-4169-951f-d8942c21144b
  (point-in-footprint, 600.5 m2) as the unnamed middle lot of three identical 14.8x40.5
  m rectangles; reassigned to named candidate fc6e3d37-78f5-4d8e-b45f-5426c7071b77
  v1 'Atlas Theatre' (OpenStreetMap, 602.5 m2, 12.7 m from NRHP point, name-sim 1.00),
  the western lot, matching the documented 48x132 ft (14.6x40.2 m) plan and the 1972
  photo's exposed west side wall above a lower neighbour
lon: -104.8156613
lat: 41.1322806
eave_height_m: 11.5
total_height_m: 12.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001933.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001933.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001933
sculpt: sculpt.py
anchor:
  lon: -104.8156613
  lat: 41.1322806
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 010300000001000000050000001b4aed4534345ac0a6c52aeff4904440e4fca8e136345ac0014576eff290444051a8024933345ac0069d103ae8904440c9cdcbbc30345ac01d63dd2eea9044401b4aed4534345ac0a6c52aeff4904440
  bbox:
  - -104.8158497
  - 41.132087
  - -104.8154747
  - 41.1324748
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001933 - Atlas Theatre

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first to the shared Wyoming NPS cache 2026-12-31 (sequential, paced; no 429); Section 7 read, photos viewed (1972 north/front exterior, c.1922 street view looking southeast, interiors incl. original curtain and penny arcade). Three-storey brick block facing north on lots 48 ft frontage x 132 ft depth: third storey over the north half and over the rear stage area, none over the centre (theatre volume); concrete/stone foundation, common brick, tin-and-tar-paper roof; metal-and-glass marquee; 24 plain front windows (12 each on 2nd/3rd storeys), two protruding bay windows with four windows each side per storey, cornice, decorative mouldings/panels, central 'A.D. Atlas 1887' emblem; two front entrances (west shop, east theatre lobby). The 1972 photo shows the front painted white.

## Match decision / footprintProblem evidence

See front matter. All three adjacent rectangles match the documented plan dimensions, so identity rests on the name and the photo's exposed west wall: the named western lot is the Atlas, the supplied point-in middle lot is not. footprintProblem: `wrong-building` (single value; refers to the supplied match). Anchor is the named footprint's ring vertex-mean, unverified.

## Stages

1 Massing: stepped flat-roof volumes per Section 7 (three-storey front block, two-storey centre, three-storey rear stage block), front parapet and cornice, two projecting two-storey bay windows. 2 Openings/features: 4 arched central windows (2nd) + 4 rectangular (3rd) with 8 bay windows per storey = the documented 12 per storey, full-width marquee with sign fascia, two entrances and storefront glazing, parapet emblem panel and round medallions (lettering abstracted), rear alley windows/stage door (inferred). 3 Materials: painted-white brick texture carries the colour, decorative panel row between storeys, sill/lintel bands, parapet balustrade panels, bay panel mouldings. Render (NW, north front, matching the 1972 front-exterior photo) viewed: bays, arched centre windows, marquee, emblem panel and parapet read against the photo.

## Palette / heights

Painted-white brick front (brick texture; nomination says common brick, 1972 photo shows it painted), dark flat roofs, dark glazing/signage accent, pale trim. Heights estimated from the front photo: eave 11.5 m, parapet 12.7 m.

## Gaps / unmodelled complex members

Single-building listing. Side walls are party walls (plain, as photographed); rear elevation inferred; marquee/emblem lettering abstracted to panels, no text geometry. No Mapillary needed.

## Stage 5 fix (judge HELD 3.1, openings 2.5, wrong-building reassignment stands)

Script now builds only the stage-5 candidate; judged
`rounds/stage-1..3.gltf` preserved byte-for-byte, JUDGE/index untouched,
FOOTPRINTS/anchor/reassignment unchanged:

- **Discrete plain windows**: front/bay openings rebuilt as individual
  plain windows separated by broad white piers -- central 4 plus each
  bay 2 front + 1 per side = the documented 12 per upper storey
  (stage 3 had 5 per bay). Mullion/panelisation subdivision suppressed
  on the glazing (plain rect primitive, mullions=0); window widths and
  heights reduced so no black grid/curtain-wall reading remains.
- **Decorative panel rhythm restored**: small dark quatrefoil panels
  centred under each upper window on a pale string course between
  storeys, sill blocks under central windows.
- **Marquee deepened**: deep sign fascia (2.85-4.45 m) with recessed
  sign field and end caps over the storefront (lettering abstracted).
- **Emblem lightened**: pale cartouche panel with smaller ornament
  field and pale medallions, toward the 1972 photo.

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`8c483a9e6ec5c3c72db633d2fa1497894a93f87b0270021163f00b73cd7378cc`,
2,124 triangles); rerunning `sculpt.py` clean reproduces it.
`render.png` (north front, render_fit az -105 el 12) viewed against the
1972 front-exterior photo: discrete windows with white piers, panel row,
deep marquee fascia and pale emblem read as photographed; regression
check against stage 3 confirms the grid defect is gone with massing,
bays and parapet unchanged. Status remains held pending independent
re-judge.

## Judge reviews

# Judge review — 73001933 Atlas Theatre

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
`sculpt.py` compared against nomination Section 7 and photos (1972 north
front; c.1922 street view; interiors) in the shared Wyoming NPS cache
(cache only; no new NPS fetch, no Overpass).

- Identity: 213 W. 16th St., Cheyenne, Laramie County, Wyoming.
  Reassigned GERS `fc6e3d37-78f5-4d8e-b45f-5426c7071b77` v1, named
  'Atlas Theatre', in `sculpt.py` FOOTPRINTS and README.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001933.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001933.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/73001933
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `40ed76f1965ddfeb7b0e40db80397dff8c3febca307d192ef57bb1d2bb369a60`).
- footprintProblem: `wrong-building` — refers to the supplied match,
  correctly rejected: the point-in unnamed middle lot is one of three
  identical ~14.8×40.5 m rectangles. Reassigned identity is verified
  independently of the component by the exact footprint name (name-sim
  1.00, 12.7 m from NRHP point), the documented 48×132 ft (14.6×40.2 m)
  plan, and the 1972 photo's exposed west side wall above a lower
  neighbour, which fits the western lot. Anchor remains unverified.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 2.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **3.1** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3;
mean and openings are below the bar. Ship-everything applies: it ships
with these scores and verdict noted, and iteration continues.

## Reasoning

Stepped massing is right per Section 7 (third storey over the north half
and rear stage, none over the centre), as are the two projecting bays,
central arched 2nd-storey windows, parapet/cornice, emblem panel,
marquee and two entrances, and the painted-white front in the 1972 photo.
The documented 12 windows per upper storey are present in count.

**Largest discrepancy:** openings regression — the bay and front windows
render as dense black grids / glass curtain walls, where the photo shows
plain individual windows separated by broad white piers and decorative
panels. Regular square windows have become irregular overlapping dark
shapes, exactly the complexity-without-evidence defect the detail pass
exists to catch. The marquee is a thin slab without the photo's deep
sign fascia, and the emblem is a blank black panel.

**Stage-5 fixes:** rebuild front/bay openings as discrete plain windows
with white piers between (suppress panelisation subdivision on glazing);
restore decorative panel rhythm between storeys; deepen marquee fascia;
lighten the emblem panel toward the photo's ornamented cartouche; then
independent re-judge with a regression check against this round.

## Independent stage-5 re-judge (2026-12-31)

Not the sculptor; did not sculpt/fix. Render compared against nomination
Section 7/photos in the shared Wyoming NPS cache. Candidate verified
byte-identical to `rounds/stage-5.gltf` (sha256
`8c483a9e6ec5c3c72db633d2fa1497894a93f87b0270021163f00b73cd7378cc`).
footprintProblem `wrong-building` refers to the supplied match, correctly
rejected; reassigned named western-lot identity stands, anchor unverified.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **3.2** |

Verdict: **HELD** (bar mean >= 3.5, no category < 3, footprint fit >= 3;
mean below bar). Ship-everything with scores/verdict noted.

**Largest discrepancy / regression check:** the stage-3 black-grid/
curtain-wall regression is gone -- discrete windows with white piers and
the panel row now read -- but the projecting canted bays still read
nearly flat, upper windows are tall narrow black slits against the 1972
photo's broader plain windows, the deepened marquee is a blank black
fascia slab, and the emblem still renders as a small dark panel rather
than the pale ornamented cartouche. Next round: project/cant the bays,
widen/lighten glazing, lighten marquee fascia and emblem, then re-judge.
