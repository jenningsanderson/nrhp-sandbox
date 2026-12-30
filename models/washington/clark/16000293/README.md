---
nrhp_ref: '16000293'
nrhp_refs_all:
- '16000293'
name: Luepke Florist
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 1300 Washington St.
gers_id: 350f7204-19d2-4422-94b7-a6f5d964cd36
status: held
publishable: false
held_reason: 'Footprint fit 2.5: complex two-stage footprint fill 0.54; ships held, quality noted.'
lon: -122.672964
lat: 45.6312382
eave_height_m: 5.6
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000293
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: complex two-stage footprint fill 0.54; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Photos not digitized; Complex fill 0.54, two-stage addition as one mass; Curving display window
    simplified flat; Neon lettering not fabricated
  gaps_count: 4
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.1
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20;
    largest fix: glass-block transom row missing; added transoms over storefronts, display rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/16000293/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 16000293 — Luepke Florist

1300 Washington St., Vancouver, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `350f7204-19d2-4422-94b7-a6f5d964cd36`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6729640, 45.6312382); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Moderne 1.5-story concrete florist built 1937 + c.1945 west addition 106x27 ft, flat asphalt roof, curving angled display window, recessed 1.5-story entrance projecting above roof, central display bay surmounted by nine glass-block windows, entry doors, neon signage (lettering not fabricated).

Photo status: Photos PDF not digitized; text-only label, S7 used.

Footprint: Overture 2026-12-16.0, 31.3 x 25.8 m UV plan, fill 0.54, area 438 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: glass-block transom row missing; added transoms over storefronts, display rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.10.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: complex two-stage footprint fill 0.54; ships held, quality noted.

## Gaps / inferred / unseen

- Photos not digitized
- Complex fill 0.54, two-stage addition as one mass
- Curving display window simplified flat
- Neon lettering not fabricated
