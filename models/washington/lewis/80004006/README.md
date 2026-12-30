---
nrhp_ref: '80004006'
nrhp_refs_all:
- '80004006'
name: Olympic Club Saloon
state: washington
county: Lewis
county_slug: lewis
city: Centralia
address: 112 N. Tower St.
gers_id: 7b3ff8da-96fd-4ef9-a862-6fb4614f1e8c
status: held
publishable: false
held_reason: 'Footprint fit 2.0: merged block footprint far larger than saloon; ships held, quality noted.'
lon: -122.9536954
lat: 46.7166019
eave_height_m: 6.5
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004006.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004006.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004006
quality:
  verdict: HELD
  score: 3.1
  mean: 3.1
  held_reason: 'Footprint fit 2.0: merged block footprint far larger than saloon; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 2004 m2 merged downtown block vs 30x90 ft saloon; Neon/pediment lettering not fabricated
  gaps_count: 2
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.1
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.1
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10;
    largest fix: parapet sign band weak; added band (lettering not fabricated), storefront rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/lewis/index.yaml
model_file: models/washington/lewis/80004006/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 80004006 — Olympic Club Saloon

112 N. Tower St., Centralia, Lewis County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.10. GERS `7b3ff8da-96fd-4ef9-a862-6fb4614f1e8c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9536954, 46.7166019); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Olympic Club saloon single-story dark clinker brick 30 ft wide 90 ft deep L rear room, decorative brick parapet stucco pediment fan ornament scrollwork, neon sign perpendicular, awning/marquee fenestration; footprint huge merged block.

Photo status: Photos p.1 viewed: west facade east, parapet pediment, storefront/awning, sign.

Footprint: Overture 2026-12-16.0, 72.2 x 34.4 m UV plan, fill 0.81, area 2004 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: parapet sign band weak; added band (lettering not fabricated), storefront rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.0: merged block footprint far larger than saloon; ships held, quality noted.

## Gaps / inferred / unseen

- Footprint 2004 m2 merged downtown block vs 30x90 ft saloon
- Neon/pediment lettering not fabricated
