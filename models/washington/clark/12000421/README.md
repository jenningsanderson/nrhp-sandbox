---
nrhp_ref: '12000421'
nrhp_refs_all:
- '12000421'
name: Kiggins Theater
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 1011 Main St.
gers_id: a1f919af-beb5-4663-8965-d9823238e958
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.6712908
lat: 45.6292422
eave_height_m: 10.5
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000421.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000421.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000421
quality:
  verdict: HELD
  score: 3.4
  mean: 3.4
  held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Photos not digitized; Auditorium/lobby parapet levels simplified to one eave; Marquee lettering
    not fabricated
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.4
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40;
    largest fix: full-height storefront pilasters missing; added bay pilasters, marquee unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/12000421/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 12000421 — Kiggins Theater

1011 Main St., Vancouver, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `a1f919af-beb5-4663-8965-d9823238e958`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6712908, 45.6292422); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Art Deco/Moderne two-story theater, nearly square L footprint built to corner by one-story retail, flat roof low parapet at three levels, four storefronts defined by full-height pilasters cast-stone bases to parapet, angled storefront/transom, triangular marquee sign, concrete/stucco/terra cotta/brick.

Photo status: Photos PDF not digitized; text-only label, S7 used.

Footprint: Overture 2026-12-16.0, 30.9 x 35.2 m UV plan, fill 0.64, area 696 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: full-height storefront pilasters missing; added bay pilasters, marquee unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Photos not digitized
- Auditorium/lobby parapet levels simplified to one eave
- Marquee lettering not fabricated
