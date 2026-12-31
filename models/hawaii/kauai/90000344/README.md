---
nrhp_ref: 90000344
name: Hanalei Elementary School
state: hawaii
county: Kauai
city: Hanalei
address: Kuhio Hwy.
gers_id: 4bfe6296-e13c-45d8-a15c-afd88c2346cd
status: finished
held_reason: null
lon: -159.495513
lat: 22.204442874999998
eave_height_m: 3.9
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000344
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: f7263cb5-3bae-4093-9023-4409a8e3f1db
  judge_agent: 7a02a3cc-9ed3-4c5b-8160-4ef76f6c122b
  fix_agent: 54ab0c24-175b-46dc-a89e-569a23764dac
  rejudge_agent: 7747475d-7935-48aa-8bbd-b0fafa741b25
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -159.495513
  lat: 22.204442874999998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000042cc2555dbef63c0677dca31593436404eed0c53dbef63c0632827da55343640e90df791dbef63c0632827da553436400150c58ddbef63c0bbeead484c34364055de8e70daef63c05ce674594c343640255af278daef63c01d01dc2c5e3436409626a5a0dbef63c0dc114e0b5e343640a1478c9edbef63c0677dca315934364042cc2555dbef63c0677dca3159343640
  bbox:
  - -159.49556
  - 22.204289
  - -159.495415
  - 22.204562
publishable: true
---

# 90000344 — Hanalei Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf` plus `stage-5.gltf` (judge fix round).
Stage-5 = candidate, hash-identical to a fresh no-arg run. Judge review
in `JUDGE.md` (HELD, see below).

## Evidence (Section 7 read; Photos PDF viewed, 1989 SHPO)

- "single story, five (5) classroom building, of wood construction, with a red
  gable roof of corrugated metal… abbreviated-U shaped… approximately 6,000
  square feet… distinguished by an inset lanai and a hipped roof entry" (1926)
- "exterior surface of vertical wooden members with cream colored paint"
- "abbreviated 'U' shape is created by lavatories projecting on each end. A
  prominent, hipped gable projection accentuates the central entry. The end
  projections feature similar hipped roof design."
- "A lanai, sheltered by the overhanging eaves of the roof, runs along the
  front of the building. Eight (8) large square posts support the lanai roof
  and a simple metal balustrade runs the length of the lanai"
- "All rooms are entered off the lanai through single doors with five (5)
  panels"; cement steps centre and each end.
- Photo 1 (front, looking SE): long lanai facade, end projections. Photo 2
  (rear, looking NW): tall rear window groups, low red roof.

## Match decision

Chosen GERS `4bfe6296-e13c-45d8-a15c-afd88c2346cd` (Microsoft ML,
point-in-footprint, 408.1 m², extent 14.9×30.2 m, long axis N-S, front/lanai
west). Plan follows footprint extent (x −4.8…10.1, y −17…13.2). Caveat: the
ML polygon is inset only over a mid-west segment (lanai roof merge), whereas
text/photo show the lanai running the front between end projections — modelled
full-length per evidence, flagged. Anchor = footprint ring vertex-mean
(−159.495513, 22.204442875), never the NRHP point. Matched building only;
later campus buildings (e.g. 363 m² candidate 18.4 m east) not modelled.

## Model / stages / palette / heights

1. Massing: main classroom bar, end lavatory projections, central entry
   projection; red gable roof, hipped end/entry roofs.
2. Openings/features: inset lanai deck + square posts, five-panel doors,
   rear window groups, end windows (all rebuilt to documented counts in
   stage 5; only six posts were actually built at this stage).
3. Refinement: metal balustrade, centre/end cement steps, eave trim, exposed
   rafter brackets. Rendered vs Photos 1–2; roof pitch lowered and lanai post
   height trimmed after render review.

Palette: cream vertical-board walls (clapboard texture approximation), red
corrugated roof, dark accent. Heights: eave 3.9 m, ridge 5.8 m — photo
proportion + single-story form; footprint 408 m² vs nomination ~6,000 sq ft
(557 m² incl. lanai) noted. Gaps/inference: classroom door count/positions
from text rhythm, unseen details inferred, hipped-gable entry approximated
as hip.

## Judge summary + stage 5

Independent judge (see `JUDGE.md`, unedited): **HELD**, scores 3.5/2.5/2.5/3.5/4.0 = 3.20.
Fix instructions applied in stage 5 as follows; no score is claimed for
stage 5 until independent re-judge.

5. Fix round (stage-5, after judge HELD 3.20): lanai shed roof added
   under the main eave so all eight large square posts (entry-bay posts
   included — six were built before, README claim corrected) carry a roof;
   rear wall rebuilt as four groups of five narrow double-hung sash plus
   two groups of four glass transoms (transom positions between groups
   inferred), end walls group-of-five plus single lavatory window, front
   projections tripartite windows with projecting lintels; wire-mesh
   transom line run the length of the front above the doors and a fifth
   classroom door added; solid base replaced by lath facing below the
   deck; end-projection eaves/hips lowered toward Photo 1. Rendered vs
   Photos 1–2. Awaiting independent re-judge; status held/provisional.

## Judge reviews

# Independent Judge — 90000344 Hanalei Elementary School

Sculptor agent id: f7263cb5-3bae-4093-9023-4409a8e3f1db
Judge agent: 7a02a3cc-9ed3-4c5b-8160-4ef76f6c122b (independent)

## Method / evidence

Read Section 7 first (Text PDF pp.2, 5): 1926 single-story five-classroom
wood building, red corrugated-metal gable roof, abbreviated-U from lavatory
projections at each end, prominent hipped-gable central entry, similar
hipped end projections, inset lanai along the front sheltered by overhanging
eaves on eight large square posts with simple metal balustrade, five-panel
doors off lanai, wire-mesh transoms above front doors, tripartite windows
on projecting front walls, rear (south) wall four groups of five double-hung
sash plus two groups of four glass transoms, east/west end walls one group
of five sash plus one lavatory window each, raised ~2 ft on posts with lath
facing below lanai deck. Viewed Photos PDF pp.1–4 (Photo 1 front looking
SE, Photo 2 rear looking NW). Rendered `candidate.gltf` with
`pipeline/render_gltf_png.py` plus multi-azimuth sheet vs both photos.
Footprint fit vs candidates.json: chosen 4bfe6296, Microsoft ML,
point-in-footprint, 408.1 m², extent 14.9×30.2 m. README checked only
after evidence/render pass.

## Scores

- Massing 3.5/5: long classroom bar, end projections and central entry
  give the abbreviated-U and the low red gable reads well against Photo 1;
  but the lanai is effectively roofless — the main gable covers only the
  bar, so the front posts support nothing — and end projections rise to
  full eave height where the photo shows them lower under their hips.
- Openings 2.5/5: rear wall has six single wide panels where Section 7
  specifies four groups of five double-hung sash (plus transom groups,
  absent); end walls have single panels instead of a group of five plus a
  lavatory window; projecting front walls lack the tripartite window;
  front doors (four, not five classrooms' worth) lack the wire-mesh
  transom line.
- Features 2.5/5: balustrade and centre/end steps present, but only six
  lanai posts are actually built — the eight-post loop skips the two at
  the entry, contradicting the README's "eight square posts" claim — and
  they are thin trim boxes, not large square posts carrying a lanai roof.
  Lath facing under the deck is a solid trim base; rafter brackets sit on
  a line inside the lanai, not at the eave.
- Materials 3.5/5: cream vertical-board walls and red corrugated roof
  match text/photo; texture is clapboard approximation, honestly noted.
- Footprint fit 4.0/5: point-in-footprint ML polygon, model extent
  14.7×29.3 m vs footprint 14.9×30.2 m, plan ~358 m² vs 408.1 m²; the
  mid-west inset caveat (lanai modelled full-length per text/photo) is
  honest and the fit is genuinely good.

Final scores: 3.5/2.5/2.5/3.5/4.0 = 3.20

Largest discrepancy: openings — the documented regular sash groups
(4×5 rear, 5+1 ends, tripartite fronts, transom lines) are all collapsed
to single dark panels or omitted, losing the building's bay rhythm on
every elevation except the lanai front.

## Regression / detail pass

- Window regularity: FAIL — regular five-sash groups replaced by six
  evenly spaced single panels at the rear (wrong count and wrong module);
  end/front windows single panels of three different widths.
- Silhouette details: hipped entry and end hips present in kind; central
  hip is a full hip approximation of a hipped gable (noted in README);
  lanai posts floating free of any roof is the worst silhouette error
  against Photo 1.
- Complexity without evidence: none; defects are omissions and the
  six-vs-eight post shortfall against the README claim.

Identity: secure — point-in-footprint, extent and abbreviated-U form agree
with nomination and photos; no identity question separate from geometry.

Verdict: **HELD**

## Fix instructions for sculptor

1. Extend the main roof eave (or a lanai shed under it) over the lanai so
   the posts carry a roof, per text and Photo 1; build all eight large
   square posts (entry bay posts included) and correct the README claim.
2. Rebuild rear openings as four groups of five narrow double-hung sash
   plus two groups of four transoms; end walls as group-of-five plus
   single lavatory window; front projections with tripartite windows.
3. Add the wire-mesh transom line above front doors and a fifth classroom
   door rhythm; replace solid base with lath facing below the deck.
4. Lower end-projection eaves/hips toward Photo 1 proportions.

## Independent re-judge — stage 5

Re-judge agent: 7747475d-7935-48aa-8bbd-b0fafa741b25 (independent; sculpted/fixed none of this tranche)
Method: Section 7 + Photos 1 (front) and rear photo re-read/viewed; candidate
(= stage-5, hash-identical) rendered multi-azimuth beside stage-3; footprint vs
candidates.json 4bfe6296 (Microsoft ML, point-in-footprint, 408.1 m²,
14.9×30.2 m).

- Massing 4.0/5: long classroom bar, abbreviated-U end projections (eaves/hips
  now lowered toward Photo 1) and central entry read correctly; the lanai now
  has a shed roof under the main eave so the posts carry a roof.
- Openings 4.0/5: rear wall is four groups of five narrow sash plus two groups
  of four transoms, end walls group-of-five plus lavatory window, projecting
  fronts tripartite, five classroom doors with a wire-mesh transom line;
  transom-group positions are inferred and sash subdivision is mullion-only.
- Features 3.5/5: eight large square posts are built, balustrade, centre/end
  steps, lath facing below deck and lanai-eave rafter ends present; two of the
  eight posts fall inside the central entry projection volume, so six read as
  free lanai posts in the front view, and the lanai shed crosses the entry hip.
- Materials 3.5/5: cream vertical-board walls and red corrugated roof match
  text/photo; clapboard texture is an approximation, honestly noted.
- Footprint fit 4.0/5: point-in-footprint polygon, model extent ~14.7×29.3 m
  vs footprint 14.9×30.2 m; mid-west ML inset caveat (lanai full-length per
  text/photo) is honest.

Re-judge scores: 4.0/4.0/3.5/3.5/4.0 = 3.80

Largest discrepancy: two of the eight lanai posts are embedded in the central
entry projection rather than reading as free posts carrying the lanai roof.
Regression vs stage-3: none material; roofed lanai, documented sash counts,
transom line, fifth door, lath base and lowered ends all improved on stage-3.
Identity: secure — point-in-footprint, extent and abbreviated-U form agree
with nomination and photos.
Verdict: **PASS** (mean 3.80 ≥ 3.5, no score < 3, footprint fit 4.0 ≥ 3)
Remaining fix: optional only — shift the two entry-bay posts clear of the
entry projection / trim the lanai shed around the entry hip.
