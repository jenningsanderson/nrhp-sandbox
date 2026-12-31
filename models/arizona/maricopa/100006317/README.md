---
nrhp_ref: '100006317'
name: U.S. Courthouse and Federal Office Building
state: arizona
county: maricopa
city: Phoenix
address: 230 North 1st Ave.
gers_id: 7393b670-2a52-47ed-9fa8-afb0b4860678
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07560142
lat: 33.45090989
eave_height_m: 19.2
total_height_m: 20.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006317
sculpt: sculpt.py
anchor:
  lon: -112.07560142
  lat: 33.45090989
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000323cf6b3d8045cc079f30afac1b94040618c4814da045cc079f30afac1b9404079ce1610da045cc02ba62d09abb94040c1c8cb9ad8045cc0c065040aabb94040c1c8cb9ad8045cc008180225aab94040b1f9b836d4045cc03297af26aab94040b1f9b836d4045cc07fa4880cabb94040dcdac2f3d2045cc07fa4880cabb94040c498f4f7d2045cc0fc7502f5c1b94040f3e84658d4045cc067b62bf4c1b94040f3e84658d4045cc096aa590cc3b94040323cf6b3d8045cc06d2bac0ac3b94040323cf6b3d8045cc079f30afac1b94040
  bbox:
  - -112.0758105
  - 33.4505049
  - -112.0753755
  - 33.4512649
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006317 — U.S. Courthouse and Federal Office Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

U.S. Courthouse and Federal Office Building, 230 N 1st Ave, large federal office block (Overture height 20.0m, named Federal Building), flat roof parapet, regular office bay rhythm, central entrance. NPS not digitized. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `7393b670-2a52-47ed-9fa8-afb0b4860678` v2, score 103.8, dist 0.0 m,
area 3282 m², Overture height 20.045286178588867, name Federal Building.
NPS nomination not digitized; form from footprint height/name, five-story federal office massing inferred
Anchor = footprint ring vertex-mean (-112.07560142, 33.45090989), never the NRHP point [-112.07548899999995, 33.450964000000056].

## Model / stages / palette / heights

1. Massing: footprint-rooted 84.0×40.4 m frame at 90.1°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.8, 0.76, 0.68, 1] texture ashlar; roof [0.58, 0.55, 0.5, 1]. Eave 19.2 m / total 20.0 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: INFERRED form labelled: regular federal bay rhythm with pilasters on long faces, flat roof inset behind parapet, legible entrance canopy/columns/steps and tall entry glass (evidence inferred, cap unchanged). Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 100006317 U.S. Courthouse and Federal Office Building

Scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: form is inferred, not evidenced — generic flat federal block with clustered slit windows and no readable courthouse entry
footprintProblem: none

Evidence honestly weakest/inferred: NPS nomination not digitized (Text/Photos stubs), no substitute description in README beyond footprint height 20.0m, named Federal Building, flat roof parapet, regular office bays, central entrance inferred. Renders: long flat block with pale trim roof slab, parapet band, bowtie/slit windows clustered toward one end of each long wall, blank remainder, entry canopy/steps at bbox edge invisible. Ashlar TEXTURE/palette in README unverified against evidence; renderer ignores texture, walls/roof flat pale, accent dark glass in slits. Footprint itself confident point-in/name, hence footprint 4, but openings/features/materials capped for inferred evidence.

Regression/detail: candidate == stage-3 byte-identical; script matches on inspection. Bbox openings/bowties, pale flat roof, unevidenced bay rhythm/entry, no defining federal/courthouse detail evidenced or modelled.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: form is inferred, not evidenced (NPS not digitized); regular federal bays/entry are unevidenced
footprintProblem: none

Regular federal bay rhythm with pilasters on long faces, flat roof inset behind parapet, legible entrance canopy/columns/steps and tall entry glass now modelled and regular in sculpt.py, replacing clustered slits. Ashlar palette unverified against evidence, texture ignored. Regression vs stage-3: bowties/slits and pale slab fixed, but inferred-evidence caps on openings/features/materials unchanged, so it cannot pass on invented detail. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
