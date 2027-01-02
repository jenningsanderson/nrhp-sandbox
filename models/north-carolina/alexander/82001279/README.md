---
nrhp_ref: '82001279'
name: Lucas Mansion
state: north-carolina
county: alexander
city: Hiddenite
address: Church St.
gers_id: 4f11f915-6e8f-492d-97dc-bd23bd105107
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.09150136666666
lat: 35.90700585
eave_height_m: 9.6
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001279
sculpt: sculpt.py
anchor:
  lon: -81.09150136666666
  lat: 35.90700585
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003c6876dddb4554c07798405b18f44140cd48731ad84554c06589737918f4414050e27327d84554c0f1796a9a1cf441401e328a8add4554c0b68fcb6e1cf4414000bdba74dd4554c02bd9565815f44140a18ca7d4db4554c0e312ec6415f441403c6876dddb4554c07798405b18f44140
  bbox:
  - -81.0916468
  - 35.9069014
  - -81.0913149
  - 35.9071229
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 77ab2823-cb50-4bfe-b96d-a422043dae6e ncA
  judge_agent: dd416701-3708-4e80-8337-67aa9f04ec3c J1 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001279 — Lucas Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text/Photos in cache-shared are not-digitized placeholders. Substitute NC HPO nomination AX0001 Section 7 read in full via web, no photos viewed: ca.1900-1928 three-story frame Queen Anne house, irregular/cruciform plan, plain weatherboards, brick piers with lattice, two-story wraparound porch completely enveloping all sides (turned posts, scroll brackets, turned-baluster balustrades both levels, spindle frieze first level), complex projecting gables intersecting central hip roof, standing-seam tin roof / tin-shingle porch roof, major 1st + all 3rd windows 1/1 sash with louvered shutters, 2nd + secondary 1st small square high casements shuttered, double French doors centered north and south first level (+ identical above on north), tall interior chimney corbeled cap west hip slope + smaller kitchen flue east. White/light paint inferred (not stated in text extract); core inset from porch footprint and gable positions approximated; SW footprint notch respected with two-block core.

## Match decision

Chosen GERS `4f11f915-6e8f-492d-97dc-bd23bd105107` v4, score 35.6, dist 4.4 m,
area 504.5 m², sources Microsoft ML Buildings. score 35.6, dist 4.4m, area 504.5m2, margin 14.5 over next (21.1, 218.2m2 at 18.9m, rejected: too small for 3-story mansion + enveloping porch, likely neighbouring house). Score>=34 with margin so sculpted; identity confidence moderate (unnamed ML footprint), not flagged identity_held under score rule, judge to verify.
Anchor = footprint ring vertex-mean (-81.09150136666666, 35.90700585), never the NRHP point (-81.09156224499998, 35.907158364000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted form on footprint axes (u at 1.1°), roof per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7 / substitute text.
3. Refinement: cornice/bands, porch/dock/steps, chimneys/flues as documented; ornament simplified.

Eave 9.6m, hip ridge 12.9m inferred three stories + hip/gables; porch levels ~3.2/6.4m. Overture height 4.32m not used. Palette wall [0.9, 0.88, 0.82, 1], roof [0.42, 0.44, 0.46, 1], accent [0.22, 0.26, 0.3, 1], texture wood.
Gaps/inference flagged above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — alexander/82001279

Scores: 3/3/3.5/3/2.5 = 3.0
Verdict: HELD
Largest discrepancy: unnamed ML footprint identity is only moderate and projecting Queen Anne gables are roof-only dormer-like caps, not full projecting bays
footprintProblem: unsure-match

Massing/roof: central hip with four gables and two-storey wraparound porch reads in render, but core/porch are very large, gable boxes start at eave so bays do not project through walls, and SW notch handling fills much of bbox. Openings/bays: invented regular 7/5/6/4 rhythms, small high second-storey casements and French doors present but doors overlay windows and louvered shutters absent. Features: wraparound porch decks, posts and rails both levels plus two chimneys; turned posts/brackets/spindle frieze/lattice simplified away. Materials/color: white weatherboard inferred, grey tin roof plausible, porch tin-shingle not distinguished. Footprint fit: score 35.6, unnamed Microsoft ML footprint, margin over smaller neighbour is reasoning not corroboration; identity not secure enough for >=3.

Evidence quality: text-only for this judge (README/sculpt.py evidence summary from substitute nomination text; NPS photos not digitized/not viewed, no real photos, no Mapillary). Confidence is therefore capped; unseen elevations, exact colors, heights and some bay counts are inference. Render viewed: render.png via pipeline/render_gltf_png.py (isometric painter render; wall texture not shown, some openings occluded by sorting, so code was checked alongside render).
Judge independence: NC independent judge J1, did not sculpt this model; local only, no GitHub. Sculpt.py/README/index not edited.
Regression/detail check: windows regular (arguably too regular for irregular Queen Anne plan); silhouette gables/chimneys present, no spire/statue/signage, porch rails regular.
