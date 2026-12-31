---
nrhp_ref: '85000249'
name: Boeing/United Airlines Terminal Building, Hangar and Fountain
state: wyoming
county: Laramie
city: Cheyenne
address: 200 E. 8th Ave.
gers_id: 299a0d25-4ee1-455a-9c36-6faa42622e36
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
footprint_evidence: 'two footprints modelled together: terminal 299a0d25-4ee1-455a-9c36-6faa42622e36
  v1 (score 54.9, dist 15.0 m, 534.9 m2, approx 28.4x19.6 m, polygon-overlap 1.00,
  OSM) and hangar 96e05c4c-c9cb-4445-a031-865400c14180 v1 (score 39.0, dist 21.9 m,
  3391.6 m2, approx 61.1x56.4 m, polygon-overlap 0.70, OSM) directly north as documented;
  anchor is the mean of all ring vertices of both footprints; fountain has no footprint
  and is modelled at approximate 8th Ave. median position'
lon: -104.8208574
lat: 41.1538807
eave_height_m: 10.5
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000249.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000249.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000249
sculpt: sculpt.py
anchor:
  lon: -104.8208574
  lat: 41.1538807
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 01030000000100000007000000d4e4733884345ac037209d15ac93444031067bb889345ac07e141a2dac9344408a20cec389345ac0d5b48b69a69344400246973787345ac0b13acd5da693444038e62b3787345ac02e14faaaa6934440993ff04284345ac075da649ea6934440d4e4733884345ac037209d15ac934440
  bbox:
  - -104.8212845
  - 41.1535146
  - -104.820556
  - 41.1545322
publishable: false
gers_ids:
- 299a0d25-4ee1-455a-9c36-6faa42622e36
- 96e05c4c-c9cb-4445-a031-865400c14180
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000249 - Boeing/United Airlines Terminal Building, Hangar and Fountain

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31 (paced, sequential); Section 7 read, photos viewed. Terminal (1929): two-story, nine bays, red pressed brick on concrete base, flat parapet roof, basket-weave brick band near parapet, projecting entrance vestibule with double doors, marquee, large upper wood-paned window and Boeing-insignia circle. Hangar directly north (1930 in significance text, 1939 in description): red brick, large glass-paned sliding doors and clerestory band on east/west walls, gable roof with parapets, corner pilasters, south office wing with 1952 second story and overhead doors, two-story north wing, external stair on west wall. Fountain (1934) in the 8th Avenue median south of the terminal: Art Deco terra-cotta, two stacked pools, tall rectangular spire with lighthouse beacon, sculpted airplane/cloud panel.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[85000249]: terminal 299a0d25-4ee1-455a-9c36-6faa42622e36 v1 (score 54.9, dist 15.0 m, 534.9 m2, polygon-overlap 1.00) and hangar 96e05c4c-c9cb-4445-a031-865400c14180 v1 (score 39.0, dist 21.9 m, 3391.6 m2, overlap 0.70), modelled together; anchor is the mean of all ring vertices of both footprints. footprintProblem: `one-of-several`. Anchor unverified. The fountain is a contributing structure with no building footprint; it is modelled south of the terminal at an approximate median position and flagged as such, not footprint-rooted.

## Stages

1 Massing: terminal + vestibule, hangar south wing / gabled main volume / north wing, fountain pools and spire. 2 Openings: nine terminal bays, vestibule door/large window, rear and end windows, hangar glass sliding doors and clerestory east/west, south-wing overhead doors and window band, north-wing windows, external stair. 3 Materials: concrete bases, basket-weave/parapet and soldier-course bands, corner pilasters, marquee, insignia and relief panels, sign band (no lettering).

## Palette / heights

Red brick throughout, terra-cotta fountain; terminal eave 7.6 m, hangar eave 10.5 m / ridge 13.0 m, fountain spire 10.5 m, estimated from photos; pending judge.

## Gaps / unmodelled complex members

Both contributing buildings modelled; fountain position approximate (no footprint). Interior, removed baggage canopy, fences and landscaping not modelled; insignia/sign/relief lettering abstracted. No Mapillary needed; NPS photos sufficient.

## Stage 5 fix (2026-12-31, pending independent re-judge)

Addressing the stage-3 judge verdict (HELD, mean 3.0; largest discrepancy
the fountain), `sculpt.py` edited by hand only — embedded
`FOOTPRINTS`/anchor/WKB unchanged, `JUDGE.md` and the county index
untouched, judged `rounds/stage-1..3.gltf` preserved byte-for-byte (the
script now builds only the stage-5 candidate):

- **Fountain rebuilt** from the photos and centred on the vestibule
  axis (u=6.2) in the 8th Ave. median (position still approximate, no
  footprint): two stacked stepped octagonal pools (r 3.55/2.35 m, was
  a 9.2 m disc), broad rectangular stepped terra-cotta spire with
  centre rib, beacon stage + lighthouse beacon (top 10.45 m), and
  airplane/cloud relief panels on the upper pool wall (S/E/W).
- **Vestibule centred**: block moved to u 3.7–8.7 so block, door,
  large window, marquee and the enlarged Boeing insignia disc all sit
  on the bay axis u=6.2.
- **Hangar**: gable ridge raised 13.0 → 14.0 m with ridge cap and
  parapet band on all sides; 1952 south-wing second story is now a
  pale frame/asbestos (trim) volume over the brick first story.
- **Basket-weave band**: brick-toned band with alternating pale woven
  ticks on south + north, replacing the dark accent stripe.

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`e381895bb8d925fa2aa19734cb07203795759007a22ef3955ebe6e52a0c61e0d`,
8,414 triangles); rerunning `sculpt.py` clean (candidate deleted first)
reproduces it. `render.png` (south-east, render_fit az 45 el 16) plus a
south check were viewed against the nomination photos: fountain form,
centred vestibule, pale 1952 story, hangar parapets/ridge all read as
photographed; insignia/sign/relief lettering remains abstracted.
Status remains held pending independent re-judge; front-matter heights
above are the stage-3 values for the coordinator to update.

## Judge reviews

# Judge review — 85000249 Boeing/United Airlines Terminal Building, Hangar and Fountain

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
`sculpt.py` compared against nomination Section 7 (including the
description addendum) and photos in the shared Wyoming NPS cache
(no new NPS fetch; no Overpass).

- Identity: 200 E. 8th Ave., Cheyenne, Laramie County, Wyoming — 1929
  terminal, hangar directly north, 1934 fountain in the 8th Avenue
  median south of the terminal.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000249.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000249.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/85000249
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `64f488ebee937c62375dbbe83f98a3141ceb6b2335f58a86da3c9db24190fe07`).
- footprintProblem: `one-of-several`. Both modelled footprints verified
  in `FOOTPRINTS` and in the geometry: terminal
  `299a0d25-4ee1-455a-9c36-6faa42622e36` v1 (approx. 28.4 × 19.6 m
  envelope; model block 28.4 × 18.7 m plus vestibule) and hangar
  `96e05c4c-c9cb-4445-a031-865400c14180` v1 (approx. 61.1 × 56.4 m;
  model south wing + main volume + north wing fill 61.0 × 56.4 m).
  The fountain has no footprint and is not footprint-rooted: it is
  placed at an approximate median position south of the terminal,
  flagged as such in the README. That approximation, plus the hangar
  footprint's 0.70 polygon overlap and the invented subdivision of
  its single outline into three full-width volumes, caps footprint fit.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.5 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.0** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint
fit ≥ 3. This fails on mean and on features. Ship-everything applies
regardless: it ships with quality noted, and iteration continues.

## Reasoning

The complex is recognisable and correctly arranged: two-story
nine-bay terminal with projecting vestibule, marquee and large upper
window; much larger hangar to the north with glass sliding doors and
clerestory bands on the east/west walls, corner pilasters, external
stair, south office wing with overhead doors and window band, and a
fountain spire south of the terminal. Bay regularity is preserved;
no complexity was added without evidence (regression/detail pass
clean apart from the items below).

**Largest discrepancy:** the fountain — a named third of the listing —
reads as a thin pale cylinder on a single flat disc (9.2 m diameter
lower pool), not the Art Deco structure in the photos: two stacked,
stepped pools with a broad rectangular terra-cotta spire, lighthouse
beacon and sculpted airplane/cloud panel on the upper pool wall.
Its relief panel is a small dark slab on the disc edge. Secondary:
the vestibule door/large window sit at bay centre u=6.2 while the
vestibule block is centred at u=5.0, so the entrance is visibly
off-centre in its own projection; the hangar's shallow gable reads
as a flat dark slab with no parapet expression; the 1952 frame/
asbestos second story over the south office wing is modelled in the
same red brick as the 1930s work; and the basket-weave band is a
dark accent stripe rather than patterned brickwork.

**Stage-5 fixes (in priority order):**
1. Rebuild the fountain from the photos: two stacked stepped
   (octagonal/rectangular) pools of smaller diameter, a broad
   rectangular stepped spire with beacon cap, terra-cotta colour,
   and the airplane/cloud relief on the upper pool wall; re-check
   its median position/alignment against the terminal vestibule.
2. Centre the vestibule block, door, large window, marquee and
   insignia on the same bay axis.
3. Give the hangar gable its parapets on all sides and a legible
   ridge; distinguish the 1952 south-wing second story in a pale
   frame/asbestos material.
4. Render the basket-weave/soldier-course bands as brick-toned
   patterned bands, not a dark stripe; enlarge/sharpen the Boeing
   insignia circle.

---

## Independent stage-5 re-judge — 2026-12-31

Independent re-judge (did not sculpt or fix this model). Render,
README and `sculpt.py` compared against nomination Section 7 and
photos in the shared Wyoming NPS cache (no new NPS fetch).
Candidate identity verified: `candidate.gltf` is byte-identical to
`rounds/stage-5.gltf` (sha256
`e381895bb8d925fa2aa19734cb07203795759007a22ef3955ebe6e52a0c61e0d`).
footprintProblem: `one-of-several` (terminal + hangar modelled;
fountain not footprint-rooted, approximate median position —
unchanged, caps footprint fit).

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.2** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint
fit ≥ 3. Ship-everything applies regardless.

Arrangement and regularity hold: nine-bay terminal with centred
vestibule, hangar north with parapets/ridge, glass doors and
clerestory, pale 1952 south-wing second story, and a fountain now
built as stacked stepped pools with spire and beacon on the
vestibule axis. At the judged distance, however, the fountain
spire reads as a thin pale column on small pools rather than the
broad rectangular terra-cotta Art Deco spire over wide pools in
the photos, and the airplane/cloud relief, basket-weave band,
insignia and sign band are illegible.

**Largest regression / discrepancy:** the rebuilt fountain
overshrank — pools and especially spire width are too slender/
pale against the photographs, so the named third of the listing
still does not read; no other regression, bay rhythm preserved.

**Next fixes:** widen pools and spire to photographed proportions
in terra-cotta tone, enlarge relief panel; render closer from the
south so fountain, vestibule, insignia and basket-weave can be
judged; keep footprint-fit cap while fountain is unrooted.
