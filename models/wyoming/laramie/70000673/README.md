---
nrhp_ref: '70000673'
name: St. Mark's Episcopal Church
state: wyoming
county: Laramie
city: Cheyenne
address: 1908 Central Ave.
gers_id: 0012483f-db52-4e7a-aa66-8d8bfb2d1dc1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
footprint_evidence: top candidate 0012483f-db52-4e7a-aa66-8d8bfb2d1dc1 v2 named 'Saint
  Marks' (OpenStreetMap+Microsoft ML Buildings, point-in-footprint, score 90.0, 1104.6
  m2, height 7.05 m) is the merged church/parish-house/passageway complex; church
  modelled in the southern part of the outline (nave/chancel/tower/west porch, tower
  in the outline's southern protrusion), 1912 parish house in the northern outline
  unmodelled
lon: -104.8163042
lat: 41.1359369
eave_height_m: 7.2
total_height_m: 18.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000673.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000673.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000673
sculpt: sculpt.py
anchor:
  lon: -104.8163042
  lat: 41.1359369
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000b000000f7d8a72d3f345ac0bc1d86fb6d9144401e43119c44345ac0dc2e34d7699144402ce395da41345ac09f1b3ff9609144401c9eb9e23d345ac0ebda28fc63914440935e8a613d345ac06211c30e63914440c35b8c263c345ac0142cc4d963914440119a136a3c345ac06d29d65f659144401127e60f3c345ac037e2c96e66914440b77fc05e3c345ac0efe714e467914440935e8a613d345ac08964236b68914440f7d8a72d3f345ac0bc1d86fb6d914440
  bbox:
  - -104.8166876
  - 41.1357719
  - -104.8161659
  - 41.1361689
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000673 - St. Mark's Episcopal Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first to the shared Wyoming NPS cache 2026-12-31 (sequential, paced; no 429); Section 7 read, photos viewed (view from the southeast; west front and south side with tower, HABS 1975). 1886-88 Old English church (Henry M. Congdon) of red lava stone quarried at Castle Rock, Colorado: pointed arches, massive buttresses, plain finishing, high-pitched shingled roof, large stained-glass nave windows and clerestory windows, 1912 parish house in matching style/material, 1925 square crenellated bell tower (the one profile change), 1968 passageway and new west entry.

## Match decision / footprintProblem evidence

See front matter. Identity is firm (named, point-in), but the single outline merges the whole complex, so the church occupies only its southern portion. footprintProblem: `one-of-several` (single value). Anchor is the merged footprint's ring vertex-mean, unverified -- it sits north of the modelled church, inside the parish-house part of the outline.

## Stages

1 Massing: nave with steep gable roof, lower chancel, square 1925 tower with crenellated parapet and corner buttressing, west entry porch, stepped nave buttresses both sides. 2 Openings/features: tall pointed stained-glass nave windows between buttresses with clerestory slits, great west window, chancel south/east windows, paired tower belfry arches on all faces with slit windows and south arch, south-slope dormers, gable finials. 3 Materials: red lava stone texture carries the colour, stone watertable/string courses, tower stage bands, buttress caps. Render (SE, matching the nomination 'view from the southeast') viewed: tower, steep nave roof, buttresses and pointed windows read against the photo; chancel is largely behind the tower from this angle, as in the photo.

## Palette / heights

Red lava stone walls (stone texture), dark shingled roofs, deep blue-violet stained-glass accent, pale stone trim. Heights estimated from photos: nave eave 7.2 m, ridge 13.4 m, tower 18.8 m; Overture height 7.05 m is the merged complex, not the tower.

## Gaps / unmodelled complex members

1912 parish house and 1968 passageway (northern outline) unmodelled -- complex-partial. North nave elevation inferred from the south rhythm (photos cover SE and W/S); stained-glass leading abstracted to plain accent glazing. No Mapillary needed.

## Stage 5 fix (judge HELD 2.7, one-of-several)

Script now builds only the stage-5 candidate; judged
`rounds/stage-1..3.gltf` preserved byte-for-byte, JUDGE/index untouched,
FOOTPRINTS/anchor unchanged:

- **Complex completed**: 1912 parish house modelled in the northern
  outline (u -23..6, v 9..24) in matching red lava stone with steep
  shingled gable roof, buttressed north elevation, tall pointed hall
  windows, dormers, chimney and north entrance; 1968 passageway
  (u -9..1, v 6..9.2) links it to the nave north side with its own
  windows and west foyer entry. Parish elevations are not in the
  nomination photos, so its openings follow the church rhythm and are
  labelled inferred -- massing fills the merged footprint as documented.
- **Tower slimmed/raised**: shaft 7.0x7.2 -> 6.2x6.4 m, height
  18.8 -> 20.1 m, belfry arches taller/narrower (0.82 m wide,
  14.2-18.2 m), crenellation finer (smaller, more numerous merlons).
- **Buttresses strengthened**: nave buttresses deepened in three
  capped steps both sides; parish north buttresses added.
- **Stone contrast**: wall colour lightened, tower string courses and
  watertable/eave bands added (bands kept off the tall windows).

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`ef1fa881bdf21cd9d51888220608bbd4dc533caf17da3a566c2f0cb29e050a48`,
3,262 triangles); rerunning `sculpt.py` clean reproduces it.
`render.png` (southeast, render_fit az 55 el 14, matching the nomination
SE view) plus a north check render viewed: slim tower, buttressed nave
and parish-house roof behind read against the photos; parish north
elevation (inferred) shows hall windows between buttresses. Status
remains held pending independent re-judge; front-matter total height is
the stage-3 value for the coordinator to update (tower now 20.1 m).

## Judge reviews

# Judge review — 70000673 St. Mark's Episcopal Church

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
`sculpt.py` compared against nomination Section 7 and photos (southeast
view; west front/south side, HABS 1975) in the shared Wyoming NPS cache
(cache only; no new NPS fetch, no Overpass).

- Identity: 1908 Central Ave., Cheyenne, Laramie County, Wyoming.
  GERS `0012483f-db52-4e7a-aa66-8d8bfb2d1dc1` v2, named 'Saint Marks',
  point-in-footprint, in `sculpt.py` FOOTPRINTS and README.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000673.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000673.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/70000673
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `9b2efef1e3ba88a22cb94b4137553393e1fed84e28896c47c8146b0a92722b32`).
- footprintProblem: `one-of-several` — identity is firm, but the single
  1,104.6 m² outline merges church + 1912 parish house + 1968 passageway.
  Only the church (southern part) is modelled; the parish house occupying
  the northern outline is unmodelled and the anchor (merged ring
  vertex-mean, unverified) sits inside that unmodelled part. This is a
  partial/complex model and cannot pass on the church component alone;
  scores below are for the whole listing.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 2.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 2.0 |
| **Mean** | **2.7** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3;
massing and footprint fit are below the bar because a documented complex
member is missing. Ship-everything applies: it ships with these scores,
verdict and partial status noted, and iteration continues.

## Reasoning

The church component itself is recognisable: steep nave roof, lower
chancel, square 1925 crenellated tower, pointed stained-glass nave windows
between buttresses, clerestory slits, west porch and red lava stone all
follow Section 7 (1886–88, Congdon; tower the one profile change). But
Section 7 also documents the 1912 parish house in matching style/material
and the 1968 passageway/west entry — none of that mass exists in the model,
leaving roughly the northern half of the footprint empty on the map.

**Largest discrepancy:** the unmodelled parish house/passageway (partial
complex). Within the church, the tower is too squat and wide against the
photos — belfry arches should be taller/narrower and the crenellation
finer — buttresses read weakly with floating-looking caps, and the stone
renders flat dark red-brown rather than coursed red lava stone.

**Stage-5 fixes:** model the 1912 parish house and 1968 passageway in the
northern outline (matching stone, from the photos) so the footprint is
filled by the documented complex; slim/raise the tower and its belfry
arches, refine crenellation; strengthen stepped buttresses; add stone
coursing/contrast; then independent re-judge.

## Independent stage-5 re-judge (2026-12-31)

Not the sculptor; did not sculpt/fix. Render compared against nomination
Section 7/photos in the shared Wyoming NPS cache. Candidate verified
byte-identical to `rounds/stage-5.gltf` (sha256
`ef1fa881bdf21cd9d51888220608bbd4dc533caf17da3a566c2f0cb29e050a48`).
footprintProblem `one-of-several` stands; scores are for the whole
listing (church + 1912 parish house + 1968 passageway), never the church
component alone -- a partial/complex model cannot pass on one component.
Parish elevations are inferred (not in nomination photos); anchor
unverified.

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.0** |

Verdict: **HELD** (bar mean >= 3.5, no category < 3, footprint fit >= 3;
mean below bar). Ship-everything with scores/verdict/partial-complex
status noted.

**Largest discrepancy / regression check:** completing the parish
house/passageway fills the merged footprint (real improvement, no
massing regression), but from the southeast render the parish roof
merges into one undifferentiated dark slope behind the nave, the tower
still reads squat/wide with chunky crenellation against the HABS photos,
buttress caps read as floating pale shelves between nave windows, and
the stone is flat dark red-brown rather than coursed red lava stone.
Next round: separate parish/nave roof planes, slim tower further,
ground the buttress caps, add stone coursing, then re-judge.
