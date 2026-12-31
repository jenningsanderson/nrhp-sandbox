---
nrhp_ref: 82003258
name: MacKay School of Mines Building
state: nevada
county: washoe
city: Reno
address: University of Nevada, Reno campus
gers_id: afa66ece-2473-4241-8674-2bfd313f0363
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.81447685
lat: 39.539361485
eave_height_m: 8.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003258.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003258.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003258
anchor:
  lon: -119.81447685
  lat: 39.539361485
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000000679e2de21f45dc0c11a67d311c543401104238a24f45dc0331e00cc10c54340eee8240024f45dc0cf9211610dc54340cacd267623f45dc0d7474cf509c54340ee5eee9323f45dc0488d64ea09c543407d4a84fc22f45dc0d96d612706c543402436696421f45dc0a9a10dc006c54340c65eded220f45dc0744694f606c543401f4b1fba20f45dc0e5d3635b06c543406da34b4920f45dc04a3db08806c5434049e4710720f45dc068b27f9e06c54340ea680bbe1ff45dc0802260be06c5434002f390291ff45dc06209b5f006c54340ea0f83af1ef45dc05c32d81e07c54340912342c81ef45dc0eaa408ba07c54340bbd39d271ef45dc0c6866ef607c54340d41ba4961cf45dc0d87b968c08c543400f90792e1df45dc0479b994f0cc543404a7a185a1df45dc03b63a93f0cc5434091b0146e1ef45dc097395d1613c543400679e2de21f45dc0c11a67d311c54340
  bbox:
  - -119.8147302
  - 39.5392503
  - -119.8142449
  - 39.539645
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003258 — MacKay School of Mines Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1906 Mackay Mines, front section 40x112 ft two-story, rear 80x110 ft (1926 second stories, copper-sheathed hipped roof), Flemish-bond brick, Indiana limestone, south two-story portico four monumental Tuscan columns + limestone pediment, three 6/6 bays each side of portico, three bays side facades (Section 7; photo view from south).

Cache: `cache-tranche2-5b/82003258-Text.pdf`, `82003258-Photos.pdf`, `82003258-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 104, point-in-footprint, name 'Mackay Mines', 1265 m2 converges 112x120 ft. Anchor = footprint ring vertex-mean (-119.8144769, 39.5393615),
never the NRHP point. Footprint 1265 m2, score 104.0, dist 0.0 m,
Overture name 'Mackay Mines', sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 7 front bays, 3 side/rear bays, 2 floor(s),
   rect openings, features ['portico4p', 'bands', 'steps'].
3. Materials/refinement: palette/texture (brick), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 8.6 m, total 11.2 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 8.3336763381958 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge. See `JUDGE.md`.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 3/3/3/3.5/2.5 = 3.00 HELD. Largest discrepancy: 40x42m slab vs 112x120ft; portico off-centre, bays not 3-each-side, generic quoins/brackets.
Fix: Shrunk to 34x36.6m centred, centred 4-column Tuscan portico/pediment, 3 bays each side + within-portico bays, limestone cornice/foundation, copper hip.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).
