---
nrhp_ref: '07000541'
name: Mountain View Hotel
state: wyoming
county: Albany
city: Centennial
address: 2747 WY 130
gers_id: 3c625747-2e59-467f-8d63-56e82187713d
status: finished
held_reason: null
footprint_problem: one-of-several
lon: -106.138830175
lat: 41.297822325
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000541.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000541.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000541
sculpt: sculpt.py
anchor:
  lon: -106.138830175
  lat: 41.297822325
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (wyoming-matches.json candidate 2, named
    'Mountain View Hotel')
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000050000003f41182ee1885ac04809b07e22a64440d9b45208e4885ac0a10cfa7722a64440fc170802e4885ac04b3b35971ba6444099446227e1885ac05d78149d1ba644403f41182ee1885ac04809b07e22a64440
  bbox:
  - -106.138918
  - 41.297717
  - -106.1387423
  - 41.2979277
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 07000541 - Mountain View Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text fetched to shared cache 2026-12-30; Section 7 read, photos embedded in Text PDF viewed (Photos PDF returned 1,924-byte placeholder PNG, not used). C.1906 two-story Folk Victorian hotel, footprint approx 46x75 ft, granite/limestone foundation, stucco over original clapboard (1950s), gabled asphalt roof, ~2-ft eaves, wide fascia. Modern wraparound porch S+E on 12-in wood columns serving south cafe entrance and east vestibule entrance with small gabled roof. South facade to Hwy 130: east 2-story part with main entrance flanked by ~5x5.5 ft fixed windows, four double-hung above, attic window; west 1-story addition with guest-room entrance. East elevation 3 lower/7 upper windows, west 4 lower+2 entrances/6 upper, north utilitarian kitchen/guest addition, two original brick chimneys. Second contributing building: 12x15 ft clapboard icehouse, moved to NE corner, south entrance only.

## Match decision / footprintProblem evidence

**Scrutinized 207 m named candidate and rejected it.** Two Overture footprints are named 'Mountain View Hotel': f432fb8b-2fc3-4b43-9b59-18b338eb3583 v1 at 207.2 m from NRHP point, 15.9x31.6 m — far deeper than documented 46x75 ft (14.0x22.9 m); and 3c625747-2e59-467f-8d63-56e82187713d v1 at 147.8 m, 14.7x23.5 m — matching documented footprint within ~0.7 m each way, long axis N-S as east/west elevation window counts require. Chosen footprint is the latter. NRHP point (-106.14068,41.29766) sits ~150 m west of both, in the town grid near The Friendly Store, so distance-to-point does not discriminate; name+dimensions do. footprintProblem single value `one-of-several`. Anchor ring vertex-mean, never NRHP point. Icehouse: no 3.7x4.6 m footprint identifiable NE of hotel in local extract — flagged unmodelled (complex).

## Stages

1 Massing: footprint prism, 2-story main block with N-S gable, west 1-story strip, S+E porch roofs, east entrance gable. 2 Openings per Section 7 counts: south main/guest doors + fixed windows + 4 upper + attic; east door, 3 lower, 7 upper; west 2 doors, 4 lower, 6 upper; north doors/windows/attic. 3 Materials: porch columns S+E, wide fascia, stone foundation band, two brick chimneys, sign band. Rendered SE and viewed: gable front, wraparound porch, east elevation rhythm read against photos.

## Palette / heights

Cream stucco (stucco texture carries colour), grey-brown asphalt roof, dark-green sash/trim. Heights photo-estimated: eave 7.0 m, ridge 9.8 m (no Overture height).

## Gaps / unmodelled

Icehouse (second contributing building) unmodelled — no identifiable footprint. Kitchen/mechanical roof equipment, signage text, interior not modelled. West-addition vs main-block split inferred from facade description within plain rectangle.

## Judge reviews

# Judge review — 07000541 Mountain View Hotel (stage 3)

Independent judge (did not sculpt; no sculpt/README/index touched).
Evidence re-read: nomination Section 7 (cached Text) + `render.png` +
`sculpt.py`/`README.md`. Bar: mean ≥3.5, no category <3, footprint ≥3.
Ship-everything: shipped either way, verdict recorded honestly.

Identity / footprintProblem: `one-of-several` — reassigned named
footprint accepted. Two Overture footprints are named 'Mountain View
Hotel'; the 207 m candidate (15.9×31.6 m) contradicts Section 7's
"footprint… approximately 46 feet x 75 feet" (14.0×22.9 m), while the
chosen `3c625747-2e59-467f-8d63-56e82187713d` v1 at 147.8 m is
14.7×23.5 m — within ~0.7 m each way, long axis N-S as the east/west
window counts require. NRHP point sits ~150 m west of both and does
not discriminate; name + documented dimensions do. Residual identity
uncertainty from the duplicate named footprint is why footprint fit
is capped at 3.0, not higher. Anchor is footprint ring vertex-mean,
never NRHP point. Second contributing building (12×15 ft icehouse,
NE corner) unmodelled — no identifiable footprint; flagged, main
matched building modelled.

Verified: `candidate.gltf` == `rounds/stage-3.gltf`, sha256
`165c19c8a9f2e6336e0b9633dfcaf6b396b78a9de0a2f08d9ee394f5cb1e3636`.

Scores: massing/roof 4.0, openings/bays 4.0, features 3.5,
materials/color 3.5, footprint fit 3.0
Mean: 3.60

Verdict: **PASS** (mean 3.60 ≥3.5, no category <3, footprint 3.0 ≥3;
shipped per ship-everything).

What reads: two-story Folk Victorian gabled block (normal pitch, wide
fascia, ~2-ft eaves), modern wraparound S+E porch on wood columns,
east entrance gable, south main entrance flanked by fixed windows with
four double-hung + attic window above, east 3-lower/7-upper and west
counts per Section 7 in script, two original brick chimneys, stone
foundation band, cream stucco / asphalt palette.

## Largest remaining discrepancy

The west one-story addition and north kitchen/guest addition are
inferred strips inside a plain rectangle — in the render the west
addition barely separates from the main block, and the unmodelled
icehouse leaves the two-building complex incomplete. Porch roof reads
as a flat slab rather than a sloped porch roof.

Fixes for a stage 4+: step the west addition roof/wall plane more
clearly against the two-story block; slope the S+E porch roofs; if a
3.7×4.6 m NE footprint can be identified from Overture (never
Overpass), add the clapboard icehouse with south entrance only;
otherwise keep it flagged unmodelled in the record.
