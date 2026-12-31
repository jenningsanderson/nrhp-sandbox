---
nrhp_ref: 80003992
name: Washington School
state: utah
county: washington
city: Washington
address: Main and Telegraph Sts.
gers_id: 206ba7bc-29e6-4317-a7bf-87ec03309d50
overture_version: 2
status: finished
identity_held: false
lon: -113.509378975
lat: 37.1307273375
eave_height_m: 8.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003992.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003992.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003992
anchor:
  lon: -113.509378975
  lat: 37.1307273375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000047e6913f98605cc0a30227dbc0904240ab5d13d29a605cc0d3b4d5f6c09042404650ebec9a605cc018601f9dba904240f27c06d49b605cc07d9b59a6ba904240bcf37ae69b605cc07f092648b6904240658c0fb397605cc01aa0d91ab6904240d6ba1e9697605cc076768df1bc9042401d7eed4f98605cc0b1321af9bc90424047e6913f98605cc0a30227dbc0904240
  bbox:
  - -113.5095154
  - 37.1305574
  - -113.5092521
  - 37.1308888
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: 373c1226-f71c-4e6a-a6ca-8e0dbb0e9c8d
  rejudge_agent: f614637a-433b-43bb-907c-8bb6a19514a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 80003992 — Washington School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1908-09 two-story sandstone school, truncated hipped roof, central gable dormer with returns on main (south) facade, symmetrical 7-over-7 piercing, round-arched entrance with arched fanlight/coupled sash above, red sandstone quoins/sills/lintels/voussoirs, plain boxed cornice; 1922 one-story hipped gym extension at rear (north). Photo p.1 viewed main facade from Telegraph St. Now Washington City Museum.

## Match decision

NRHP point ~2.1 km north; candidates there rejected. Reassigned to named 'Washington City Museum' footprint 206ba7bc, 667 m2, two-block trace (school + rear gym) at 25 E Telegraph; name/form converge.
Anchor = footprint ring vertex-mean (-113.509378975, 37.1307273375), never the NRHP point
[-113.50947118099998, 37.149479823000036]. Footprint 667.2 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name Washington City Museum. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: false.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 12.4 m. Eave 8.6/truncated hip 12.4 m two stories from photo vs ~23 m frontage.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Stage 5 fix (independent fix round; judge HELD 3.40)

Floating chimney seated deep into roof slope and reduced to scale; central
pediment dormer enlarged/seated with arched window and trim returns;
round-arched entrance enlarged with coupled arched window above; red
sandstone quoins segmented in roof-red replacing cream slabs. 7-over-7
rhythm retained. FOOTPRINTS unchanged.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Chimney floats detached above the roof at az90 — a real floating feature, not a painter artifact — and central gable dormer/round-arched entrance are underscale vs the prominent pediment dormer and arched fanlight entrance in photo p.1.
footprintProblem: none
Regression check: Symmetrical window rhythm regular, truncated hip roofs and rear gym block present, quoins as cream corners; floating chimney fails regression check.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Named Washington City Museum two-block footprint 667 m2 fits school+gym; sandstone wall plausible. Fails the bar and/or identity/footprint gate as stated above; ships held with quality noted.

## Re-judge (stage 5)
Independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 0/90 (plus 180/270 where front not visible) using pipeline/render_gltf_png.py projection, compared cache-wa1 Photos p.1 + Section 7 text and prior JUDGE.md; stage-3 az0 regression render; materials from glTF palette/baseColorFactor (wall/trim/roof/accent); painter-sort X/bowtie artifacts discounted where other azimuths show regular openings.
Re-judge scores: 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Central dormer/arched entrance still underscale vs prominent pediment dormer and fanlight entrance in photo p.1; quoins read as plain cream corners.
footprintProblem: none
Regression check: Stage 5 vs 3: formerly floating chimney now attached on roof slope (az90), dormer enlarged, arched entrance at az270, truncated hips and rear gym retained; no floating features.
Justification: Named Washington City Museum two-block footprint 667 m2 fits school+gym; sandstone palette plausible. Meets pass bar.
