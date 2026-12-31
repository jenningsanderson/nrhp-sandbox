---
nrhp_ref: '79000783'
name: Shelton L.D.S. Ward Chapel
state: idaho
county: bonneville
city: Ririe
address: SW of Ririe on Shelton Rd
gers_id: 289ce820-c75b-410f-aa67-41ce4c0fb4a0
overture_version: 4
status: finished
held_reason: null
lon: -111.823638
lat: 43.6185205
eave_height_m: 5.4
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000783.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000783.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000783
sculpt: sculpt.py
anchor:
  lon: -111.823638
  lat: 43.6185205
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000da740470b3f45bc050c763062acf4540f2b6d26bb3f45bc0132d793c2dcf45403c6a4c88b9f45bc084a0a3552dcf454024287e8cb9f45bc0c13a8e1f2acf4540da740470b3f45bc050c763062acf4540
  bbox:
  - -111.823825
  - 43.61847
  - -111.823451
  - 43.618571
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 79000783 — Shelton L.D.S. Ward Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; stage-4 was the judge gate on stage-3 geometry).
Status held: independent judge final stage-5 3.40 HELD (stage-3 2/3/3/4/4 = 3.20 HELD), footprintProblem: none; stage-6 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Gothic Revival rusticated sandstone chapel, central front (west) tower partly embedded in main gable roof, pyramidal cap on flared eave, round-arched central doorway, pointed side windows, small round tower window, nave four Gothic windows north/south, four shingled dormers each side above eave (1927), two stone east additions, raised basement. Photos NW/SW.

## Match decision

Score37.6 dist2.4m, next candidates score0 at >340m; footprint 30.2x11.0m rectangle is nave+tower+east additions. Rejected distant unnamed blocks.
Candidate score 37.6, dist 2.4m, area 325.7m2, evidence ['dist 2.4m'].
Anchor = footprint ring vertex-mean (-111.8236380, 43.6185205), never the NRHP point [-111.82385423899996, 43.61851918100007].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 26.1x11.0 m on footprint axes (u at 179deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star/diamond muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers as documented;
   lettering not modelled.

Heights eave 5.4 m / nave ridge 9.0 m / tower total 12.4 m from nomination stories/dimensions and photo proportion.
Wall [0.55, 0.48, 0.4, 1], roof [0.24, 0.22, 0.2, 1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture stone — documented material colours, plain write_model, wall texture coloured from WALL (no beige stage texture).
Gaps: Tower modelled square with pyramid cap (documented, not spire/statue); east additions not separately stepped in rectangular footprint. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge largest discrepancy)

Nave gable ridge lowered to 9.0m, well below 12.4m tower cap; flared tower eave, steeper pyramidal cap with finial, buttresses, dormers reseated on lower roof, chimney reseated at ridge.

## Stage-6 fix (judge final largest discrepancy)

Tower narrowed to 4.4 m wide (was 6.8 m) with steep pyramidal cap 8.7-12.55 m on flared trim eave, stepped corner buttresses, small pointed tower side windows; dormers rebuilt as real dormers (1.7 m wide bodies proud of eave, gabled caps to 7.85 m, large 1.05x1.6 m plain windows with trim sills, four per side); chimney raised to 10.4 m. footprintProblem: none.

## Judge reviews

# Independent judge — 79000783 Shelton L.D.S. Ward Chapel

Independent critical judge (did not sculpt this model). Stage-3 candidate rendered
at 4 rotations (0/90/180/270) and compared against the nomination Section 7 text
and Photos sheet in cache-tranche2-9, plus sculpt.py geometry/materials (the
painter renderer's ordering hides some openings behind wall triangles, so opening
counts were verified from geometry calls). No sculpt.py/README edits.
Pass bar: mean>=3.5, no category<3, footprint>=3; too-big/unsure-match footprint capped at 2.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 2/3/3/4/4 = 3.20
Verdict: HELD
Largest discrepancy: Nave gable ridge rises to 12.4 m, the same height as the tower cap, so the roof overwhelms the chapel; in the photos the ridge sits well below the steep pyramidal tower cap, which here reads squat.
footprintProblem: none

Stone walls, central front tower with round window and arched doorway, Gothic side windows, four dormers per side, raised-basement band and chimney are present and the 30 m footprint (nave+tower+additions) is well matched, but massing fails on roof/tower proportion.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Ridge lowered below tower cap as required, but tower remains wide/squat with a shallow pyramidal cap versus the photo's steep cap, and dormers read as tiny roof pyramids without windows.
footprintProblem: none

Final scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Dormers now read as real windowed dormers and the steep tower cap clears the ridge, but dormer bodies are pale with inconsistent muntins versus the photo's shingled dormers, and the tower's flared eave is understated.
footprintProblem: none
