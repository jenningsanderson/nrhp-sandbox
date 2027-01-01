---
nrhp_ref: '08001043'
name: The Avery Theater
state: iowa
county: Hancock
city: Garner
address: 495 State St.
gers_id: c2dad8d3-977a-4745-90e8-3cbf84f55014
status: held
held_reason: "independent re-judge stage-5 mean 2.70 below pass bar (mean>=3.5, none<3, fit>=3); Exposed sloped roof removed for a parapet ring with stone coping and recessed flat roof, central bay raised ab... see Re-judge section"
lon: -93.60175145
lat: 43.10253425
eave_height_m: 8.6
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001043.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001043.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001043
  nomination_digitized: true
quality:
  verdict: HELD
  score: 2.70
  mean: 2.70
  scores: {massing_roof: 3.0, openings_bays: 2.5, features: 2.5, materials_color: 3.0, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: "independent re-judge stage-5 mean 2.70 below pass bar (mean>=3.5, none<3, fit>=3); Exposed sloped roof removed for a parapet ring with stone coping and recessed flat roof, central bay raised ab... see Re-judge section"
  review_status: independent
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.60175145
  lat: 43.10253425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (hidden_files/iowa-2026-12-31)
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000050fd8348866657c0b6bddd921c8d4540715c2107806657c0dadb77561c8d4540b90b83e87f6657c095ba641c238d454098ace529866657c0719cca58238d454050fd8348866657c0b6bddd921c8d4540
  bbox:
  - -93.60195922851562
  - 43.102420806884766
  - -93.60155487060547
  - 43.10264205932617
publishable: false
---

# 08001043 - The Avery Theater

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures; wall colour via
baseColorFactor only. County index/county README not edited by the sculptor;
coordinator folds status in. Status: **HELD** pending independent judge
(no scores fabricated). Nomination Text+Photos PDFs digitized, fetched
paced cache-first into iowa nps-cache (no 429), Section 7 read, photos viewed.

## Evidence (nomination Section 7 read; photos viewed)

1930-31 Art Deco/modernistic theater, NE corner State and 5th, two stories, 49x93 ft rectangular footprint, roof hidden, gabled slight rise, mottled brownish wire-raked brick, gray stone foundation/sills/headers/roofline coping, facade three bays with pilasters and slightly recessed central bay whose rooftop projects above side bays, extremely narrow closely-spaced upper windows suggesting banded windows, canopy marquee framework remains (signboard/covering and vertical sign gone), long south sidewall on 5th devoid of windows with beltcourses of vertically laid brick above sidewalk and at roofline, rear east wall exit doors and few high windows, corner shopfronts replaced by reflective glass on concrete-block bulkheads, rounded SW corner brick. Photo: west facade + blank south wall.

## Match decision / footprintProblem

Matched GERS score 90.0 dist 0.0 m point-in-footprint, OSM/ML rectangle 713.7 m2, 31.6x23.6 m vs nomination 49x93 ft (14.9x28.3 m); north party wall shared with older former City Hall, outline merges it. Modelled only southern 14.9 m strip from south/west street edges, 28.3 m deep; footprintProblem too-big, anchor unverified. Named Avery Theatre candidate 199 m south rejected as mislocated duplicate.

Footprint: Overture (overture-iowa-w123.json) GERS `c2dad8d3-977a-4745-90e8-3cbf84f55014` v2.
Anchor is the footprint ring vertex-mean (-93.60175145, 43.10253425),
embedded in `sculpt.py` as FOOTPRINTS + WKB.

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: regular strip-built doors/windows at nomination bay counts (no bowtie/X).
3. Materials/refinement: bands, water table/cornice, foundation, sign/date ticks. Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.5, 0.36, 0.27, 1], roof [0.34, 0.32, 0.3, 1], accent [0.55, 0.68, 0.72, 1], texture brick.
Eave 8.6 m, total 9.6 m (nomination dimensions where given, else photo proportion).

## Gaps

- Independent judge not yet run; quality scores deliberately absent, not fabricated.
- Anchor unverified; footprint verdict `too-big` as above.

## Independent judge (Iowa W3-2, 2026-12-31)

Independent judge (did not sculpt) scored massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 2.5; mean 2.80, verdict **HELD**, status `held`, publishable false, footprint_problem `too-big`, review_status independent. Largest discrepancy: Modelled 49x93 ft strip and blank south wall are right in plan, but render shows mainly blank south/rear walls with a large exposed sloped roof; nomination/photo roof is hidden behind parapet with stone coping, central bay projects above side bays, and the three-bay pilastered facade with narrow banded windows, marquee framework and shopfronts is not legible from the presented viewpoint. Beltcourses/coping/rounded SW corner are token. Outline merges former City Hall to the north. Full review, regression/detail pass and fixes in `JUDGE.md`.

## Stage-5 fix (2026-12-31, HELD pending independent re-judge)

Exposed sloped roof removed: hollow parapet ring with stone coping and recessed flat roof, central bay raised above side bays (10.1 m), pilasters/banded windows/marquee/shopfronts strengthened, south beltcourses strengthened. Candidate == rounds/stage-5.gltf; render is the standard isometric (blank south/rear) — west-facade viewpoint still owed to re-judge. Footprint too-big (City Hall merge) unchanged. Status remains **held**; stage-4 judge scores above are unchanged and no new score is claimed. Re-judge required.

## Re-judge (Iowa W3-2 stage-5, 2026-12-31)

Independent re-judge (judge agent dddd8359-ce00-42eb-b592-be914894b035; did not sculpt, no sculpt/JUDGE/index edits) scored stage-5 candidate (candidate.gltf == rounds/stage-5.gltf, hash verified) against nomination Text/Photos from the iowa nps-cache (cache-first, no NPS fetch), standard render.png plus custom azimuth renders where the standard view hid the front (01001542, 08001043). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 2.5; mean 2.70. Verdict **HELD**, status `held`, publishable false, footprint_problem `too-big`, review_status independent. Ship everything with quality noted; iterate up to 10 rounds while improving.

Largest discrepancy: Exposed sloped roof removed for a parapet ring with stone coping and recessed flat roof, central bay raised above side bays, south beltcourses and blank south wall read. West facade verified in custom azimuth render (standard render shows blank south/rear): still held — central bay is a huge blank slab, marquee is token sticks, banded upper windows render bowtie/X, shopfronts only partial, recessed roof plane still dominates from above, and the outline still merges former City Hall to the north. Candidate == rounds/stage-5.gltf (hash verified).

Regression + detail pass: stage-5 compared with stage-3 judge findings — every stage-4 fix was attempted and none regressed massing/opening regularity beyond the bowtie/X glazing noted above (render triangulation alone not penalised); silhouette details (tower/battlements/dormers/porch/marquee/parapet as applicable) checked against nomination text/photos; no complexity added without evidence found.

Next fixes: Rebuild west facade: recessed central bay with pilasters (not blank slab), real marquee framework, regular narrow banded windows, full shopfronts; redraw footprint excluding City Hall.
