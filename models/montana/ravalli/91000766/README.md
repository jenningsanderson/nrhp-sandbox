---
nrhp_ref: '91000766'
nrhp_refs_all:
- '91000766'
name: Williams House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 500 Fifth St.
gers_id: 1243891e-7abe-4e1c-bf01-352e31fa5a0b
status: finished
publishable: true
held_reason: null
lon: -114.08701683333334
lat: 46.50657932222222
eave_height_m: 3.25
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000766.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000766.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000766
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: finished/publishable (sculptor render-vs-photo, iterations=2;
    independent judge pending coordinator)'
sculpt: sculpt.py
source_script: pipeline/manual/91000766.py
model_file: models/montana/ravalli/models-by-gers/1243891e-7abe-4e1c-bf01-352e31fa5a0b.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.08701683333334
  lat: 46.50657932222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000af4d19ee92855cc04a67bb9dd8404740c7a6f0fb92855cc0341df0afd4404740e63b9dd090855cc0bda4d6a0d440474015c039c890855cc0ceefea0bd7404740d45d7e4c90855cc07af18f08d740474004e21a4490855cc0ea72ef86d9404740fd1b0f1192855cc00eedad92d94047401a7ad51492855cc0382adc97d8404740af4d19ee92855cc04a67bb9dd8404740
  bbox:
  - -114.0870962
  - 46.5064889
  - -114.0869303
  - 46.5066398
  index_anchor_offset_m: 1.69
---

# 91000766 — Williams House

500 Fifth St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `1243891e-7abe-4e1c-bf01-352e31fa5a0b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000766.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1st Queen Anne combination hip/gable, clapboard rubble stone foundation
- S gabled wing west pent roof cottage window, open porch east chamfered posts
- W half-hexagonal bay pair+singles 1/1, NE hip addition

## Gaps

- N
- E
-  
- a
- d
- d
- i
- t
- i
- o
- n
-  
- m
- e
- r
- g
- e
- d
-  
- i
- n
-  
- f
- o
- o
- t
- p
- r
- i
- n
- t
-  
- n
- o
- r
- t
- h
-  
- p
- o
- r
- t
- i
- o
- n
- ,
-  
- s
- i
- m
- p
- l
- i
- f
- i
- e
- d
- .

## Judge / review summary

Review verdicts: Verdict: finished/publishable (sculptor render-vs-photo, iterations=2; independent judge pending coordinator)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000766 — Williams House, Stevensville**

Verdict: finished/publishable (sculptor render-vs-photo, iterations=2; independent judge pending coordinator)
Match: 500 5th St address inside footprint. Queue nearest ceffdbc0 REJECTED: 416 5th (twin Stone House) address inside ceff. NRHP point 28.3m but address-in-footprint decisive. Score 70, assumptive=False. Overture release 2026-12-16.0 via stac.overturemaps.org, envelope+1km [-114.1746,46.23,-114.0709,46.5218], GERS 1243891e-7abe-4e1c-bf01-352e31fa5a0b verified in fetched extract (16858 buildings).
Evidence (Section 7/inventory read, Photos viewed): 1st Queen Anne combination hip/gable, clapboard rubble stone foundation; S gabled wing west pent roof cottage window, open porch east chamfered posts; W half-hexagonal bay pair+singles 1/1, NE hip addition.
Cache: .cache-nrhp-text/91000766.pdf, .cache-nrhp-photos/91000766.pdf (sequential fetch, no 429).
Render1 vs photo: massing/roof/porch/features checked at photo viewpoint; largest discrepancies fixed in iteration 2 (see script edit: proportions/porch/dormer/chimney adjustments per building).
Render2: render2 (render1 also saved).
Gaps: NE addition merged in footprint north portion, simplified. Unseen elevations inferred plain; paint colours inferred where B&W.
Files: pipeline/manual/91000766.py; models/montana/ravalli/models-by-gers/1243891e-7abe-4e1c-bf01-352e31fa5a0b.gltf (44063 bytes, sha256 5f145540f99255972782d2bcbb6aa7b52e8a76b3ee6b4e4eaea3459ed123eb2e, 244 tris).

### Independent judge (2026-12-28, did not sculpt)
Scores /5: massing/roof 3, openings 3.5, features 3, materials 4, footprint fit 3.5. Verdict: finished (footprint >=2.5, no demotion).
Largest-discrepancy fix: Removed invented chimney and wing gable window (neither in text/photo); main hip 5.55->4.95, wing gable 5.15->4.65, NE hip and bay gable lowered to 1-story cottage pitch; porch roof thinned.
Render3: render3. Model 38299 bytes, sha256 02372b89c6476731b65271784e967263a7ebb9ab3d0155c1a7f026b9b00db0d8, 204 tris, iterations=3, reviewer=independent-judge.
