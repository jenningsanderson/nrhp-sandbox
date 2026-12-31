---
nrhp_ref: '76000821'
name: Greeley County Courthouse
state: kansas
county: greeley
city: Tribune
address: Harper and 3rd Sts.
gers_id: 39a844f8-168b-4c1a-b0b1-ec853d6db1eb
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -101.75047218333333
lat: 38.471344
eave_height_m: 8.8
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000821.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000821.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000821
sculpt: sculpt.py
anchor:
  lon: -101.75047218333333
  lat: 38.471344
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000021d8a7d2057059c06f18607a563c434021d8a7d2057059c062365c3f583c4340e30c0fab097059c062365c3f583c4340e30c0fab097059c02752f586563c4340c652245f097059c02752f586563c4340c652245f097059c08ec7b19a533c4340ba765897097059c08ec7b19a533c4340ba765897097059c09548a297513c4340f1530bdb057059c09548a297513c4340f1530bdb057059c040ce458d533c4340b5f3a21b067059c040ce458d533c4340b5f3a21b067059c06f18607a563c434021d8a7d2057059c06f18607a563c4340
  bbox:
  - -101.7505901
  - 38.47124
  - -101.7503554
  - 38.4714431
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 80b655de-7ee1-4fe1-b6f0-89ac61886bfc
  judge_agent: 070a3a21-6d33-4451-ae3c-0c96046edb16
  fix_agent: 76c236b9-0b45-455f-90d6-1c51a6a038bd
  rejudge_agent: eaa83a2a-5d5a-4113-9574-86edc5d6f978
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000821 — Greeley County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (fix round, = candidate).
Status held: judged HELD; fix round stage-5 awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS nomination Text + Photos read/viewed (photo 1 south front). Two-story rock-faced ashlar sandstone (Greeley Co. + white Hamilton Co. stone), galvanized-iron cornice/entablature with brackets, hipped-and-gabled asphalt-shingle roof (captain walk railing originally), 48x52 ft stated. South main entrance arched, projecting, recessed door with fanlight, two rectangular windows above, painted (white) pediment rising above ridge (painted clock originally). All apertures arched lintels with voussoirs/keystone; string courses at 1st-story keystone tops and 2nd-story keystone tops; quoined corners. Two windows each story either side of south projection incl. basement, fanlight in each flanking gable. East/west facades: two projecting gabled wings, centered stone chimney turning red brick above cornice, pilasters with galvanized triangular caps, eight windows across each story, exterior fire escapes. North: modern addition, large blocked arched opening, gable above, two windows each story either side.

## Match decision

Chosen GERS score 62.6, dist 0.5 m, area 427.4 m2, OSM name "Old Greeley County Courthouse" (name-sim 0.93); margin 19.7 over the modern "Greeley County Court House" 21.6 m west (score 42.9) and sheriff office south-west (33.2) - both explicitly rejected as the modern/adjacent buildings the nomination mentions. Identity confident. Footprint bbox 20.5x22.5 m is larger than the stated 48x52 ft core, consistent with projecting wings + north addition in the outline; model uses footprint plan.
Chosen GERS `39a844f8-168b-4c1a-b0b1-ec853d6db1eb` v1, score 62.6, dist 0.5 m,
area 427.4 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-101.75047218333333, 38.471344), never the NRHP point
(-101.75038214099999, 38.47144768100003).

## Model / stages / palette / heights

Stage-5 model: documented 14.6x15.8 m core inside the 20.5x22.5 m outline, south projection, two gabled wings per side facade, north addition, steep hip+gables (see Fix round). Eave 8.8/total 13.2 m from photo proportion (no Overture height).

1. Massing: footprint-rooted block/roof per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/signage/steps as documented; lettering not modelled.

Gaps/inference are flagged in held_reason and above; unseen elevations follow the
documented rhythm. Mapillary: checked only where NPS evidence was insufficient
(see Evidence); no Mapillary imagery used in this model.

## Fix round (stage 5)

Massing shrunk from oversize 20.5x22.5 m block to documented 48x52 ft core (14.6x15.8 m) plus south projection, two projecting gabled wings on each east/west facade (outer faces u=+-8.6) and north addition, all inside the Overture outline. Roof rebuilt as steep hip (rise 4.4 m, total 13.2 m) with steep wing/south gables. Eight east/west windows per story now sit on wing outer faces where wings project and on the core wall elsewhere - none hidden inside wing boxes. Fanlights seated in flanking south gable cheeks on the wall line; white pediment is a stepped triangle with clock disc; tall centered E/W chimneys (red-brick accent) break the entablature; wing pilasters with caps added.
Regression check vs stage-3: no complexity added without evidence; changes above only.

## Judge reviews

# Judge — 76000821 Greeley County Courthouse (independent judge, did not sculpt)

Evidence viewed: nomination Text extract (Section 7) and Photos contact sheet in
cache-ks1-0 (south front, east/north, cornice details, Dec 1975), candidate.gltf
render (pipeline/render_gltf_png.py), README/sculpt.py. Wall colour in the render
is the renderer's default for the textured wall material, so materials were
judged from the palette/texture in sculpt.py, not the render tint.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 2.5/2.5/3.0/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: the documented east/west eight-window facades are hidden inside the protruding side-wing boxes, and the steep hipped-and-gabled roof of the photos is replaced by one shallow hip (rise 2.8 m) over an oversize rectangular block
footprintProblem: too-big

## Critique

- Massing/roof (2.5): two stories and a south projection are present, but the
  model is a full 20.5x22.5 m rectangle ignoring the footprint notches, with
  side wings pushed to x=+-11.0 m, the south projection to v=-12.5 m and a north
  addition to v=12.6 m — all outside the Overture outline. The nomination core
  is 48x52 ft (14.6x15.8 m); even allowing projecting wings and the north
  addition, the modelled volume is far larger and reads as a plain block.
  Photos show prominent steep gables on the south and side facades; the single
  shallow hip plus small wing gables buried under it does not reproduce that
  silhouette.
- Openings/bays (2.5): south 2+2 windows per story and the arched entrance are
  coded, but the eight arched windows per story on each of the east and west
  facades are placed on the main wall (x=+-10.2 m) behind the wing boxes
  (v=-7.5..4.5 m), so most are invisible in the render. The two "disc"
  fanlights sit at 8.9-9.7 m on the south wall line, above the 8.8 m eave,
  floating on the hip slope instead of in flanking gables.
- Features (3.0): string courses, iron entablature band, steps, fire-escape
  rails and E/W chimneys are present. The white pediment is a plain rectangular
  slab (no pediment triangle, no circular clock area the photo caption calls
  out), quoined corners and bracketed cornice are absent, and the chimneys are
  short stubs inside the wing roofs rather than the tall centered stone-to-red-
  brick stacks breaking the entablature in the photos.
- Materials/color (3.5): rock-faced ashlar sandstone palette/texture, dark
  asphalt-shingle roof and white pediment panel are right in kind; the red-brick
  chimney tops and galvanized-iron cornice colour are not distinguished.
- Footprint fit (2.5): identity is confident (OSM name match, score 62.6,
  modern courthouse and sheriff office explicitly rejected), but the footprint
  bbox area is roughly double the stated 48x52 ft core and the model exceeds
  even that outline on all four sides, so size/placement on the map will be
  wrong. footprintProblem: too-big (identity itself is not in doubt).

## Regression / detail check

Window regularity: coded arched windows are regular and evenly spaced where
visible — no irregular/overlapping-window regression — but regularity is moot
on the side facades because the wing boxes occlude them. Silhouette details
checked against photos: pediment/clock circle missing (slab instead), tall
side chimneys under-modelled, gable fanlights misplaced above the eave, no
captain's-walk railing (documented as original, absence acceptable), fire
escapes reduced to rails. No complexity added without evidence; the defect is
occlusion and oversize massing, not over-detailing.

Fix priority: shrink massing to the documented core plus wings/addition within
the outline, steepen/rebuild the hipped-and-gabled roof, and move the east/west
window rows onto the wing outer faces so all eight per story read.

## Re-judge after stage-5 fix (independent, did not sculpt/fix)

Final scores: 3/3.5/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Steep hipped-and-gabled roof/pediment-clock silhouette still reads as a dominant hip over wing gables, weaker than the photos, even though massing shrank to the documented core inside the outline.
footprintProblem: too-big

Re-judge (independent, did not sculpt/fix): stage-5 render vs 1975 photos/text cache-ks1-0. Core/wings/north addition now inside outline, eight E/W windows per story on wing/core faces (none hidden), fanlights seated, stepped pediment with clock disc, tall E/W chimneys. Deductions: wing gables/pediment simplified, clock disc barely reads, quoined corners/bracketed cornice absent, footprint bbox still roughly double the 48x52 ft core. Regression/detail: windows regular, no occlusion/overlap regression, chimneys evidenced, no invented dormers/signage.
