---
nrhp_ref: '100004509'
name: Jefferson Hotel
state: arizona
county: maricopa
city: Phoenix
address: 101 S. Central Ave. (1 E. Jefferson St.)
gers_id: 1cc9c3fe-c137-4e7f-bc9c-c21241cf330b
overture_version: 2
status: finished
held_reason: null
lon: -112.07360133
lat: 33.44686304
eave_height_m: 24.5
total_height_m: 25.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004509.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004509.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004509
sculpt: sculpt.py
anchor:
  lon: -112.07360133
  lat: 33.44686304
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006765fb90b7045cc01f6ee23f38b9404090cd9f80b7045cc03d563a692bb9404080f854a9b4045cc03d563a692bb94040b598e9a8b4045cc0b4b4ae2c2cb9404027de019eb4045cc0019deee137b940405c7e969db4045cc05a2a6f4738b940406765fb90b7045cc01f6ee23f38b94040
  bbox:
  - -112.073704
  - 33.4466373
  - -112.0735239
  - 33.44703
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004509 — Jefferson Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

Jefferson Hotel 1915 six-story rectangular flat-roofed Neoclassic, cream brick, brick pilaster bays paired windows, cartouches, projecting cornices above fifth story and roofline, retail base storefronts. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `1cc9c3fe-c137-4e7f-bc9c-c21241cf330b` v2, score 90.0, dist 0.0 m,
area 712 m², Overture height 28.1, name Barrister Building.
Point-in-footprint / score>=34 with margin over next candidate.
Anchor = footprint ring vertex-mean (-112.07360133, 33.44686304), never the NRHP point [-112.07358799999997, 33.44680900000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.7×43.4 m frame at 0.3°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.84, 0.76, 0.62, 1] texture brick; roof [0.6, 0.56, 0.5, 1]. Eave 24.5 m / total 25.6 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: flat roof inset behind parapet/cornice, pilaster paired bays west+north with central projection, cartouches under cornice, storefront base with transoms, plain south/east sparse windows, no bowties. Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 100004509 Jefferson Hotel

Scores: 4/2/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: paired pilaster bays, cartouches and storefront base are absent; bowtie windows cluster on bbox walls including the plain south/east elevations
footprintProblem: none

Evidence/photo in Text: 1915 six-storey rectangular flat-roof Neoclassic, cream/light brick, brick pilasters separating paired windows, slight central-bay projection west, north matches west, cartouches under projecting cornice above fifth story, console-bracket roofline cornice, retail base with storefronts/transoms; south/east largely unadorned. Renders: six-storey flat block and height are right, cornice bands present, but pale trim flat-roof slab, pilaster boxes on one facade only and invisible at render scale, windows are small bowties in uneven clusters on multiple walls, no paired-bay rhythm, no central projection, no storefront base. Cream brick palette in README; renderer ignores brick TEXTURE, walls flat pale, accent dark glass.

Regression/detail: candidate == stage-3 byte-identical; script matches on inspection. Confident point-in/name footprint. Bbox openings/bowties, pale flat roof, defining pilasters/cartouches/storefront absent.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: cartouches and pilasters are small at render scale; pale inset flat roof
footprintProblem: none

Six-storey flat block with roof inset behind parapet/cornice, pilaster paired bays west+north with central projection, cartouches under the cornice, storefront base with transoms, plain south/east with sparse windows. Openings regular paired strip panels in sculpt.py, no bowties. Cream brick palette in README, brick texture ignored. Regression vs stage-3: clustered bowties, pale slab and missing pilaster/storefront rhythm fixed, no evidenced feature deleted. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 met.
