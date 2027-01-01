---
nrhp_ref: '80000982'
name: Butts County Courthouse
state: georgia
county: butts
city: Jackson
address: Courthouse Sq.
gers_id: 50534706-2ade-4125-b31e-cc1d1049acf0
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -83.96692891
lat: 33.29471436
eave_height_m: 8.2
total_height_m: 18.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000982.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000982.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000982
sculpt: sculpt.py
anchor:
  lon: -83.96692891
  lat: 33.29471436
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001697f441e0fd54c0c1edbf84c0a54040970ae01ce4fd54c0c1bfad60c0a540404afa6afde3fd54c013af57fdb6a540402ce45b69e3fd54c025ec3603b7a54040a3456c66e3fd54c05b615518b6a540401c9947fee0fd54c00e96fb2eb6a540406f97a201e1fd54c0b4d43032b7a54040c9867f22e0fd54c08450943ab7a540401697f441e0fd54c0c1edbf84c0a54040
  bbox:
  - -83.9670479
  - 33.2946196
  - -83.9668051
  - 33.2949377
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 905bca55-34f1-4d5e-8ec9-f2720682e449
  judge_agent: 9ad90f1a-dc43-4911-9102-bc89d030dbf2
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000982 — Butts County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf`. Rounds stage-1/2/3/5 in `rounds/` (stage-5 = candidate). Judge j-ga8b (text-only): Scores 2/2/2/3/3 = 2.4, HELD, footprintProblem none. Mapillary not used.

## Evidence
Section 7 text read; Photos PDF NOT DIGITIZED (text-only, labelled). Bruce & Morgan High Victorian brick/stone/terra-cotta trim, cross plan, pyramidally capped bell tower south corner in 4 stages/open belfry/4 pedimented clock faces, other corners projecting pavilions/quoins/steep hipped roofs, main facade jutting with 1-story entry porch/huge round arch/4 colossal Ionic pilasters, Palladian flanked by round-arch keystoned windows, gable 3 tiny round-arch windows, side triple-arch porches with balcony, 5 round-arch courtroom windows. Confederate monument not modelled.

## Match decision
Chosen GERS score 130.0 point-in-footprint, dist 0 m, area 734.4 m2, name-sim 1.00, margin 105 over next; 22.6x35.2 m. Identity confidence high; main-facade orientation (east) inferred from footprint/square, text-only. Anchor = footprint ring vertex-mean (-83.96692891, 33.29471436), never NRHP point [-83.96685213699999, 33.29477485600006].

## Model / stages / palette / heights
1 cross-plan massing, 3 pavilions steep hips, SE/south tower+belfry+pyramidal cap; 2 arched openings, entry/Palladian, triple side arches, 5 courtroom arches, belfry/clock discs; 3 entry porch/columns/steps, balcony rails, trim bands, quoin strips. Heights eave 8.2/total 18.5 m text proportion. Gaps: no photos, clock pediments/balcony/quoins simplified, orientation inferred.

## Stage 5 fix (judge largest discrepancy)
Rebuilt the east main-facade assembly legibly and inside the footprint edge (widths pulled in; porch front at u=11.3): jutting facade with steep gable carrying three tiny round-arch windows, tripartite Palladian (centre arch flanked by keystoned round-arch windows) above a one-story entry porch whose front is the huge round arch with 4 colossal pilasters (capital/base blocks), entablature and hipped porch roof. Massing separated: main block/cross arm/pavilions (steeper hips, stacked quoin blocks, trim bands) no longer merge; tower rebuilt in 4 stages with open belfry (corner piers, arches on 4 faces), clock stage with discs + pediments on 4 faces, pyramidal cap. Side triple-arch porches now have structure (deck, columns, balcony floor + rail) at the N/S ends, with the 5 keystoned courtroom windows above the north balcony instead of overlapping the triple arches/tower. Regression check vs stage-3: arch openings regular, no unevidenced complexity (no chimneys/dormers/signage/monument); text-only evidence unchanged. Awaiting separate re-judge.

## Judge reviews

# Judge review — 80000982 Butts County Courthouse

Judge: j-ga8b (agent 9ad90f1a-dc43-4911-9102-bc89d030dbf2), separate from sculptor
905bca55-34f1-4d5e-8ec9-f2720682e449. LOCAL ONLY.
Evidence: nomination Section 7 text read; Photos PDF NOT DIGITIZED (verified in
cache-ga8b: "The PDF file for this National Register record has not yet been
digitized") — text-only judgement, labelled as such. candidate.gltf rendered
with pipeline/render_gltf_png.py and compared against the description.
Categories: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Scores: 2/2/2/3/3 = 2.4
Verdict: HELD
Largest discrepancy: the documented main-facade assembly — jutting facade, one-story entry porch with huge round arch and 4 colossal Ionic pilasters, Palladian window flanked by keystoned round-arch windows above, and a gable with three tiny round-arch windows — is not legible in the model (the east front reads as a near-blank wall with a small flat porch canopy, no visible Palladian/gable trio), while the corner pavilions, cross arm and tower merge into one undifferentiated roof mass; rebuild the east facade assembly and separate pavilion/tower/cross-plan massing.
footprintProblem: none

## Critique

- Massing/roof (2): cross plan, three corner pavilions with steep hips, and a
  south-corner tower with pyramidal cap are attempted, but in the render they
  merge into a single bulky roof; the cross arm and main gable are buried, the
  tower does not read as 4 stages rising through an open belfry, and the
  pyramidal cap is visually swallowed by the adjoining hips.
- Openings/bays (2): arched openings are regular (no irregular-window
  regression), but the huge entry arch and Palladian window are obscured/absent
  on the rendered east front, the three tiny gable windows are missing, and
  the triple round-arch side entrances plus 5 courtroom windows are both
  placed on the short end walls where they overlap each other and the tower
  rather than reading as side porches with balconies and a courtroom range.
  Belfry arch and clock disc are token-sized; the 4 pedimented clock faces
  are absent.
- Features (2): entry porch is a flat canopy on thin columns, not the huge
  round arch with 4 colossal Ionic pilasters; quoins are rendered as plain
  corner strips; side balconies are floating rails with no porch structure
  under them; keystones and terra-cotta trim detail are absent. Confederate
  monument correctly not modelled.
- Materials/color (3): spec palette is brick red-brown walls with stone/
  terra-cotta trim and a dark roof, matching the text (the render tool does
  not show the wall texture, so this is judged from sculpt.py values); trim
  bands are present but read as the dominant surface in the render. Text-only,
  so exact tones are unverifiable and labelled inferred.
- Footprint fit (3): chosen GERS score 130.0, point-in-footprint, name-sim
  1.00, area 734.4 m2; model N-S extent matches the 22.6x35.2 m footprint and
  the tower sits at the south end as described, but the entry porch/steps
  overshoot the east footprint edge by ~2.8 m and the east-main-facade
  orientation is inferred (text-only), not photo-verified.

## Regression / detail check

Stage-3 candidate judged unchanged. Window arches are regular; no complexity
added without evidence — if anything, documented detail (pedimented clock
faces, keystones, Ionic pilasters, gable trio) is under-modelled. Silhouette
check against text: pyramidal tower cap present (not a spire/statue), no
chimneys or dormers documented and none modelled, no signage documented.

## Independent re-judge rj-ga8b-ga1 (stage-5)

Re-judge separate from sculptor/fixer. Section 7 + tranche-cache photos read
(text-only where Photos not digitized, as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and rendered with
pipeline/render_gltf_png.py, compared against evidence and stage-3 render.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit (pass mean>=3.5, none<3, footprint>=3).

Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: long side walls remain near-blank pale planes and the Palladian/gable assembly is partly swallowed by the roof mass, so the High Victorian brick courthouse still does not read at map scale despite the rebuilt east arch porch
footprintProblem: none

Text-only evidence (Photos not digitized). Stage-5 verified: huge round-arch entry porch with 4 colossal pilasters, tripartite Palladian with keystoned round-arch flankers, gable trio of tiny round-arch windows, separated corner pavilions with steep hips/quoins, 4-stage tower with open belfry, clock discs/pediments and pyramidal cap, side triple-arch porches with balcony structure and 5 courtroom arches relocated above. Still held: fenestration sparse on long elevations, brick rendered pale tan with little stone/terra-cotta contrast, roof/pavilion masses merge in silhouette, Ionic detail token. Regression vs stage-3: arches regular, no overlapping windows, no invented chimneys/dormers/signage/monument; clock pediments and finial silhouette checked against text.
