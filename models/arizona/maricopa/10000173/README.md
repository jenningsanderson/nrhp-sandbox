---
nrhp_ref: '10000173'
name: Kerr, Louise Lincoln, House and Studio
state: arizona
county: maricopa
city: Scottsdale
address: 6110 N. Scottsdale Rd.
gers_id: 4c5be453-8db8-4f97-bc80-6d9ce78cb0e2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9284806
lat: 33.52795176
eave_height_m: 3.8
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000173.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000173.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000173
sculpt: sculpt.py
anchor:
  lon: -111.9284806
  lat: 33.52795176
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000076638bee6afb5bc00b13fc2598c340403953d7906efb5bc0d084814298c3404003ca4ba36efb5bc08619bf9591c34040abcfd5566cfb5bc05062218491c340409faeee586cfb5bc08c0a41b390c3404052e630a96bfb5bc00f8d38ae90c34040abe97aa26bfb5bc044520b2593c340408ebc62fc6afb5bc0c7d4022093c3404076638bee6afb5bc00b13fc2598c34040
  bbox:
  - -111.9286278
  - 33.5278528
  - -111.9284016
  - 33.5280841
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000173 — Kerr, Louise Lincoln, House and Studio

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

Louise Lincoln Kerr House and Studio, Spanish Colonial Revival adobe, one-story, curved red clay tile parapet/roof trim, covered porches hand-hewn log posts, vigas, oversized wood lintels, studio performance venue expanded 1969 with covered porches. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `4c5be453-8db8-4f97-bc80-6d9ce78cb0e2` v2, score 18.7, dist 21.3 m,
area 454 m², Overture height 3.307683229446411, name None.
identity_held assumptive <=25m; chosen larger low 454m2 studio mass (5,827 sq ft studio) over 214m2 14.6m-tall candidate rejected as wrong/merged; house not separately modelled
Anchor = footprint ring vertex-mean (-111.92848060, 33.52795176), never the NRHP point [-111.92839200399999, 33.52766544900004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.3×20.6 m frame at 89.0°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.82, 0.68, 0.5, 1] texture stucco; roof [0.6, 0.29, 0.19, 1]. Eave 3.8 m / total 5.2 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: mega-hip removed: flat adobe block behind stepped curved clay-tile parapet, tile hip only on east studio, covered porch attached with log posts/vigas/oversized lintels (identity cap unchanged). Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 10000173 Kerr House and Studio

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: assumptive studio-only identity caps footprint; a single mega-hip tile roof replaces the curved clay-tile parapet/flat studio form
footprintProblem: none

Evidence: Spanish Colonial Revival adobe house+studio, one storey, curved red clay tile parapet coping, clay tile only on original east studio portion, covered porches with hand-hewn log posts, vigas, oversized wood lintels; house not separately modelled. Renders: one huge red hip roof over a pale rectangle, long thin porch slab on thin columns detached along bbox edge, tiny viga ticks, bowtie windows. No curved parapet, no log posts/lintels, no house/studio distinction. Adobe/stucco+tile palette partly right; renderer ignores TEXTURE.

Regression/detail: candidate == stage-3. Assumptive <=25m, larger low mass chosen, cap applied. Bbox openings, bowties, roof form wrong, porch offset, defining curved parapet/vigas/log posts absent or token.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: assumptive studio-only identity caps footprint and the house is not separately modelled; pale flat roof dominates
footprintProblem: none

Mega-hip removed: flat adobe block behind a stepped curved clay-tile parapet, tile hip only on the east studio, covered porch attached with log posts, vigas and oversized lintels, regular strip openings. Curved parapet reads as stepped coping and the pale inset flat roof is the largest plane in both views. Adobe/tile palette partly right, texture ignored. Regression vs stage-3: wrong roof form, bowties and detached porch fixed, no evidenced feature deleted; identity cap unchanged. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
