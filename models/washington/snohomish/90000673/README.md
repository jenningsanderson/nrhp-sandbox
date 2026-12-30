---
nrhp_ref: '90000673'
nrhp_refs_all:
- '90000673'
name: Everett Fire Station No. 2
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: 2801 Oakes Ave.
gers_id: 1d203fbb-f699-4c05-aa53-5ed82230868f
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.2039663
lat: 47.9803616
eave_height_m: 7.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000673.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000673.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000673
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
  footprint_mismatch: Front taken as long footprint edge; west short front bays redistributed along long edge; Hose
    tower position approximate in footprint frame; Title lettering not fabricated
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.4
  initial_scores:
    massing: 3.5
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40;
    largest fix: hose-tower openings were blank; added tower windows, apparatus-bay rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/90000673/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 90000673 — Everett Fire Station No. 2

2801 Oakes Ave., Everett, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `1d203fbb-f699-4c05-aa53-5ed82230868f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2039663, 47.9803616); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Two-story Classical Revival fire station, trapezoidal plan 55 ft west front/80 ft north/90 ft south/45 ft rear, buff brick/cast stone, shallow hip red-tile eaves with brackets, four glazed apparatus bays + central door, belt course, flat-arch second windows flanking three round-arch arcade, quoins, frieze title, 10 ft square hose tower at rear south corner.

Photo status: Photos p.1 viewed: west front apparatus bays, north side windows, hip roof, corner tower massing.

Footprint: Overture 2026-12-16.0, 27.9 x 17.9 m UV plan, fill 0.91, area 455 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: hose-tower openings were blank; added tower windows, apparatus-bay rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.0, features 3.5, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Front taken as long footprint edge; west short front bays redistributed along long edge
- Hose tower position approximate in footprint frame
- Title lettering not fabricated
