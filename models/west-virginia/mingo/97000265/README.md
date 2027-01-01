---
nrhp_ref: '97000265'
name: Mountaineer Hotel
state: west-virginia
county: mingo
city: Williamson
address: 31 E. 2nd Ave.
gers_id: b0bdaf20-e25e-4ca7-aeef-2e155dff885b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.27810672
lat: 37.67360412000001
eave_height_m: 16.4
total_height_m: 16.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000265.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000265.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000265
anchor:
  lon: -82.27810672
  lat: 37.67360412000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000016e75e16c99154c0f54a598638d642401bb80375ca9154c070d05e7d3cd64240fc1fbb66cd9154c01e96bcf039d642407838cb76cf9154c043ba8e2738d64240a807bb17ce9154c0c834893034d6424016e75e16c99154c0f54a598638d64240
  bbox:
  - -82.2782876
  - 37.6734677
  - -82.2778984
  - 37.673721
publishable: false
footprint_problem: partial
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.5
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000265 — Mountaineer Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate, see JUDGE.md).
Status held: stage-5 fix candidate awaiting independent re-judge. Render in `render.png`.

## Evidence

1925 five-story Classical Revival square hotel, steel frame/concrete floors and flat concrete roof, yellow glazed brick, two-part commercial block: street level wide storefront bay openings and mezzanine each with stringcourse/dentil-effect angled brick, main and side entries with large marquee, mezzanine 1/1 sash with false stilted-arch/keystone/diamond brickwork and false windows, top three floors 1/1 sash with brick sills/lintels, corbelled roof cornice with diamond-pattern row, roof stepped down for possible sixth story. Photo 1 viewed: corner view, both street facades near-equal length, 9-bay upper rhythm, arched mezzanine, storefront ground floor, marquee at main entrance.

## Match decision

FLAGGED PARTIAL: chosen footprint 470.1 m2 (30.7x15.3 m), score 39.3, dist 0.7 m, is only about half the documented square hotel plan (adjacent Overture tiles continue the block SW); model is footprint-rooted slab with correct SE/NE street facades, NW face is the partition cut, not the true rear. Anchor unverified; footprint split/merge correction needed.
Anchor = footprint ring vertex-mean (-82.27810672, 37.67360412000001),
never the NRHP point [-82.27824920199998, 37.67352000600005]. Footprint 470.1 m2,
dist 0.7 m, score 39.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None, Overture height 7.006909370422363, version 2.
Identity confidence: medium: street facades/height/form confident, plan depth is half the square hotel; do not read NW elevation as documented.
No Mapillary used.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.
5. Fix round (JUDGE.md): footprint problem kept honest — partial 470.1 m2
   half-plan NOT merged/rematched to the documented square plan and NOT
   expanded beyond the footprint; anchor unchanged, still HELD on footprint
   fit/massing. Geometry within the partial slab: both street facades (SE
   9-bay, NE compressed 5-bay) given wide storefronts, mezzanine sash with
   brick-filled false windows differentiated from real ones, keystone/diamond
   detail, upper-floor sills/lintels; stringcourses strengthened with
   dentil-effect rows, corbelled cornice with diamond row and brackets;
   large main marquee + side-entry marquee with fascias (hotel name lettering
   not modelled); roof changed to light stepped-down concrete slabs inside
   cornice; invented NW/SW partition-cut openings removed — cut faces left
   blank and not presented as documented rear elevations.

Heights: eave 16.4 m, total 16.7 m. Eave 16.4 m / total 16.7 m from five stories (tall ground+mezzanine, three upper) + cornice, photo proportion; Overture height 7.01 m is not the building height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm.

## Judge reviews

Independent judge (did not sculpt): HELD 2/3/3/4/2 = 2.80, see JUDGE.md. Largest discrepancy is the half-plan partial footprint (footprintProblem: partial), which geometry cannot fix. Stage-5 fix above addresses the judge fix instructions within the documented form; no re-judge yet, no new scores fabricated.
