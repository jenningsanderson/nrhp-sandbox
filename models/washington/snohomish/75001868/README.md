---
nrhp_ref: '75001868'
nrhp_refs_all:
- '75001868'
name: Everett Carnegie Library
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: 3001 Oakes Ave.
gers_id: 9fb71895-fde7-475e-9f8b-195c57dc4839
status: finished
publishable: true
held_reason: null
lon: -122.2039369
lat: 47.9777247
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001868.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001868.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001868
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Semicircular rear bay is in footprint polygon but roofed as hip over main rect; Attic/entablature
    simplified; Basement mostly below grade on west, shown as foundation
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: portal/keystone emphasis weak; added sign/frieze band at entablature line (no lettering), arcade
    rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/75001868/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 75001868 — Everett Carnegie Library

3001 Oakes Ave., Everett, Snohomish County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `9fb71895-fde7-475e-9f8b-195c57dc4839`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2039369, 47.9777247); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: One story on high basement (two-story equivalent), 72 ft facade x 48 ft sides + semicircular east rear bay, buff brick, hipped red clay tile roof, arcades of three tall round-arch windows either side of round-arch portal, keystone, double door with transom, ramp steps.

Photo status: Photos p.1 viewed: symmetrical buff front, triple arches flanking centre portal/stair, hipped tile roof.

Footprint: Overture 2026-12-16.0, 23.0 x 23.0 m UV plan, fill 0.91, area 478 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: portal/keystone emphasis weak; added sign/frieze band at entablature line (no lettering), arcade rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Semicircular rear bay is in footprint polygon but roofed as hip over main rect
- Attic/entablature simplified
- Basement mostly below grade on west, shown as foundation
