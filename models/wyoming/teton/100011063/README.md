---
nrhp_ref: '100011063'
name: Coe Cabin
state: wyoming
county: Teton
city: Jackson
address: 85 S King Street
gers_id: e9a97d7c-5e11-419d-b756-dbcccd1570b3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged-with-noncontributing
lon: -110.760873
lat: 43.478694366666666
eave_height_m: 3.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011063
  substitute_source: https://www.dubbe-moulder.com/historic-preservation-architecture/coe-cabin-renovation
sculpt: sculpt.py
anchor:
  lon: -110.760873
  lat: 43.478694366666666
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (wyoming-matches.json)
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000070000001dcc26c0b0b05bc010f9783249bd4540b0c7444ab3b05bc0e679cb3049bd4540b0c7444ab3b05bc0d690138145bd4540cefa9463b2b05bc06b50ea8145bd4540cefa9463b2b05bc067e1a1de42bd45401dcc26c0b0b05bc0fca078df42bd45401dcc26c0b0b05bc010f9783249bd4540
  bbox:
  - -110.760943
  - 43.4786032
  - -110.760788
  - 43.4787963
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 100011063 - Coe Cabin

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256 `127ee5563164160027c253a1fe37df0e2f9217b216166db0d6b9244dc20a9d7b`; rounds/stage-1..3 preserved untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`, NE-east (az -25/el 16, cabin primary, addition left)) and visually compared with the evidence below. No generic generator, no photo textures, no Mapillary, never Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **STAGE 5 PENDING RE-JUDGE** (stage-3 judge mean 2.60 held), publishable false.

## Evidence

NPS nomination Text/Photos are **not digitized**: pdfhost returned HTTP 500 (Text) and a 1,965-byte placeholder (Photos) on 2026-12-31, cache-first paced fetch; bad cache files removed. Substitute sources read instead, labelled as such: Dubbe Moulder Architects project page (c.1915 Martha/Clarence Dow cabin at King/Pearl; later Ed/Emily Coe residence, Sweetwater Restaurant 40+ years; 2017-20 rehabilitation of original 2,100 sq ft, logs dismantled/labelled/reassembled, foundation/floor/roof/windows replaced, new roof; 600 sq ft modern bar addition with rooftop dining deck) and a Jackson historic-tour description (wide log building, white-trimmed windows, shingled roof, small gabled entrance at centre; single-story). No nomination photo was viewed; openings are therefore provisional.

## Match decision / footprintProblem evidence

Top candidate e9a97d7c-5e11-419d-b756-dbcccd1570b3 v1, 1.3 m from NRHP point, 230.1 m2, L-shaped 12.5x21.3 m at King/Pearl — identity firm by address/point. Area reconciles with 2,100 sq ft original (195 m2) + 600 sq ft addition (56 m2) allowing overlap, so the outline merges the non-contributing modern addition with the cabin: footprintProblem single value `merged-with-noncontributing`. Modelled as present form: log cabin north block, flat-roof addition south with rooftop deck. Candidate 5812c04a to the north is a neighbouring King St cabin, not this building. Anchor ring vertex-mean, never NRHP point.

## Stages

1 Massing: footprint prism, N-S gable over main cabin, flat addition roof/deck south, small gabled east entrance. 2 Openings: east door + white-trimmed windows, north gable window, west windows, addition glazing/door (provisional, no nomination photos). 3 Materials: log coursing bands, foundation band, entrance columns, rooftop deck rails, chimney, sign band. Rendered SE and viewed: wide single-story log cabin with centre gabled entrance and south deck addition reads against substitute descriptions.
 5 Fix (judge mean 2.60): see Judge reviews.

## Palette / heights

Lighter brown log walls with pale coursing, grey-brown shingle roof, dark glazing, pale modern-addition cladding/trim/stone. Heights estimated: eave 3.2 m, ridge 5.6 m (no Overture height).

## Gaps / unmodelled

Nomination not digitized — window counts/positions, chimney and sign are provisional substitute-source inferences, not photo-reviewed. Interior, neighbouring cabins on the parcel, and restaurant fit-out not modelled.

## Judge reviews

# 100011063 — Coe Cabin — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`/`README.md`, building
`README.md`, and the substitute-source summary in the README — there are **no Coe files in the Wyoming NPS cache** and the nomination is not digitized (pdfhost 500/placeholder), so this is judged against substitute prose only (c.1915 single-story wide log cabin, white-trimmed windows, shingled roof, small central gabled entrance; rehabilitated 2,100 sq ft original + 600 sq ft modern addition with rooftop deck), labelled inferred, not photo-reviewed, and compared `render.png` against them.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`c18d0f32b18631a790f314f802ce4076f06119e04329450470deea3dafcdc37a`, both).
`sculpt.py` `FOOTPRINTS` carries `e9a97d7c-5e11-419d-b756-dbcccd1570b3` v1.
footprintProblem: `merged-with-noncontributing (README; task brief said too-big — same defect: outline 230.1 m², 12.5×21.3 m, merges cabin + modern addition)`.

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 2.5 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 2.0 |
| **Mean** | **2.60** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Evidence / largest fixes

1. **No nomination/photo evidence (largest fix).** Window counts/positions,
   chimney and sign are provisional inferences. Obtain exterior photos /
   digitized nomination and re-judge; cannot pass on substitute prose.
2. **Merged footprint makes the non-contributing addition co-equal.** The
   flat-roof south block with rooftop deck dominates the SE render foreground
   and reads as half the historic building. Differentiate it materially
   (modern cladding/glazing vs log) and/or model the 2,100 sq ft cabin as the
   clear primary mass inside the outline, keeping the flag until verified.
3. **Entrance identity weak.** Documented small gabled entrance at centre;
   render entrance is offset toward the far end, on thin pale columns with
   floating steps, door barely legible. Centre/enlarge it on the east front
   with a proper stoop.
4. **Openings/materials flat.** White trim is sparse, log coursing reads as
   faint pale stripes on near-black walls, foundation is a black band, chimney
   a tiny dark box. Lighten log brown, strengthen coursing/trim contrast and
   foundation stone.

---

# Independent Stage-5 Re-judge — 2026-12-31

Independent critical judge (did not sculpt). Read SKILL.md, README, prior JUDGE, render.png; no Coe files in NPS cache — substitute-source prose only, nomination not digitized. Verified candidate.gltf == rounds/stage-5.gltf (sha256 127ee5563164160027c253a1fe37df0e2f9217b216166db0d6b9244dc20a9d7b). FOOTPRINTS e9a97d7c-5e11-419d-b756-dbcccd1570b3 v1. footprintProblem: too-big / merged-with-noncontributing (230.1 m² merges cabin + modern addition).

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 2.5 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 2.0 |
| **Mean** | **2.90** |

**Verdict: HELD — FAIL pass bar (mean ≥3.5, no category <3, footprint ≥3); provisional gate also bars PASS. Ship with quality noted, iterate.**

Stage-5 gains are real: cabin is now primary log mass, pale flat-roof addition with deck rail differentiated at left, gabled entrance centred on east front with log posts/stoop, lighter log coursing, enlarged white-trimmed windows, stone chimney/foundation read. Largest remaining: (1) provisional gate — no nomination/photo evidence, so window counts/positions, chimney and sign remain unverified inferences and cannot pass on substitute prose; obtain photos/digitized nomination. (2) Footprint still too-big/merged: addition remains co-extensive in outline and its large dark glazing competes with cabin; keep flag, footprint <3 until cabin-only outline verified. (3) Openings regular but oversized/dark and unverified in rhythm; entrance door still dark slab. No regression: added detail is regular, no floating/overlapping geometry seen.
