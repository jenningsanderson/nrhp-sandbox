---
nrhp_ref: '96000228'
name: Pine Bluffs High School
state: wyoming
county: Laramie
city: Pine Bluffs
address: Jct. of 7th and Elm Sts.
gers_id: aa8f980d-425f-4f19-9509-c2f23e6ea834
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged-with-noncontributing
footprint_evidence: top candidate aa8f980d-425f-4f19-9509-c2f23e6ea834 v1 (score 30.4,
  dist 9.6 m, 1897.6 m2, approx 58.2x41.4 m envelope, OSM); single footprint merges
  the 1929 original with the 1947/1949 additions, which are modelled as lower plain
  wings without cast-stone trim
lon: -104.0661781
lat: 41.1782377
eave_height_m: 8.6
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000228.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000228.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000228
sculpt: sculpt.py
anchor:
  lon: -104.0661781
  lat: 41.1782377
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 0103000000010000001100000039b4c8763e045ac0698cd651d5964440843f68e242045ac0d4ccff50d5964440f07f91e142045ac0445f8b27cc964440b043eb973e045ac0d91e6228cc964440b043eb973e045ac04ada43b1cb9644400b53a5773b045ac0df991ab2cb96444041f339773b045ac0f2666897ca96444048fe60e039045ac0f2666897ca96444048fe60e039045ac0399d64abcb964440674ef27e37045ac0399d64abcb964440fb0dc97f37045ac0b1b49d00d4964440b35593f139045ac01cf5c6ffd39644407db5fef139045ac0eb0896d9d69644409adf7a5e3b045ac0eb0896d9d69644409adf7a5e3b045ac0b6e166a7d596444039b4c8763e045ac0222290a6d596444039b4c8763e045ac0698cd651d5964440
  bbox:
  - -104.0665823
  - 41.1780576
  - -104.0658872
  - 41.1784317
publishable: false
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
---

# 96000228 - Pine Bluffs High School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256-verified; stages 1–3 reproduce the judged model byte-identically). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: stage 3 **HELD** (mean 3.1, footprint fit 2.5 — see JUDGE.md), stage 5 fix **PENDING RE-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31 (paced, sequential); Section 7 read, photos viewed. Classical Revival school (1929-30, Eugene G. Groves): multicolored brick with cast-stone trim, symmetrical two-story flat-roofed west front with parapet, slightly projecting higher central bay (shingle cap, orig. red tile) with cast-stone entry portal incised HIGH SCHOOL, large steel-glazed window panels; rear oval-domed gymnasium-auditorium with skylights flanked by single-story classrooms, stage-house at the east end, identical north/south elevations with exit doors in projected bays; 1947/1949 single-story additions beyond/around the stage loft without stone trim or parapets; tall brick chimney at the rear.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[96000228]: top candidate aa8f980d-425f-4f19-9509-c2f23e6ea834 v1 (score 30.4, dist 9.6 m, 1897.6 m2, approx 58.2x41.4 m envelope). footprintProblem: `merged-with-noncontributing` — the single footprint merges the 1929 original with the 1947/49 additions; additions are modelled as lower plain wings. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: two-story front and central bay, auditorium block with segmented oval barrel dome and end caps, single-story flanks, stage loft, NE/SE/east additions, chimney. 2 Openings: large west window panels and entry, north/south front panels and exit doors, flank/addition classroom windows, east doors/windows. 3 Materials: cast-stone base/parapet/belt bands and entry portal on the 1929 front only, checker-brick band, dome skylight strip and springing band.

5 Fix (stage-3 judge HELD 3.1, footprint fit 2.5; largest discrepancy central bay + dome): central bay face flush with the footprint west edge (u=-33.25) with side bays recessed to u=-32.45, bay raised to 9.9 m with a brick/tile-toned shingle cap (10.95 m), brick-toned checker band with cast-stone checker squares, and a full cast-stone portal surround with deep lintel; auditorium roof reworked to a lower oval-plan dome (springing 6.5 m, top 10.1 m, sloped skirted ends, no vertical end-cap fan) with skylights flush in a single central strip following the dome; NE/SE/east additions clipped to the footprint outline's actual steps (NE 5.23–12.51 × ..20.49, SE 4.73–12.86 × -20.87.., east north edge 10.88, north flank to the 16.44 step), lowered to 4.2/4.4 m against the 4.8 m 1929 flanks, residential-scale windows (1.15–1.2 m), no stone trim; warmer brick. FOOTPRINTS/anchor unchanged; stages 1–3 byte-identical to the judged model; candidate = stage 5. Render-vs-photo: west front now reads three-bay with projecting higher centre and legible portal (photos p1/p5/p17), dome low and oval behind the flanks (p3/p19/p23), additions lower/plain at the rear. Pending independent re-judge; JUDGE.md/index not touched.

## Palette / heights

Multicolored brick (warmed stage 5), cast-stone trim, foam-covered roofs; front eave 8.6 m, central bay 9.9 m + cap to 10.95 m, dome top 10.1 m, chimney 18.0 m, estimated from photos; pending re-judge.

## Gaps / unmodelled complex members

Single contributing building modelled including its merged additions (flagged above); interior dome/balconies, flagpole and landscaping not modelled; HIGH SCHOOL lettering abstracted as a plain lintel. No Mapillary needed; NPS photos sufficient.

## Judge reviews

# Judge review — 96000228 Pine Bluffs High School

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
`sculpt.py` compared against nomination Section 7 and photos in the
shared Wyoming NPS cache (no new NPS fetch; no Overpass).

- Identity: Jct. of 7th and Elm Sts., Pine Bluffs, Laramie County,
  Wyoming — Classical Revival school (1929–30) with oval-domed
  gymnasium-auditorium and 1947/1949 additions.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000228.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000228.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/96000228
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `6a8926ec5c5493a5bba832c012fe71ed18fac5a94fd433ae207e0b593e2b4335`).
- footprintProblem: `merged-with-noncontributing` in the README
  (too-big: the single footprint merges the 1929 original with the
  1947/1949 additions). The one modelled footprint is verified in
  `FOOTPRINTS`: `aa8f980d-425f-4f19-9509-c2f23e6ea834` v1, approx.
  58.2 × 41.4 m envelope; the model's rectangular decomposition
  (front, auditorium, flanks, stage loft, NE/SE/east additions)
  fills that envelope, but the original-versus-addition boundary
  inside it is inferred, the corner additions overfill the outline's
  actual steps, and the additions are therefore modelled at the
  same visual weight as contributing fabric. Anchor unverified.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **3.1** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint
fit ≥ 3. This fails on mean and on footprint fit. Ship-everything
applies regardless: it ships with quality noted, and iteration
continues.

## Reasoning

The composition is right and recognisable: symmetrical two-story
flat-roofed west front with large steel-glazed window panels and a
central entry, identical north/south front elevations with exit
doors in projected bays, the auditorium volume rising behind
single-story flanking classrooms, stage loft and lower plain
additions to the east, and the tall rear chimney. Cast-stone bands
are correctly confined to the 1929 front. Window panels stay
regular; no complexity was added without evidence.

**Largest discrepancy:** the two elements Section 7 calls
distinctive are the weakest in the model. The slightly projecting,
higher central bay with its shingle cap (originally red tile) and
cast-stone HIGH SCHOOL portal barely registers — a 0.8 m projection
under a grey pyramid cap that merges into the flat roof, with a
thin trim portal — so the west front reads as a plain slab block.
And the oval concrete/glass dome is a segmented barrel vault with
a vertical speckled semicircular end cap and flat blue skylight
slabs sitting on its slope, where the exterior photos show a low
foam-covered roof over the gymnasium with the dome's rise and
skylight strip read much more subtly. Secondary: the multicolored
brick renders as uniform red-brown, the checker-brick band is a
dark blue-grey stripe, and addition windows are nearly as large as
the original steel panels rather than residential in scale.

**Stage-5 fixes (in priority order):**
1. Strengthen the central bay: more projection and height, a
   legible shingle/tile cap in a distinct colour, and a full
   cast-stone portal surround with lintel at photo proportions.
2. Rework the auditorium roof toward the exterior photos: lower,
   oval-plan dome profile without the vertical end-cap fan, and
   skylights flush in a single central strip.
3. Clip the NE/SE/east addition blocks to the footprint outline's
   actual steps instead of filling the envelope corners, and shrink
   addition windows to residential scale with no stone trim, so
   1929 fabric and 1947/49 additions read apart.
4. Warm/vary the brick toward the multicolored range and make the
   checker band brick-toned rather than dark accent.

---

## Independent stage-5 re-judge — 2026-12-31

Judge did not sculpt or fix this model. Render compared against
nomination Section 7 and photos in the shared Wyoming NPS cache
(p1/p5 west front, p17 entry, p19/p23 rear/side; no new NPS fetch).

- Identity: 96000228 Pine Bluffs High School, Jct. of 7th and Elm
  Sts. (603 Elm St. in photo captions), Pine Bluffs, Laramie County,
  Wyoming — Classical Revival school (1929–30) with oval-domed
  gymnasium-auditorium and 1947/1949 additions. Candidate verified:
  `candidate.gltf` is byte-identical to `rounds/stage-5.gltf`
  (sha256 `f3381af100e69c0bada17d8d7d584ca3ae6c91607afb936c4806595bde528257`);
  stage 3 remains `6a8926ec…` as previously judged.
- footprintProblem: `merged-with-noncontributing` (too-big) —
  verified in `FOOTPRINTS`: `aa8f980d-425f-4f19-9509-c2f23e6ea834`
  v1, approx. 58.2 × 41.4 m envelope merging the 1929 original with
  the 1947/1949 additions; anchor unverified. Stage 5 clips the
  NE/SE/east additions to the outline's actual steps and lowers
  them plain with residential-scale windows, so the envelope is no
  longer overfilled, but the original/addition boundary inside the
  single footprint is still inferred — footprint fit is capped
  accordingly.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.3** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint
fit ≥ 3. Footprint fit now meets its sub-bar and no category is
below 3, but the mean (3.3, up from stage-3 3.1) still fails.
Ship-everything applies: ships with quality noted, iteration
continues. Improvements credited: projecting higher central bay
with legible cast-stone portal, additions clipped/lowered/plain,
regular large steel-glazed panels retained, cast-stone confined to
the 1929 front.

**Largest regression / discrepancy:** the auditorium dome was
over-corrected. Stage 3's barrel vault with vertical end cap is
gone, but stage 5 renders as a dark, near-flat roof slab barely
rising above the flanks and indistinguishable from the front's
flat roof, with tiny dark skylight rectangles — where p19/p23 show
a pale foam-covered roof with a distinctly raised, sloped oval
profile and a legible central skylight strip. Secondary: the
central-bay cap reads as a shallow curved brow rather than a
shingle/tile cap, the checker-brick band is effectively invisible,
and the brick remains uniform dark red-brown rather than
multicolored. No window/opening irregularity regression; next fix
should raise and lighten the oval dome profile with flush central
skylights, then strengthen cap/checker/brick variation.
