---
nrhp_ref: '100004513'
name: Parker's Dairy Palace
state: delaware
county: new_castle
city: New Castle
address: 2 Jay Dr.
gers_id: 3c96877a-8d6d-49d2-8352-22f06a2805df
overture_version: 1
status: finished
lon: -75.5941294125
lat: 39.6861738125
eave_height_m: 3.55
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004513.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004513.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004513
anchor:
  lon: -75.5941294125
  lat: 39.6861738125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f78370bb06e652c0338d81d0d5d743407343f8bc07e652c00afa66f6d4d7434002bc60cb06e652c071cb4752d2d743406eba0ace05e652c047600729d3d7434021efb0e405e652c04cc11a67d3d743401b4c1eaa04e652c02ebcdc71d4d7434045c82f7205e652c08ca438a2d6d74340974d25a806e652c09367a89bd5d74340f78370bb06e652c0338d81d0d5d74340
  bbox:
  - -75.5942223
  - 39.686106
  - -75.5940347
  - 39.6862376
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004513 — Parker's Dairy Palace

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate (geometry identical;
2-byte slug difference), pending judge. Status held pending independent judge.

## Evidence

NPS Text PDF (92 pp.) Section 7 read; Photos PDF is a placeholder PNG (not digitized), Figures 3-4 historic photos viewed. Quoted: "one-story, rectangular building constructed predominantly of concrete-block, with a prominent mid-century modern 'visual front' glass façade incorporating the front third of the building. It has a flat roof, featuring extended, rounded eaves and an aluminum awning at the façade" and "The roof is topped by a projecting neon sign, which features a large, tiled ice cream cone"; "two customer service window bays"; NW rear "two bays" small high windows, SE "three bays"; rear "single, centered opening". No Mapillary used.

## Match decision

Top candidate chosen (score 115 >= 34): GERS 3c96877a-8d6d-49d2-8352-22f06a2805df v1,
dist 0.0 m, area 123.2 m2, Overture height None, floors None,
name "Parker's Dairy Palace", evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Parker's Dairy Palace'"]. Identity confidence: confident — exact Overture name + point-in-footprint.
NRHP point [-75.59415299999995, 39.686172000000056] (never the anchor). Anchor = footprint ring
vertex-mean (-75.5941294125, 39.6861738125), unverified.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos/log.
3. Materials/refinement: palette/texture, trim, signature features.

Form modelled: Flat-roof one-story block, glass visual front wrapping front third, two service windows + counters, awning wrap, low brick base, rooftop sign panel + cone/scoop (lettering not modelled), bollards.
Heights: eave 3.55 m, total 6.4 m (see sculpt.py height note).
Render checked with pipeline/render_gltf_png.py; obvious errors fixed
(Parker glass-front/sign cone, St. Nicholas porch steps). Isometric renderer
triangulation shading artifacts remain on large wall planes.

## Uncertainties / footprint problems

Footprint 123.2 m2 (13.3x10.2 m stepped) vs 630 sq ft (58.5 m2) interior — outline evidently includes roof/awning overhang; walls inset, roof slab follows outline. Rounded eave profile approximated square. Anchor unverified.
Sign lettering/colors and exact wall inset inferred; bollards render cream (trim) not yellow.

## Stage 5 (fix round)
Judge HELD (3.3): roof slab/footprint far larger than 630 sq ft
building, reads as canopy over inset walls. Fix: walls rescaled to
8.0x7.4 m (~59 m2, documented 630 sq ft interior) centred in the
oversize footprint; roof reduced to ~0.9 m eaves (documented ~4 ft
rear overhang) with chamfered corners approximating rounded/streamlined
eaves; awning, sign panel/cone, counters and bollards rescaled to the
compact stand; side glass mullioned in 3 lights; texture ashlar ->
stucco (parged block), glass/roof colour darkened, accent muted.
Bollards remain trim cream (palette has no yellow; text says bright
yellow). Regression check: two service bays, central plate glass,
NW 2 / SE 3 rear windows, single rear door unchanged in count/order.
candidate.gltf rebuilt no-args, copied byte-identical to
rounds/stage-5.gltf; render checked vs Fig. 3.

## Judge reviews

# Judge review — 100004513 Parker's Dairy Palace (NJ3, separate critical judge, did not sculpt)

Final scores: 3.5/3.5/3.5/3.0/3.0 = 3.3
Verdict: HELD
Largest discrepancy: Roof slab/footprint outline is far larger than the 630 sq ft building, so the model reads as a big flat canopy over inset walls rather than the compact visual-front stand in Fig. 3.
footprintProblem: too-big

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: confident — exact Overture name "Parker's Dairy Palace", point-in-footprint, 2 Jay Dr.

Justification: Section 7 + Fig. 3 checked in cached Text PDF (Photos PDF is a placeholder); candidate rendered to judge-scratch-NJ3/100004513.png and viewed. Massing 3.5: one-story flat roof, glass visual front wrapping the front third, projecting sign panel with cone/scoop all present, but eaves are square not rounded/streamlined and the sign is a solid red slab with a crude cone, no lettering. Openings 3.5: two service-window bays, central plate glass, wrapped side glass, NW 2 / SE 3 small high rear windows and single centered rear door match the text; glazing is flat grey with little mullion rhythm. Features 3.5: awning wrap, service counters, low brick base and bollards present; bollards render cream, not the bright yellow of Section 7. Materials 3.0: white parged block intended but ashlar texture is wrong for parged concrete block, red base/sign over-saturated, glass uses roof grey. Footprint 3.0: 123.2 m2 outline vs 58.5 m2 interior evidently includes roof/awning overhang; walls inset and roof follows outline, so placement is right but scale/proportion suffer. Renderer triangulation shading on wall/glass planes not penalised beyond the above.

## Re-judge — stage 5 (NR9, separate judge, did not sculpt/fix)

Re-judge scores: 3.5/4/3.5/3.5/3 = 3.5
Verdict: PASS
Largest discrepancy: Overture footprint (123.2 m2) remains far larger than the documented 630 sq ft (58.5 m2) stand, so the correctly-sized model sits centred inside an oversize outline rather than rooting in it.
footprintProblem: too-big

Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Candidate (= stage-5, byte-identical) rendered to judge-scratch-NR9/100004513.png and compared with cache-NC3 Text Sec.7/Fig.3 and prior JUDGE.md. Stage-5 fix verified: walls rescaled to 8.0x7.4 m (~59 m2), roof reduced to ~0.9 m chamfered eaves approximating the rounded/streamlined profile, awning/sign/counters/bollards rescaled — no longer a canopy over inset walls; side glass now mullioned in three lights. Regression check: two service-window bays, central plate glass, NW 2 / SE 3 small high rear windows and single centred rear door unchanged in count/order; sign panel/cone present but crude and unlettered. Materials judged from palette/baseColor, not flat-render tan wall: WALL white [0.93,0.91,0.87] stucco texture (parged block, replacing wrong ashlar), glass/roof-material pale grey [0.72,0.73,0.74], trim cream [0.88,0.83,0.72] roof/awning, accent red [0.72,0.18,0.14] base/sign; bollards remain trim cream, not documented bright yellow.
Identity confidence: confident — exact Overture name "Parker's Dairy Palace", point-in-footprint, 2 Jay Dr.
