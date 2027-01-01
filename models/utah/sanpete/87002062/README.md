---
nrhp_ref: '87002062'
name: Snow Academy Building
state: utah
county: sanpete
city: Ephraim
address: 150 College Ave.
gers_id: c4824fc3-fa9b-400f-833c-527d43b841a1
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.58298859
lat: 39.36109764
eave_height_m: 10.4
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002062
anchor:
  lon: -111.58298859
  lat: 39.36109764
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000002d7f19e74ae55bc06e179aeb34ae4340ce76e0f74ae55bc0a0cac4083cae4340b41199034ee55bc0ffd2fdf73bae434073501d064ee55bc00a7b7f283dae4340d0bf136951e55bc0ab4434153dae43404721246651e55bc0bee36fd63bae4340c9dcc6b054e55bc0f36cfbc33bae4340870442a154e55bc0e5bdc51e35ae43407d93a64151e55bc0af343a3135ae43405f35e03d51e55bc01576acad33ae43404fa84cd64de55bc074acf7c033ae43400ee7d0d84de55bc062dfa9db34ae43402d7f19e74ae55bc06e179aeb34ae4340
  bbox:
  - -111.5832941
  - 39.3609521
  - -111.5826967
  - 39.3612414
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002062 — Snow Academy Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1899-1908 Snow Academy, Neo-Classical Revival 2-story brick+stone: north facade 3 sections, projecting pedimented central pavilion, balconied portico on Ionic columns, round-arch stone entrance, rusticated stone raised basement, round-arch side entrances, pediment statues, dentil/modillion cornice, hipped side roofs wide eaves, corbelled brick. Photo p.1 viewed.

## Match decision

Named Noyes Building score 107.1 point-in 1336 m2 margin 92.3; accepted, building inset in trace.
Anchor = footprint ring vertex-mean (-111.58298859, 39.36109764),
never the NRHP point [-111.58297329099997, 39.36104056700003]. Footprint 1336.1 m2,
dist 0.0 m, score 107.1, sources ['OpenStreetMap'],
name Noyes Building. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 10.4 m, total 14.2 m scaled from Section 7/photos
vs footprint; Overture height None m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Plan inset from trace, projecting pedimented central pavilion enlarged/raised with pediment statues (small figures), Ionic columned balcony portico with rail, round-arch entrances retained/enlarged, rusticated basement bands, hipped side roofs closed/subdivided (flat/hole reading fixed); planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

Stage 5 completion: rebuilt and rendered (north pavilion view); pavilion arch door/windows and pediment statues made outward-facing/proud of the pediment (previously buried), side arch entrances aligned to end bays without overlapping windows, east/west windows split by floor, hip roof raised. Regular planar rectangular/arch openings, no bowtie quads. `rounds/stage-5.gltf` byte-identical to candidate from clean no-args `sculpt.py`; FOOTPRINTS unchanged.

## Judge reviews

# JUDGE — 87002062 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 2/2/2/3/3 = 2.40
Verdict: HELD
Largest discrepancy: Projecting pedimented central pavilion, Ionic balconied portico, round-arch entrance, statues and rusticated basement absent; roof reads flat with hole
footprintProblem: none
Fix instructions: Build central pavilion+pediment/statues, columned balcony portico, arched entrances, hipped side roofs, stone basement

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Projecting pedimented central pavilion, Ionic balconied portico, statues and rusticated basement still absent/flat; 40.5m in 1336m2 trace
footprintProblem: none
Regression check: Hip roof/pavilion openings improved vs stage-3 flat/hole roof; no opening regression, feature fix incomplete
Justification: Brick Snow Academy long block identifiable, signature pavilion/portico below bar. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
