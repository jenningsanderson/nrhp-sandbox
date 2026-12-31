---
nrhp_ref: '94001388'
name: Zion African Methodist Episcopal Church
state: delaware
county: kent
city: Camden
address: Center St.
gers_id: c1be58f6-f72b-40ca-b8ef-62d8d463a627
overture_version: 2
status: finished
lon: -75.55113364285715
lat: 39.11718052857143
eave_height_m: 3.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001388.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001388.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001388
anchor:
  lon: -75.55113364285715
  lat: 39.11718052857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000059f6c9f646e352c08a31fa1bfe8e43402445645845e352c090508e5dfd8e434018552bb844e352c0b2eceea6008f4340ad9e382545e352c000146dd8008f4340dd0bcc0a45e352c0ed8ed662018f43407d73243c46e352c00589edee018f434059f6c9f646e352c08a31fa1bfe8e4340
  bbox:
  - -75.5512063
  - 39.1171071
  - -75.5510693
  - 39.1172465
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001388 — Zion African Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Evidence: NPS Text Sec.7 + Photos pp.1,3 viewed. 1845/rebuilt 1889 one-story Classical Revival frame church 28'3 wide x 36'2 long (8.6x11.0m), gable-front facing north, white weatherboard, box cornice with partial returns, covered lunette in front gable, 6/6 coloured-glass sash (east of entrance; west counterpart covered), c.1940 stucco narthex with mimicking gable roof + bathroom addition west of entrance, three 6/6 coloured-glass windows each east/west side, asphalt roof, two interior chimney stacks through east/west roof slopes, brick foundation, painted 'ZION A.M.E. CHURCH' lettering not modelled. MATCH: top candidate, exact Overture name 'Zion A.M.E. Church', religious/church, dist 16.8m, 115.6m2; outline = nave + north narthex/bathroom protrusion. Anchor unverified.
Frame u at -15 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above.

Identity confidence: confident - exact name match, outline decomposes nave+north additions. Chosen GERS c1be58f6-f72b-40ca-b8ef-62d8d463a627 v2,
score 38.3, dist 16.8 m, area 115.6 m2,
Overture height 4.341463565826416, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Zion A.M.E. Church',
evidence ['dist 16.8m', "name-sim 0.61 'Zion A.M.E. Church'"]. NRHP point [-75.55105337299995, 39.11696081300005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.55113364285715, 39.11718052857143), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (weatherboard), trim bands,
   cornices/chimneys/dormers/tower detail as documented; lettering not modelled.

Heights: eave 3.8 m, total 7.4 m. Eave 3.8/ridge 7.2m (Photos, steep gable), chimneys 7.4m, narthex ridge 4.8m; Overture height 4.34m below ridge, not total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.
Render-checked with `pipeline/render_gltf_png.py` against the nomination
photos; the isometric renderer ignores wall texture and shards some
arched/lancet openings.

## Uncertainties

Anchor unverified. See MATCH note in Evidence for footprint decomposition /
reassignment / merged-complex flags where applicable.

## Judge reviews

# Judge — 94001388 Zion African Methodist Episcopal Church (KJ16, separate critical judge, did not sculpt)

Final scores: 4/3.5/3.5/4/4 = 3.8
Verdict: PASS
Largest discrepancy: Partial cornice returns and painted 'ZION A.M.E. CHURCH' lettering are absent, and two rear windows are invented where the nomination is silent.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: One-story gable-front nave at the documented 8.6x11.0 m with steep asphalt gable, c.1940 stucco narthex with mimicking gable plus west bathroom addition, three tall regular 6/6 coloured-glass windows per side, front window east of the entrance, covered lunette arch in the front gable, double doors with steps, box-cornice band, and both chimney stacks through the roof slopes — all as Section 7 and Photos pp.1,3 show. White weatherboard/dark roof/coloured accent palette is correct. The render's clipped side window is renderer triangulation; sculpt.py openings are regular and uniform, no regression. Lettering omission is declared.
Identity: confident — exact Overture name 'Zion A.M.E. Church', dist 16.8 m, outline decomposes cleanly as nave + north narthex/bathroom protrusion.
