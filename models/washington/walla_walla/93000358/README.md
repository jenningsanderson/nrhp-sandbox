---
nrhp_ref: '93000358'
nrhp_refs_all:
- '93000358'
name: Liberty Theater
state: washington
county: Walla Walla
county_slug: walla_walla
city: Walla Walla
address: 50 E. Main St.
gers_id: 3a6ca225-814c-45a2-a4de-91fad98485b0
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -118.3370033
lat: 46.0675174
eave_height_m: 13.5
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000358.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000358.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000358
quality:
  verdict: HELD
  score: 3.4
  mean: 3.4
  held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Large footprint includes auditorium block; Fanciful terra cotta simplified; Marquee lettering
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
    largest fix: facade pilasters missing; added bay pilasters, marquee/gable unchanged.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/93000358/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 93000358 — Liberty Theater

50 E. Main St., Walla Walla, Walla Walla County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `3a6ca225-814c-45a2-a4de-91fad98485b0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.3370033, 46.0675174); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Craftsman/Moderne theater three-story brick/terra cotta, irregular upper planes fanciful facade, lobby/auditorium/mezzanine/balcony; photo facade east: steep central gable, oriel/balcony windows, storefront/marquee, tile roof accents.

Photo status: Photos p.1 viewed: facade looking east, gabled theater front, marquee.

Footprint: Overture 2026-12-16.0, 53.5 x 38.9 m UV plan, fill 0.93, area 1937 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: facade pilasters missing; added bay pilasters, marquee/gable unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Large footprint includes auditorium block
- Fanciful terra cotta simplified
- Marquee lettering not fabricated
