---
nrhp_ref: '98001033'
name: Jenny Lake CCC Camp NP-4
state: wyoming
county: Teton
city: Moose
address: 1/4 mi. S of Jenny Lake, W side of Cottonwood Cr.
gers_id: 383ef1ad-6b42-4eb7-882f-fbf7f4fbaf66
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
footprint_evidence: 'top candidate 383ef1ad-6b42-4eb7-882f-fbf7f4fbaf66 v2 (1.4 m
  from NRHP point, 95.5 m2, 6.9x13.7 m rectangle, OpenStreetMap + Microsoft ML Buildings,
  height 2.85 m) sits inside the nomination UTM boundary together with the L-shaped
  messhall footprint afd7746d; the parallel rectangle ee76e9ba west lies outside that
  boundary and is rejected; 383ef1ad is therefore Bathhouse #70, second contributing
  building Messhall #69 unmodelled'
lon: -110.7252952
lat: 43.7494922
eave_height_m: 3.0
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001033
sculpt: sculpt.py
anchor:
  lon: -110.7252952
  lat: 43.7494922
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json)
  version: 2
  wkb: 010300000001000000050000002eb4290d6bae5bc0496d3d9ef1df4540b1ebcd5e6cae5bc05bc4c1eff0df4540e144f46b6bae5bc0212e4a1aeddf45405f0d501a6aae5bc0a4969cc9eddf45402eb4290d6bae5bc0496d3d9ef1df4540
  bbox:
  - -110.7253644
  - 43.7494233
  - -110.725226
  - 43.7495611
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001033 - Jenny Lake CCC Camp NP-4

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified 552b3408d686b0f1f1883664cbef0ab2bdecfab4e61b0496b3a4781f2416526a). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 + continuation sheets read; photos viewed)

Text+Photos fetched cache-first to the shared Wyoming NPS cache 2026-12-31 (sequential, paced; no 429). Section 7 read, photos viewed (bathhouse to N/W/S/E, messhall to NW/E/SW, interiors). Two contributing buildings (1935): Messhall #69, elongated L-plan wood-frame, board-and-batten dark brown, standing-seam cross-gable roof, ribbon six-light casements, tall metal chimney; Bathhouse #70 (modelled), one-storey pole/wood-frame rectangle on concrete-wall foundation, 12-in boards/2.5-in battens dark brown, standing-seam metal gable roof, partially enclosed eaves (fascia, no soffit), six-light windows with narrow 2.5-in trim. Bathhouse west S-to-N: two windows, sealed double five-panel door, pair of windows, two windows. North: five-panel door offset west, two windows east. East: door offset north, three windows, double doors, window. South: two windows, off-centre door with concrete stoop, window.

## Match decision / footprintProblem evidence

Boundary test decides it: converting the nomination UTM boundary puts 383ef1ad (bathhouse rectangle) and afd7746d (messhall L) inside it, and the look-alike parallel rectangle ee76e9ba outside to the west. Identity firm for Bathhouse #70. footprintProblem: `one-of-several` (2 contributing buildings, matched bathhouse modelled, messhall flagged unmodelled). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: concrete foundation, board-and-batten rectangle to the outline, steep standing-seam gable. 2 Openings/features: full documented door/window rhythm on all four elevations, concrete stoop. 3 Materials: vertical batten strips on walls/gables, ridge cap, fascia and window-trim bands, foundation band. Render (east + south gable) viewed: dark board-and-batten massing and metal roof read against the photos. 4 Judge gate: mean 3.10 held (see JUDGE.md). 5 Fix (judge 3.10, one-of-several): invented pale horizontal bands removed, blue/transom doors replaced with dark five-panel doors (double doors centred-stiled) and narrow dark trim local to openings only; six-light windows restored as 2×3 grids at documented placements; standing-seam roof relief as continuous seam strips, dark fascia/no soffit, concrete-grey foundation/stoop, vertical board-and-batten read via batten relief on walls/gables. Messhall #69 still unmodelled — no footprint invented here; FOOTPRINTS/anchor unchanged.

## Palette / heights

Dark-brown board-and-batten, grey standing-seam metal roof, pale concrete/trim, dark sash. Heights estimated from photos: eave 3.0 m, ridge 5.7 m; Overture height 2.85 m supports the eave.

## Gaps / unmodelled complex members

Messhall #69 unmodelled (its L footprint afd7746d is identified in the evidence for a future model); removed CCC tent cabins unmodelled. No Mapillary needed.

## Judge reviews

# 98001033 — Jenny Lake CCC Camp NP-4 — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination Section 7 and photos in the Wyoming NPS cache, and compared
`render.png` (east + south gable) against them. Modelled component:
Bathhouse #70 only.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`552b3408d686b0f1f1883664cbef0ab2bdecfab4e61b0496b3a4781f2416526a`, both).
footprintProblem: `one-of-several` — boundary test puts the bathhouse
rectangle and messhall L inside the nomination boundary and rejects the
look-alike western rectangle, but Messhall #69 is unmodelled. **A partial
complex cannot pass on the modelled component alone, regardless of scores.**

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 2.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.10** |

**Verdict: FAIL / HELD (partial) — messhall missing and below pass bar
(mean ≥3.5, no category <3, footprint ≥3); ship with quality noted, iterate
(stage 5+) and model Messhall #69 (L footprint `afd7746d` identified) before
any pass.**

## Evidence / largest fixes

1. **Invented pale bands and blue doors (largest fix).** Photos/text: dark-
   brown 12-in board-and-batten throughout, five-panel doors, narrow 2.5-in
   window trim, partially enclosed eaves with fascia and no soffit. The render
   adds prominent pale horizontal trim bands, blue-grey doors with pale panels
   and transom-like heads — none documented. Remove bands, darken doors,
   keep trim narrow and local to openings.
2. **Window lights simplified.** Documented six-light windows; render shows
   four-light units. Restore six-light rhythm while keeping the documented
   door/window placement, which otherwise matches the elevations well.
3. Massing is the strength: long rectangle to the outline, steep standing-
   seam gable and dark board-and-batten walls match bathhouse photos; roof
   needs seam relief rather than flat light-grey planes, and the concrete
   foundation/stoop should not read as a pale slab.
4. Messhall #69 (elongated L-plan, cross-gable standing-seam roof, ribbon
   six-light casements, tall metal chimney) is the completeness gap and the
   larger of the two contributing buildings.

---

## Independent Stage-5 Re-judge (2026-12-31)

Independent critical judge (did not sculpt). Read `SKILL.md`, README, prior
JUDGE, NPS cache text/photos, and `render.png` (east + south gable).
Modelled component: Bathhouse #70 only. Verified `candidate.gltf` ==
`rounds/stage-5.gltf` (sha256
`e4bb8360047d475b6f5d5f1c4a4e005f141e8d015bc871686268d033f4c2e8b7`).
footprintProblem: `one-of-several` — Messhall #69 unmodelled.
**Partial gate: cannot PASS on the modelled component alone.**

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.30** |

**Verdict: HELD (partial) — messhall missing and below pass bar (mean ≥3.5,
no category <3, footprint ≥3); ship with quality noted, model Messhall #69
(L footprint `afd7746d` identified) before any pass.**

Regression/detail: invented pale bands and blue/transom doors correctly
removed, standing-seam relief and dark fascia added — no regression, and the
long dark board-and-batten rectangle matches bathhouse photos. Largest
discrepancy is legibility: six-light windows and five-panel/double doors are
near-invisible dark-on-dark in the render (south stoop floats with no readable
door), grey batten stripes are over-prominent vs the documented dark-brown
12-in boards/2.5-in battens, and seams are very dense/regular. Raise opening
contrast with narrow trim only and re-render west/north elevations.
