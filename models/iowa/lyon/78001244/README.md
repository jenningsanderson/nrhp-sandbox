---
nrhp_ref: '78001244'
name: First Methodist Church
state: iowa
county: Lyon
city: Rock Rapids
address: 302 S. Carroll St.
gers_id: 2e52de3c-35b2-4ec9-9734-f2614c39f1e7
status: held
held_reason: "independent re-judge mean 2.90; merged historic+1966 wing outline (too-big), addition/red-granite trim and tower detail simplified; see JUDGE.md Re-Judge"
footprint_problem: too-big
lon: -96.17223855
lat: 43.42937173
eave_height_m: 7.2
total_height_m: 25.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001244
quality:
  verdict: HELD
  score: 2.90
  mean: 2.90
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.0, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: "independent re-judge mean 2.90; merged historic+1966 wing outline (too-big), addition/red-granite trim and tower detail simplified; see JUDGE.md Re-Judge"
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-10 stage-5; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -96.17223855
  lat: 43.42937173
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000b0000001a1538d9060b58c02a90d959f4b64540d34ecde5060b58c0a94d9cdcefb64540c24b70ea030b58c00856d5cbefb645403a9677d5030b58c00586ac6ef5b645403f390a10050b58c0d6011077f5b64540577bd80b050b58c052efa99cf6b6454068cc24ea050b58c0236b0da5f6b64540df162cd5050b58c014ed2aa4fcb64540d234289a070b58c0e4688eacfcb645402c6684b7070b58c02a90d959f4b645401a1538d9060b58c02a90d959f4b64540
  bbox: [-96.17234802246094, 43.42919158935547, -96.1720962524414, 43.42959213256836]
publishable: false
---

# 78001244 - First Methodist Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos where digitized. No generic generator, no photo textures; windows are
regular rectangles/arches at evidenced bay rhythm. Index/county README are the
coordinator's; not touched here (any GERS reassignment below is for the
coordinator to apply). Status: **held, HELD pending independent re-judge (stage-5 candidate)**.
NPS PDFs cache-first in iowa nps-cache, sequential paced fetch, no 429.

## Evidence (nomination Section 7 / inventory read; photos viewed where digitized)

1895-6, Joseph Schwartz; Romanesque Revival, blue-gray granite random ashlar trimmed with red granite, 68x80 ft, main ridge E-W with smaller gable pavilions N and S, overflow section south under low truncated hip, two-stage square NW tower (base = narthex entrance) with high-pitched shingled spire, shingled gable ends; round-arch triptych windows N and W each under oculus, narrow tower rectangles, round-arch tower entrance and louvred bellchamber openings, alternating red/gray voussoirs, red granite imposts/window heads/narrow tower course/high water table. 1966 south addition: granite-ashlar lobby + square brick education wing under very low mansard, paired very tall round-arch windows. Photos: NW tower/spire + gable triptych/oculus; south addition mansard + brick wing.

## Match decision

Index candidate 2e52de3c accepted for identity (point-in-footprint, score 90, 529 m2, 19.2x43.4 m) but footprintProblem: too-big - outline merges historic church (68x80 ft = 20.7x24.4 m) with 1966 south wing; split estimated (historic north/west mass, plain lower brick wing south-east lobe). Anchor unverified.

## Stages

1. Massing: footprint-locked volumes, roof forms, tower/pavilions/wing as evidenced.
2. Openings/features: doors, regular windows at evidenced bays, entrance steps, signature features.
3. Materials/refinement: bands/cornices/trim, texture + baseColorFactor wall colour.
5. Fix round addressing the independent judge's largest discrepancy (see Stage 5 section). Candidate = stage 5 (`rounds/stage-5.gltf` = `candidate.gltf`), HELD pending independent re-judge; stage-3 scores above unchanged.

## Palette / heights

Blue-gray granite ashlar, red/pale trim, dark shingled roofs/spire; brick addition. Nave eave 7.2 m, ridge 11.8 m, tower 16.5 m, spire 25.0 m; addition 5.6 m.

## Gaps

- Historic/addition boundary and nave orientation inside merged outline estimated; west oculus omitted (eave-side in merged outline; north oculus modelled); red-granite trim shown as pale trim bands, voussoir alternation not modelled.
- No independent judge score claimed; held_reason above is the sculptor's honest uncertainty label.

## Independent judge (2026-12-31, stage 3)

Mean 2.40 (massing/roof 3.0, openings/bays 2.0, features 2.0, materials/color 2.5, footprint fit 2.5); verdict HELD, footprint_problem too-big. Granite nave gable + square NW tower + high spire + lower south wing read in outline, but visible nave wall is blank — no round-arch triptych windows/oculus (north/west, per text/photo), no gable pavilions, tower has no legible two stages, round-arch entrance, louvred bellchamber or narrow windows, spire is plain pyramid without dormers/finial, red-granite trim/voussoirs absent, and 1966 addition is grey granite with hip vs brick education wing under very low mansard with paired tall round-arch windows. Largest discrepancy: blank nave/tower identity features inside merged too-big outline (529 m2 vs 68x80 ft historic church + wing). Fix: cut triptych+oculus and pavilions, stage tower with entrance/bell openings, add spire dormers/finial and red trim, recolour/remodel addition brick+mansard, document historic/addition split. Full review in JUDGE.md.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Cut identity openings on visible elevations: east nave triptych groups (3 groups x 3 regular round-arch lights) + oculus, north triptych completed to 3 lights with larger oculus; tower given stage break band at 8.35-8.75 m, corner pilasters, narrow windows and louvred bellchamber arches on all four faces; spire dormer blocks and finial to 25.8 m. 1966 addition split granite-ashlar lobby (west) / brick-toned education wing (east, roof-material tone in the 4-material palette, roof colour reddened) under steep low mansard with flat cap instead of grey hip. Regression: arched windows regular at unchanged rhythm; footprint still too-big merged historic+1966 outline, split estimated, red-granite voussoir alternation still not modelled. Saved `rounds/stage-5.gltf` (= candidate, stage=5, texture/wall baseColorFactor from stage 3 retained), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Re-Judge (independent, stage 5, 2026-12-31, Iowa W2-10)

Judge: independent re-judge agent (did NOT sculpt this building), 2026-12-31, Iowa W2-10 stage-5 re-judge.
Evidence: Nomination Text+Photos from nps-cache (Section 7 read: 68x80 ft, NW two-stage tower, triptych+oculus north/west, red/gray voussoirs, 1966 brick wing under very low mansard; NW photo viewed), stage-5 render.png/candidate. No sculpt edits made by judge; cache-first, no NPS download needed (no 429).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---:|
| Massing/roof | 3.0 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **2.90** |

Verdict: **HELD** (ships with quality noted; iterate up to 10 rounds while improving).
footprint_problem: too-big
held_reason: "independent re-judge mean 2.90; merged historic+1966 wing outline (too-big), addition/red-granite trim and tower detail simplified; see JUDGE.md Re-Judge"

Critique / largest discrepancy / fix instructions: Stage-5 fixes land: east/north nave triptych groups + oculus cut, tower stage band/pilasters/narrow windows/louvred bellchamber arches, spire dormers + finial, 1966 addition split granite lobby / brick-toned education wing under low mansard with flat cap. Granite nave, square tower and high spire now read. Still below bar: footprint fit fails - merged outline (529 m2) still merges historic 68x80 ft church with 1966 wing and the split is estimated (too-big retained); addition mansard is bulky/dark-red vs very low mansard in text, red-granite trim/voussoir alternation absent, gable pavilions and round-arch tower entrance weak in render. Largest discrepancy: merged too-big outline/addition massing. Fix: document/verify historic-addition split against imagery, lower mansard, add red-granite trim/voussoirs and pavilions, legible tower entrance.

Regression/detail check: stage-5 vs stage-3 compared for regression/over-complication; opening regularity/bay rhythm (regular rectangles/arches, no merged strips) and silhouette details (tower/spire/clock/belfry, parapet, chimneys, ornament, signage) checked against nomination text/photos (or cited secondary evidence where not digitized) as noted above; render wireframe triangulation over glazing/roof slab was not counted as a geometry defect. No regression from stage 3 found beyond the discrepancies noted.
