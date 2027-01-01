---
nrhp_ref: '09000298'
name: Iowana Hotel
state: iowa
county: Union
city: Creston
address: 203 W. Montgomery St.
gers_id: 9ce6c552-d844-4285-8e4c-4c4dd37fb928
status: held
held_reason: "independent stage-5 re-judge mean 3.10 below pass bar (mean>=3.5, no category<3, footprint>=3); see JUDGE.md"
footprint_problem: too-small
lon: -94.36339110
lat: 41.05876208
eave_height_m: 19.8
total_height_m: 20.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000298.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000298.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000298
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.0}
  footprint_problem: too-small
  held_reason: "independent stage-5 re-judge mean 3.10 below pass bar (mean>=3.5, no category<3, footprint>=3); see JUDGE.md"
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W2-1; see JUDGE.md"
  publishable: false
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.36339110
  lat: 41.05876208
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000070000009107c7d1419757c0915ca38a87874440610ac50c439757c0e45afe8d8787444025654117439757c0be839f38808744403e6bc889409757c0ee073c30808744408631337d409757c07ebd67c9888744409d28aecf419757c0677b99cd888744409107c7d1419757c0915ca38a87874440
  bbox: [-94.3634699, 41.0585995, -94.3633111, 41.0588624]
publishable: false
---

# 09000298 - Iowana Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos/text. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **held after independent stage-5 re-judge**.
Nomination Text+Photos PDFs fetched cache-first sequentially paced from NPS
pdfhost (no 429) and read/viewed as noted below.

## Evidence (nomination Section 7 / inventory description read; photos viewed unless labelled)

- 1919-20 six-storey brick Commercial Style hotel, main block 80x66 ft, two-storey 40x66 ft annex west, first floor entire property, upper floors set back at rear in L plan with NW light court, flat roof brick parapets cast-stone coping; south primary facade (Montgomery) and east secondary (Maple), base/body/cap: first-floor elliptical-arched openings (four south flanking centre entrance, four east, two annex south) with cast-stone medallions between, body nine bays south/eight east, second floor cast-stone sills/flat arches/keystones, floors 3-5 plain 1-over-1, sixth smaller brick-framed windows between stucco panels in modified entablature, cast-stone cornice only projection, centre entrance cast-stone surround + copper marquee on tension rods, plain north/west walls. Photos PDF is a 1-page not-digitized placeholder; form/figures in Text PDF used, labelled.

## Match decision

Top candidate 9ce6c552 kept (point-in-footprint, score 90, L-shaped 353 m2 east/main fragment with NW notch matching light court) but it is one of several: west annex/main-west is separate footprint 03a6a95b and 31caa66a is a 1950 m2 whole-block merge. Model extends west over annex footprint area and caps depth to nomination; GERS anchor is east fragment vertex-mean, unverified. **footprint_problem: one-of-several**.

## Stages

1. Massing: footprint-rooted volumes and roof form from nomination/photos.
2. Openings/features: regular rectangular window/door openings in evidenced bays (no fan-triangulated window polys), entrances and identity features.
3. Materials/refinement: wall material with baseColorFactor, trim/bands/cornice/foundation, candidate = stage 5, held pending independent re-judge.

## Palette / heights

Eave 19.8 m, total 20.6 m. Wall [0.5, 0.3, 0.22, 1], roof [0.3, 0.29, 0.28, 1].

## Gaps

- pending-judge; footprint one-of-several (east L fragment only, annex separate footprint), Photos PDF not-digitized placeholder so detail from Text/figures; anchor unverified
- Silhouette checked against nomination/photos: no invented statue/spire; any tower/sign/chimney modelled only where evidenced above.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Systemic stage-5 fix: regular rectangular windows emitted as single quads (not centroid fan-triangles), sculptor centre set to plan centre so outward offsets point out, openings/bands proud of 1.2 m wall panels, dark accent glazing with trim only as frame border; materials keep explicit baseColorFactor. Regression: bay rhythm/heights otherwise unchanged, no invented statue/spire/signage. First-floor elliptical arches (4 south flanking centre entrance, 4 east, 2 annex) with medallions retained, copper marquee on tension rods + entrance surround pilasters, sixth-floor stucco-panel entablature panels between smaller windows + cast-stone cornice, NW light-court L kept open (segmented flat roofs over south/east legs only, annex roof segmented), regular 9 south/8 east upper bays, invented corner sign blade removed. Footprint one-of-several (east L fragment, annex separate), Photos not-digitized label retained, anchor unverified. Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged (stage-3 judge, see JUDGE.md).

## Re-Judge — stage 5 (independent, 2026-12-31)

HELD, mean 3.10 (massing/roof 3.0, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.0); footprint_problem: too-small; publishable: false. Largest discrepancy: Footprint fragment (fp gate fails) and floating detached parapet frame above NW light-court/rear roof in render. Otherwise elliptical arches (4 south/4 east/2 annex), medallions, copper marquee, sixth-floor stucco-panel entablature, cornice and 9 south/8 east bays now read; medallions token. Full review in JUDGE.md (Re-Judge section). Index/county README sync is coordinator's.
