---
nrhp_ref: '80004007'
nrhp_refs_all:
- '80004007'
name: Columbia River Quarantine Station
state: washington
county: Pacific
county_slug: pacific
city: Knappton
address: SW of Knappton on WA 401
gers_id: 82fe98bf-6137-4774-adcd-7018aa8c6aaf
status: finished
publishable: true
held_reason: null
lon: -123.8297873
lat: 46.270968
eave_height_m: 3.0
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004007.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004007.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004007
quality:
  verdict: finished
  score: 4.02
  mean: 4.02
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.5
    materials: 3.7
    footprint: 5.0
    mean: 4.02
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/pacific/index.yaml
---

# 80004007 — Columbia River Quarantine Station

SW of Knappton on WA 401, Knappton, Pacific County, Washington.

Status **finished**. GERS `82fe98bf-6137-4774-adcd-7018aa8c6aaf` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -123.8297873, 46.2709680. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Form No. 10-300 (Rev. 10-74) UNITED STATES DEPARTMENT OF THE INTERIOR NATIONAL PARK SERVICE NATIONAL REGISTER OF HISTORIC PLACES INVENTORY - NOMINATION FORM SEE INSTRUCTIONS IN HOWTO COMPLETE NATIONAL REGISTER FORMS TYPE ALL ENTRIES -- COMPLETE APPLICABLE SECTIONS | NAME HISTORIC Columbia River Quarantine Station AND/OR COMMON Knappton Cove Camp LOCATION S'W u /(,„ t-4- STREET & NUMBER Star Route Naselle _NOT FOR PUBLICATION CITY. Bonker STATE CODE COUNTY CODE Washington 98638 Pacific CLASSIFICATION CATEGORY OWNERSHIP STATUS PRESENT USE —DISTRICT —PUBLIC X ^-OCCUPIED _AGRICULTURE —MUSEUM X_BUILDING(S) ^.PRIVATE —UNOCCUPIED —COMMERCIAL _PARK —STRUCTURE —BOTH —WORK IN PROGRESS —EDUCATIONAL JCPRIVATE RESIDENCE —SITE PUBLIC ACQUISITION ACCESSIBLE —ENTERTAINMENT —RELIGIOUS —OBJECT _IN PROCESS —YES: RESTRICTED —GOVERNMENT —SCIENTIFIC —BEING CONSIDERED —YES: UNRESTRICTED —INDUSTRIAL —TRANSPORTA
- Specified form: 1 stories, hip roof, clapboard walls, eave 3.0 m, peak 5.9 m, features [].
- Footprint local 23.3x9.2 m, area 214 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 1 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: clapboard texture, foundation. Judge (same-agent) scores mean 3.9, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.02.

Verdict: PASS (mean 4.02, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
