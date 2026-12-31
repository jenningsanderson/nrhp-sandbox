---
nrhp_ref: 80002470
name: Rainier Brewing Company Bottling Plant
state: nevada
county: washoe
city: Reno
address: 310 Spokane St.
gers_id: eae5051e-9d30-4422-8982-9432cba86a53
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.80032060555556
lat: 39.53157445
eave_height_m: 7.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002470.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002470.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002470
anchor:
  lon: -119.80032060555556
  lat: 39.53157445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000000eb0a07a35f35dc019dbb5ce09c44340e444605136f35dc00a4966f50ec44340f5eb980439f35dc0d54f49e70dc44340183845ec38f35dc0581af8510dc443407dc96bca3af35dc047f7bd970cc443409be216983af35dc0bfd133620bc44340dce8adcb3af35dc0cbdb114e0bc443408977256e3af35dc01ffa491009c44340e30ade4639f35dc05a400d8409c443407eb89a2b39f35dc03d13f5dd08c443409642209738f35dc05bb6d61709c44340dd369dae38f35dc0ef2df6a809c443408ac5145138f35dc0ef5b08cd09c4434090ca034738f35dc0e9faf48e09c443400dbed5df37f35dc0d1e638b709c443404f6848cb37f35dc09ca5643909c44340deb53aef35f35dc01909c8f209c44340267ca5e235f35dc031ef71a609c443400eb0a07a35f35dc019dbb5ce09c44340
  bbox:
  - -119.8004636
  - 39.5315206
  - -119.8001391
  - 39.5317065
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002470 — Rainier Brewing Company Bottling Plant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1905 brick bottling plant graduated two-story front to low rear storage shed, main section ~35x70 ft, segmental arches, stringcourses/banded second floor, flat roof low parapet with corbeling, two-story brick chimney north side, one-story rear half metal roof, loading platforms N/S (Section 7; photo looking ENE).

Cache: `cache-tranche2-5b/80002470-Text.pdf`, `80002470-Photos.pdf`, `80002470-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 37.0, 3.0 m, 384 m2 (includes rear shed/platforms; model main graduated block). Anchor = footprint ring vertex-mean (-119.8003206, 39.5315745),
never the NRHP point. Footprint 384 m2, score 37.0, dist 3.0 m,
Overture name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 3 front bays, 5 side/rear bays, 2 floor(s),
   arch openings, features ['parapet', 'bands', 'chimney', 'rearwing'].
3. Materials/refinement: palette/texture (brick), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 7.0 m, total 7.6 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 2.8302881717681885 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge. See `JUDGE.md`.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 2.5/3/2.5/3/2 = 2.60 HELD. Largest discrepancy: Full 2-story 21x27m slab + rear wing vs documented 35x70ft graduated front/rear; quoins/scroll/brackets undocumented.
Fix: Rebuilt documented plan: 2-story front half, 1-story rear metal shed, rear shed, north chimney, loading platforms, banded stringcourses, corbelled parapet; generic quoins/scroll removed.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).
