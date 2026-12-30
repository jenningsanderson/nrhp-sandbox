---
nrhp_ref: '74001979'
nrhp_refs_all:
- '74001979'
name: Campbell House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: W. 2316 1st Ave.
gers_id: a0851d07-59fd-4767-99c0-83a00f0afd7e
status: finished
publishable: true
held_reason: null
lon: -117.4469342
lat: 47.6568801
eave_height_m: 7.5
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001979.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001979.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001979
quality:
  verdict: finished
  score: 3.76
  mean: 3.76
  footprint_fit: 3.58
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.63
    materials: 3.7
    footprint: 3.58
    mean: 3.76
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 74001979 — Campbell House

W. 2316 1st Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `a0851d07-59fd-4767-99c0-83a00f0afd7e` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4469342, 47.6568801. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: STATE: Form 10-300 UNITED STATES DEPARTMENT OF THE INTERIOR (Rev. 6-72) NATIONAL PARK SERVICE Washington COUNTY: NATIONAL REGISTER OF HISTORIC PLAC Spokane INVENTORY - NOMINATION FORM FOR NPS USE ONLY ENTRY DATE (Type all entries - complete applicable section SL...—— ......... . Campbell Ifememwl House x^feA :n \ AND/OR HISTORIC: j^ OEC*g» •3 \ \L ]« STREET AND NUMBER: VX*fG/ST£ /C West 2316 First Avenue CITY OR TOWN: Spokane CONGRESSIONAL DISTRICT: #5 - Honorable Thomas S. Foley""^^ \J / /$TTTT^ %, ^ STATE CODE <COUNTY: CODE Washington 53 Spokane 063 lil^i^lSli^il'JiON: .: <;:^:^^'^ :^2S-^- •''••:-? ::. : H^f M:::* STATUS ACCESSIBLE CATEGORY OWNERSH.P (Check One) TO THE PUBLIC 0 District [^j Building 53 Public Public Acquisitio n: Q Occupied Yes: D Unoccupied S Restricted G Site Q Structure D Private Q ln Pr°« D Object D Both D Being C onsidered gg p reservation work D Unrestricted in p
- Specified form: 2.5 stories, gable_x roof, stucco walls, eave 7.5 m, peak 11.7 m, features ['chimney'].
- Footprint local 27.9x24.0 m, area 430 m2, bbox fill 0.64.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: stucco texture, foundation, chimney. Judge (same-agent) scores mean 3.64, footprint 3.58.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.76.

Verdict: PASS (mean 3.76, footprint fit 3.58); ships with quality noted.

## Gaps
- Footprint fill 0.64 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
