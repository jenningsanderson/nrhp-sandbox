---
nrhp_ref: '100008513'
name: Weston, Henry and Estella, House
state: wyoming
county: Teton
city: Jackson
address: 165 East Broadway
gers_id: 7299fbcc-9faf-46e1-8231-3421460123af
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
footprint_evidence: second candidate 7299fbcc-9faf-46e1-8231-3421460123af v2 named
  'Healthy Being Cafe and Juicery' (OSM, 181.1 m2, 13.5 m from NRHP point, score 26.5)
  chosen over top candidate 4feba163 (134.4 m2 rectangle west, rejected as the neighbouring
  cabin) because substitute sources identify the Weston House as the Healthy Being
  building at 165 E. Broadway
lon: -110.75921354285713
lat: 43.47985574285714
eave_height_m: 3.1
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008513.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008513.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008513
sculpt: sculpt.py
anchor:
  lon: -110.75921354285713
  lat: 43.47985574285714
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 010300000001000000080000009b60ee4996b05bc0225ff8776cbd4540f9765c9e98b05bc02e97e8876cbd4540f9765c9e98b05bc04c12f0106bbd4540f9765c9e98b05bc02f2d8fda69bd45407e92962595b05bc02f2d8fda69bd45402578431a95b05bc0ec7310cf6dbd45409b60ee4996b05bc0ec7310cf6dbd45409b60ee4996b05bc0225ff8776cbd4540
  bbox:
  - -110.7593151
  - 43.4797929
  - -110.7591005
  - 43.4799136
publishable: false
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008513 - Weston, Henry and Estella, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256 `d1746f5aa6bcb7f7fa9320fc66e3e32d6afb911fb95d048f9918996d5f474053`; rounds/stage-1..3 preserved untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE (south front + east side)) and visually compared with the evidence below. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **STAGE 5 PENDING RE-JUDGE** (stage-3 judge mean 2.80 held), publishable false.

## Evidence (NPS nomination not digitized; substitute sources read)

NPS Text/Photos pdfhost returned a placeholder image 2026-12-31 (not digitized; not cached as a PDF). Substitute sources read: Teton Trust for Historic Places, "The Weston House, currently Healthy Being Juicery" (built 1936, log cabin, white trim added by c.1950, garage constructed later, facade easement 2020); Clio entry (Weston House = Healthy Being Cafe & Juicery, 165 E Broadway Ave); Clear Creek Group (iconic one-story log cabin, porch, expansive yard). No Section 7 was available, so openings/porch arrangement are inferred from the cabin form and labelled as such.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[100008513]: top candidate 4feba163-2192-4392-9d3d-97b9ae1626e9 (134.4 m2, 0.1 m from the NRHP point) is explicitly rejected as the neighbouring cabin in the Van Vleck/Weston/Stewart row on East Broadway. The second candidate 7299fbcc-9faf-46e1-8231-3421460123af v2 is Overture-named "Healthy Being Cafe and Juicery" (181.1 m2, 13.5 m from the NRHP point, score 26.5), and name/address/occupant converge on it as the Weston House. footprintProblem: `none` (single allowed value). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: main one-story log cabin in the south strip of the outline with east-west gable roof, lower rear north-east addition, front porch deck/roof, chimney. 2 Openings/features: south front door on the porch, flanking paired windows, gable-end windows, rear windows/door, porch posts and steps. 3 Materials: log-course bands (clapboard texture carries the log colour), white-trim eave/foundation bands, porch rail, gable purlin ends. Rendered SE (south front + east side) and viewed: one-story log cabin with porch and rear addition reads.
 4 Judge gate: mean 2.80 held (massing 3.0, openings 2.5, features 2.5, materials 3.0, footprint 3.0). 5 Fix: evidence remains weak (nomination not digitized, cache photo is a Cloudflare block page), so massing, openings, porch extent and rear addition were NOT changed or invented; only the documented white trim (added by c.1950) was strengthened — pale surrounds on south/east/west openings, porch fascia and eave trim. Openings/features still cannot pass without a real photo set or the digitized nomination.

## Palette / heights

Brown log walls (texture carries colour), dark shingle roof, white trim. Eave 3.1 m, ridge 5.6 m, photo-estimated.

## Gaps / unmodelled complex members

Single-building listing; later garage, yard/cottonwoods and interior not modelled. No Mapillary used (panoramas found were >200 m away). Exterior detail beyond cabin/porch/white trim is inferred pending the digitized nomination.

## Judge reviews

# 100008513 — Weston, Henry and Estella, House — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md` and building
`README.md`, and compared `render.png` (SE: south front + east side) against
the evidence available in the Wyoming NPS cache. The NPS nomination is
**not digitized** (per README) and the cache's only Weston file,
`100008513-tetontrust.jpg`, is in fact a Cloudflare block page (HTML), not a
photo — so there is **no photo evidence in cache**; this is judged against
the README's substitute-source summary (1936 one-story log cabin, porch,
white trim by c.1950, later garage, Healthy Being at 165 E. Broadway) and
labelled inferred, not photo-reviewed.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`0cbe72cd80f4802b95936cbd4f20a36a918597004f044bb333ea0ab66e89d596`, both).
`sculpt.py` `FOOTPRINTS` carries `7299fbcc-9faf-46e1-8231-3421460123af` v2.
footprintProblem: `none`.

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 2.5 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **2.80** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Evidence / largest fixes

1. **No verifiable photo/nomination evidence (largest fix).** Openings,
   porch arrangement and rear addition are inferred from cabin form alone.
   Obtain a real exterior photo set (and replace the Cloudflare-HTML cache
   file) or the digitized nomination, then re-judge bay rhythm, porch
   extent and addition form against it. Until then this cannot pass on
   openings/features however plausible it looks.
2. **Porch/front composition reads partial.** In the render the porch deck,
   posts and rail cover only part of the south front and the roof plane
   dominates the elevation; substitute sources call out the porch as a
   defining element. Verify full porch extent/depth, door position and
   flanking windows from a photo and rebuild to match.
3. **White trim underplayed.** Documented white trim (by c.1950) is limited
   to pale porch/foundation bands; window surrounds read dark. Lighten
   window/door trim and eave trim if photos confirm.
4. **Footprint fit 3.0, identity strong but placement estimated.** Second
   candidate (181.1 m², 13.5 m from NRHP point) chosen over the neighbouring
   cabin because name/address/occupant (Healthy Being, 165 E. Broadway)
   converge — convincing. But modelling the cabin in the outline's south
   strip with a NE rear addition is an estimate; verify strip/addition
   placement and whether the later garage is inside the outline.
5. One-story log massing, east–west gable, chimney and log-course walls are
   recognisable and consistent with the substitute summary; keep.

---

# Independent Stage-5 Re-judge — 2026-12-31

Independent critical re-judge (did not sculpt). Read repo `SKILL.md`,
building `README.md`, prior stage-3 judge above, and compared
`render.png` (SE: south front + east side) against the evidence in the
Wyoming NPS cache. That evidence is still **weak**: the NPS nomination
is not digitized and the cache's only Weston file,
`100008513-tetontrust.jpg`, is a Cloudflare block page (HTML), not a
photo — re-verified this round. Judged against the README's
substitute-source summary only (1936 one-story log cabin, porch, white
trim by c.1950, later garage, Healthy Being at 165 E. Broadway) and
labelled inferred, not photo-reviewed.

Verification: `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`d1746f5aa6bcb7f7fa9320fc66e3e32d6afb911fb95d048f9918996d5f474053`, both;
stage-3 hash differs). footprintProblem: `none`.

## Scores (0–5)

| Category | Stage 3 | Stage 5 |
|---|---:|---:|
| Massing / roof | 3.0 | 3.0 |
| Openings / bays | 2.5 | 2.5 |
| Features | 2.5 | 2.5 |
| Materials / color | 3.0 | 3.5 |
| Footprint fit | 3.0 | 3.0 |
| **Mean** | **2.80** | **2.90** |

**Verdict: HELD — below pass bar (mean ≥3.5, no category <3, footprint
≥3); ship with quality noted, iterate. Weak evidence blocks a pass.**

## Evidence / largest fixes

1. **No verifiable photo/nomination evidence (largest fix, unchanged).**
   Stage 5 correctly refused to invent massing/openings/porch changes.
   Openings, porch extent, door position and the rear north-east
   addition remain inferred from cabin form alone. Obtain a real
   exterior photo set (and replace the Cloudflare-HTML cache file) or
   the digitized nomination, then re-judge. This must not pass on
   plausible appearance alone.
2. **White trim fix landed.** Pale surrounds on south/east openings,
   porch fascia/rail and eave trim now read, matching the documented
   white trim added by c.1950. This is the only score change.
3. **Porch/front composition still partial and unverified.** Porch deck,
   posts and rail cover only part of the south front and the roof plane
   dominates the elevation; substitute sources call the porch a defining
   element. East-gable purlin tabs read as dark blocks on the gable.
   Verify porch extent/depth and bay rhythm from a photo before
   rebuilding.
4. **Footprint fit 3.0:** identity remains convincing (second candidate
   181.1 m², 13.5 m from NRHP point, name/address/occupant converge on
   Healthy Being, 165 E. Broadway; neighbouring cabin rejected), but
   modelling the cabin in the outline's south strip with a NE rear
   addition, and whether the later garage is inside the outline, are
   still estimates.

## Regression check

No regression versus stage 3: geometry/openings were deliberately not
changed without evidence, and the strengthened white trim is documented.
No complexity was added. The blocker is evidence, not deterioration.
