---
nrhp_ref: '76001200'
name: Harwood Foundation
state: new-mexico
county: taos
city: Taos
address: LeDoux St.
gers_id: ced50e1c-808c-46b4-8413-cb9364aea367
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.57730697
lat: 36.40568129
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001200
sculpt: sculpt.py
anchor:
  lon: -105.57730697
  lat: 36.40568129
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d000000c950ba99f6645ac0b02ab121ee3342404b6b1d66f9645ac0ce154acbed33424075d65d8ff8645ac09c7cc4f9e5334240e3738291f2645ac0e3fa777de63342407e384888f2645ac08f0a52dfe8334240306a5265f3645ac00c885ae4e83342400619b787f3645ac0a5886764eb334240a8e507aef2645ac09fb18a92eb33424042aacda4f2645ac046240a2deb3342402b99ad06f2645ac0bd9c233ceb3342404ffc6200f2645ac093a7aca6eb334240d89dee3cf1645ac0879dcebaeb334240b43a3943f1645ac022d225d2ec33424092b245d2ee645ac087698423ed334240fddb65bfee645ac07cf54c8aea3342400a319754ed645ac05edca1bcea3342409270c6d5ed645ac0071c53c1f2334240278925e5ee645ac007ee409df23342404aecdadeee645ac0314514eef0334240fc5f64b8f0645ac0ccadb59cf0334240fc5f64b8f0645ac073203537f03342405b931392f1645ac0f06f2b18f03342401f0599aef1645ac0f640d076f1334240a0617b77f5645ac0baccfadef03342407cfec57df5645ac07925242df033424047ba55c6f5645ac0fca71b28f033424047ba55c6f5645ac0d9ebdd1fef33424076525f96f6645ac05036e50aef334240c950ba99f6645ac0b02ab121ee334240
  bbox:
  - -105.5777221
  - 36.4054558
  - -105.5769855
  - 36.4058458
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001200 — Harwood Foundation

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Harwood Foundation, Ledoux St: large adobe complex, unusual second story for Taos, Pueblo/Spanish Colonial combination; 1916 south facade one-story flat-roof adobe plastered brown, later second story, east one-story addition, Casa de Alcalde with second story, library/auditorium, canales through firewall, courtyard with high adobe wall. Photos viewed: Casa de Alcalde foreground + library/auditorium, east end of main building with balcony.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `ced50e1c-808c-46b4-8413-cb9364aea367` v2, score 104.1, dist 0.0 m,
area 1605.5 m², name Harwood Museum of Art, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.56 'Harwood Museum of Art'"].
Top candidate score104.1 point-in-footprint, name 'Harwood Museum of Art' - name convergence; area1605.5m2 merged museum complex incl. additions/courtyard, larger than historic core.
Anchor = footprint ring vertex-mean (-105.57730697, 36.40568129), never the NRHP point
(-105.57714856699994, 36.40571865600003).
Footprint problem: merged museum complex footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 65.90×37.43 m plan on footprint axes
   (u at 191.2°, front at +v), flat roof, eave 3.6 m / total 7.4 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 3.6 m / total 7.4 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

East museum + second story, Casa de Alcalde + upper, library/auditorium as separate stepped volumes; courtyard carved; balcony attached with columns/rail; upper windows on upper-volume faces, ground openings on footprint edges. Remaining: internal splits inferred from merged outline.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Merged shell demoted to a low outline wall; museum/second-story, Casa de Alcalde and library/auditorium separated by gaps around a light courtyard, parapets instead of roof slabs, enlarged windows/door proud on the actual south faces of each volume, balcony with beam, columns and rail attached to the east block, firewall parapet steps and canales; stucco with explicit baseColorFactor. Internal volume splits inside the merged complex footprint are inferred placement, not documented fact. Remaining: merged footprint.
