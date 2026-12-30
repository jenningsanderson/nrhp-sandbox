---
nrhp_ref: '83003993'
name: null
state: montana
county: Lewis and Clark
city: null
address: null
gers_id: 8275edac-6a9d-4bbd-8485-2c5a4e907ce0
status: finished
publishable: true
held_reason: null
lon: null
lat: null
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003993.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003993.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003993
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
---

# 83003993 Gilman State Bank — tranche E rebuild (HELD)
Status: HELD — queue candidate 5.4x6.6m ruin rejected; size-matching footprint ~490m south of Gilman Main St site, no cached footprint within 198m of Main St GPS. Nomination-form candidate held=true, overtureBuildingId=null, not sited. Index/models-by-gers untouched.
Evidence: old docstring (30x60ft, Prairie School, primary north+east, buff pressed brick/red corbelling, pilasters, water table/stringcourse, metal cornice/parapet coping, north entrance+2 windows+sign, east rear entrance+4+1 windows, fixed+transom, basement windows, flat roof, rear chimney; photo caption east/west discrepancy flagged).
Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003993.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003993.pdf ; https://npgallery.nps.gov/AssetDetail/NRIS/83003993
Anchor: local (0,0)=nomination-form centre, north=+y; NO GERS anchor. NRHP point -112.360392,47.509560 locator only.
Stages/improvements: 1 30x60ft parapet block -> 2 north/east openings, basement windows, steps -> 3 red pilasters/bases/crowns, water table, stringcourse, cornice, sign band (no lettering), chimney.
Gaps: parapet height estimated; east-vs-west caption discrepancy unresolved; siting/rematch required.

## Round 6 (fix loop, stage 6 — sculptor, not judge)
REMATCHED (supersedes HELD status above): latest Overture 2026-12-16.0 rechecked 2026-12-29 via STAC/range-read (no Overpass). At the true Main/Central corner (Gilman Main Street lat~47.5140, Central Avenue lon~-112.3601; NRHP/Wikipedia point ~465m S is wrong) there are two adjacent ~150m2 rectangles: west ML 8275edac (h6.11) and east OSM d427549c-6f33-4d4d-a003-36c76dd1443e (w1083238379, 8.2x18.5m, 150m2, h4.0, floors1, roof=flat — mapper systematically roof-tagged Gilman). East footprint chosen: east primary facade free to Central Ave, west party wall against west neighbour, north facade to Main, flat roof, dims vs nomination 30x60ft (9.1x18.3m). Residual ambiguity for judge: NAD address 2235 Gilman Main St point and Waymarking GPS (-112.360300,47.513917) align ~7m west, inside/above ML footprint; west building may be later neighbour against intended party wall (nomination: no adjacent commercial ever built by 1983) or ML duplicate — flagged, not hidden. Plan rescaled 9.14x18.29->8.2x18.5m, anchor centroid -112.360208,47.513777, phi -1.2deg, held=false in candidate extras. Stage6: east egg-and-dart dentils, parapet pilaster-echo caps, plain S/W party bands, proud sign panel, chimney batter, wall baseColorFactor. `candidate.gltf`=stage6; iteration 6 two-panel standard+opposite (north front/west party verifiable). Independent re-judge pending — no pass claimed; index/models-by-gers untouched.

## Stage 7 (2026-12-29, sculptor not judge) — EAST/WEST IDENTITY RESOLVED: WEST
Judge held footprint 2.5: east OSM d427549c vs west ML 8275edac unresolved.
Resolved with four independent lines of evidence, all favouring WEST:
1. Satellite (Esri World Imagery, fetched 2026-12-29): the only roof at the
   Main/Center corner is a white flat roof that sits inside the WEST polygon
   8275edac-6a9d-4bbd-8485-2c5a4e907ce0; the EAST rectangle d427549c is
   empty dirt between the bank and Center Street. There is no second
   building — consistent with nomination "no adjacent commercial structures
   were ever constructed".
2. Address: NAD point 2235 Gilman Main Street (-112.360306,47.513790, in
   latest Overture 2026-12-16.0 addresses) falls inside the west polygon,
   ~1 m from its centroid; it is outside the east rectangle.
3. Waymarking GPS for the former bank (N47 30.835 W112 21.618 =
   -112.360300,47.513917) sits at the west polygon's north edge.
4. Nomination siting: "corner of Main and Center Streets", primary facades
   north+east, party walls south+west — the west footprint is the SW-corner
   building with east facade free to the Center St corner lot; the east
   rectangle would put a party wall against the bank itself.
Candidate re-anchored to west footprint area centroid
(-112.360321,47.513822 = sculpt origin), plan rescaled to west polygon
8.27x18.13 m (nomination 30x60 ft), phi -1.8 deg (polygon tilt),
overtureBuildingId=8275edac added to extras, held=true restored pending
independent judge (held=false was premature). North stoop steps project
~0.8 m beyond polygon north edge — real feature, labelled. East OSM
footprint rejected as empty-lot duplicate/offset. Index/models-by-gers
untouched. `candidate.gltf`=stage7, iteration 7 two-panel
standard+opposite. Sources: nomination
https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003993.pdf ;
Waymarking https://www.waymarking.com/waymarks/WMW40J_Former_Gilman_State_Bank_Gilman_MT
Identity overlay: satellite view (Esri World Imagery, west ML footprint red containing white roof, east OSM cyan on empty dirt, Waymarking GPS yellow).

## Judge reviews

# JUDGE 83003993 Gilman State Bank — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 3.5, openingsBays 3.5, features 3.5, materials 3.5, footprintFit 1.5, mean 3.1
- Largest discrepancy: Nomination-form 30x60 ft Prairie School bank is credible, but no cached footprint at Main St site (queue ruin rejected, size match ~490 m south); north cornice/sign plain.
- Judge fix: Stage 4 form-only: north dentil row, east basement windows. Rendered iteration 4 (judge). Siting unchanged.
- Final scores (stage 4 where applied): massingRoof 3.5, openingsBays 3.5, features 4, materials 3.5, footprintFit 1.5, mean 3.2
- Verdict: HELD
- Reason: FootprintFit=1.5 <3. Held evidence-form, not sited; needs rematch at Main St site.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.


## Round 6 independent re-judge (2026-12-29, stage 6 candidate)
Independent judge (not sculptor). Rubric Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5. Pass bar: footprint >=3, no category <3, mean >=3.5. Rematch re-verified independently against latest Overture via STAC/range-read (release 2026-12-16.0, no Overpass); candidate.gltf + iteration 6 + sculpt.py stage 6 inspected. No sculpt/index/models-by-gers edits by judge.
Candidate sha256 4c07473c4599d6319e05832cc542341cc94f417f25f472685118a250baa75b9c.
Rematch NOT verified — ambiguity confirmed independently: chosen east d427549c-6f33-4d4d-a003-36c76dd1443e (OSM w1083238379, 150 m2, 8.5x18.7 m bbox, roof=flat, centroid -112.360208,47.513777) and west ML 8275edac (151 m2, 9.1x18.6 m, h6.11) are adjacent near-identical 30x60 ft-class rectangles; the 2235 Gilman Main Street address point falls in/above the WEST footprint, not the chosen east one. East-facade-to-Central argument favours east; address/GPS and exact 9.1 m width favour west. That is unresolved identity, not a verified rematch. Model bounds exceed polygon 1.0 m north (steps). Candidate extras also omit overtureBuildingId despite held=false — premature/provenance-incomplete.
Scores F/M/O/D: 2.5 / 4.0 / 3.5 / 3.5 = 3.375
Why not pass: form/detail are strong (buff brick, red pilasters/corbelling, dentils, sign panel, parapet/flat roof, north+east openings read), but footprint <3 fails the bar outright: if west is the bank, this model is offset ~8.5 m onto the wrong building. held=false must not be promoted until identity is resolved.
Largest fix: resolve east-vs-west with parcel/address history, historic photo orientation vs Central Ave, and imagery roof/wall evidence; add overtureBuildingId to extras; re-judge footprint only if geometry unchanged.
**FAIL / HOLD (form passes; footprint identity unresolved)**

## Round 7 independent re-judge (2026-12-29, stage 7 candidate)

Independent critical re-judge agent `b8db2ab1-858d-451c-8f2d-70c019604c1b` (did not sculpt/fix this building).
Viewed iteration 7 + candidate.gltf materials/extras/bounds + prior
JUDGE/README evidence. Rubric Footprint/anchor, Massing/roof,
Openings/facade, Detail/material, each /5. Pass bar: footprint >= 3, no
category < 3, mean >= 3.5. Append only; no sculpt/index/models-by-gers edits.
Candidate sha256 40e818124669009dfc8b6d92d80fbc7c4a9df3b724071907638597234aeec52c.

Scores F/M/O/D: 4.0 / 4.0 / 3.5 / 3.5 = 3.750

East/west identity RESOLVED west: judge viewed satellite view — white flat roof sits inside west ML polygon 8275edac, east OSM rectangle is empty dirt; corroborated by 2235 Gilman Main address point and Waymarking GPS in west polygon and nomination party-wall siting. Candidate re-anchored west, overtureBuildingId in extras, held=true. Buff brick/red pilasters/dentils/parapet and north+east openings read; north stoop ~0.8 m beyond polygon labelled.

Largest remaining fix: None blocking; coordinator to update index GERS from east to west 8275edac on promotion.

**Verdict: PASS**

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83003993 — Gilman State Bank, Gilman (Main St)**

Verdict: HELD / unmatched — held model only, excluded from publishable set
Source: NPS nomination Text+Photos PDFs fetched cache-miss sequential 2026-12-28, Section 7 read, photos viewed (north, south, long side)
Evidence: 1-story brick Prairie School, 30x60 ft, buff pressed brick + red corbelling/pilasters/water table/stringcourse, pressed-metal cornice, parapet concrete coping, flat roof, north sign + entrance + 2 windows + basement slits, long-side 5 windows + rear entrance, plain south/west party walls, rear chimney. Photo captions call long decorated side west, Section 7 says east — modelled east, discrepancy flagged.
Footprint identity: queue candidate dc11dee5-b24b-4780-8856-ec124fe0f20c (49.8 m, 5.4x6.6 m, h1.64) is a ruin/shed, rejected. 6ad7c497 (164 m2, h5.28) size-matches 30x60 ft but is in a building cluster ~490 m south of Gilman Main Street; Waymarking GPS 47.513917,-112.360300 sits on OSM Gilman Main Street and no cached Overture footprint is within 198 m of it. NRHP/Wikipedia points appear ~490 m south of true Main St site. Not forced.
Model: held, nomination dims 9.14x18.29 m, parapet 5.4 m photo-estimated. Bespoke pipeline/manual/83003993.py.
Iterations: 2 (+ roof-material fix). Render1 (NE): flat roof hidden by wall-box top, sign band invisible. Render2: roof inset darkened, sign lettering band added. Judge: massing/openings/pilasters pass for held model; footprint fit FAIL by design (unmatched).
Gaps: no footprint to root in; sign text as band only; east-vs-west long facade unresolved; needs latest-Overture/satellite check at Main St site and possible OSM building addition.
Files: pipeline/manual/83003993.py; conflation/lewis-clark-test/held/83003993.gltf; render1; render2; this file.

### Judge (separate, 2026-12-28)
**Held confirmed.** No footprint at Main St site in cached extract; size-match ~490 m south not forced. Note glTF extras overtureBuildingId='' (empty, not null).
