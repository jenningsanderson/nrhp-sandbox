---
nrhp_ref: '94000041'
name: Tribune Building
state: wyoming
county: Natrona
city: Casper
address: 216 E. 2nd St.
gers_id: 19728304-8e2a-44d4-9081-6fbf99e68b66
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; west-end placement in ~4x merged outline provisional, party
  walls unverified (Mapillary 0 panos), anchor east of model
footprint_problem: too-big
lon: -106.3228718
lat: 42.848973
eave_height_m: 10.1
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000041.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000041.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000041
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; west-end placement in ~4x merged outline provisional, party
    walls unverified (Mapillary 0 panos), anchor east of model
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.3228718
  lat: 42.848973
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (local extract overture-wy-00039.json)
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000e8b523e6a3945ac0051ac7a3af6c45407cee04fbaf945ac0b8205b96af6c4540cad067f6af945ac04656c8a6a66c454000f8f1e1a3945ac0934f34b4a66c4540e8b523e6a3945ac0051ac7a3af6c4540
  bbox:
  - -106.3232422
  - 42.848835
  - -106.3225021
  - 42.8491135
publishable: false
---

# 94000041 - Tribune Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-5.gltf`, byte-identical; stages 1-3 preserved unchanged in `rounds/`). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SW view) and visually compared with nomination photos 1/3. No generic generator, no photo textures, no Overpass; Mapillary checked at stage 5 for placement (below), no imagery used in the model. Index/county README/JUDGE are the coordinator's; not touched. Status: **HELD, stage-5 fix awaiting re-judge**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos 1 (south front) and 3 (SW street view) viewed. 1920 Italian Renaissance Revival, Garbutt/Weidner/Sweeney for J.E. Hanway/Casper Tribune; three-story brick, 104 ft N-S x 52 ft E-W, Lots 10-11 Block 6, north side of E. 2nd St., flanked west by Wyoming National Bank Building and east by Fashion Crossroads. By nomination the brick was painted white with dark-brown limestone/terra-cotta trim. South: recessed centre entrance flanked by plate-glass display windows, limestone pedimented end entrances, secondary cornice with incised sign band ("TRIBUNE BUILDING"/"J.E. HANWAY"/"APARTMENTS"), second story five centre casements with transoms plus two arched end windows, third story three triple double-hung groups over a brick belt course, ornate projecting bracketed cornice with terra-cotta geometric detail, red clay tile cornice roof (later asphalt-covered), brick chimneys at both cornice ends. North alley: industrial sash sets, arched third-story windows, steel fire escape and delivery door, flat-roofed masonry elevator-shaft penthouse.

## Match decision / footprintProblem evidence

Named Overture footprint 19728304 (v2, OSM+Microsoft ML, "Tribune Building", height 9.70 m) is 60.4x30.9 m: depth matches the documented 104 ft, width is roughly four times the documented 52 ft, so it is merged with the east neighbour(s) of similar proportions. The NRHP point falls just west, inside the bank-side footprint 519ef114. Modelled the documented 15.85 m-wide block at the west end of the outline, against the bank; the east remainder is not modelled as Tribune. footprintProblem: `too-big` (single value). Anchor is the merged outline's ring vertex-mean, east of the modelled block, unverified — placement within the outline is the main uncertainty.

## Stages

1 Massing: three-story documented block, flat asphalt roof, sloped tile cornice roof, elevator penthouse. 2 Openings/features: centre/display/end entrances, five centre casements, arched end windows, three triple third-story groups, north sash/arched windows, delivery door, fire-escape balconies, end chimneys. 3 Materials: sign-band/secondary cornice, belt course, bracket frieze and projecting cornice, ground piers, kickplate band, foundation, brick texture.

## Palette / heights

White-painted brick (wall, as photographed/nominated), dark-brown trim/accent, red clay tile cornice slope, dark asphalt flat roof. Heights estimated from photo proportions; eave 10.1 m, total 11.3 m (Overture merged height 9.70 m noted).

## Gaps / unmodelled complex members

Sign-band lettering not modelled (incised ticks only); east merged remainder (Fashion Crossroads side) not modelled; exact Tribune extent within the merged outline still provisional at the west end after the stage-5 verification attempt below; party-wall sides blank as documented by adjacency.

## Stage 5 fix (judge 3.00 HELD) — placement check attempted, not verified

Placement verification was sought and did **not** verify the party walls. Cached nomination: 216 E. 2nd St., Lots 10–11 Block 6, north side of E. 2nd St., flanked west by Wyoming National Bank Building and east by Fashion Crossroads — adjacency only, no parcel/party-wall fix in the package. Mapillary (custom connector, searched 2026-12-30): 0 panoramas within 250 m of the anchor; 9 non-pano images in a ~330 m bbox, all 2014, creator `lyonwj`, CC BY-SA 4.0, located 100–170 m south/southeast, none showing the E. 2nd St. frontage (nearest checked visually: a plaza/statues SE of the block). No Mapillary imagery was used in the model; attribution recorded here per CC BY-SA. The documented 52 ft block therefore remains at the west end on adjacency reasoning, explicitly provisional; footprint_problem stays `too-big`, anchor remains the merged outline's ring vertex-mean (east of the model), unverified.

Facade/material fixes: centre entrance recessed behind proud piers/header with set-back glazed leaves; arched end windows lowered with light tympanums so sash tops align with the centre transom line; tile cornice slope deepened to photo-1 proportion; pedimented end entrances enlarged with surround pilasters; bracket frieze rebuilt as discrete dark brackets plus alternating geometric terra-cotta blocks/diamonds on a light band; sign band white with incised ticks in three word groups (unlettered); trim material recoloured dark brown (limestone/terra cotta, not cream) with white sash frames overlaid per photo 1; chimneys brick (roof material), penthouse cap asphalt (accent), kickplates dark. Render re-done (SW, plus a south check view) and compared with nomination photos 1/3.

## Judge reviews

# Independent judge — 94000041 Tribune Building (stage 3)

Independent judge; I did not sculpt this model. Ship-everything applies: HELD below means below the pass bar and needing a fix round, not withheld.

## Evidence viewed

- Nomination Section 7 (cached `94000041.txt`, Section 7 pp. 10–12): 1920 Italian Renaissance Revival, three-story brick, 104 ft N–S × 52 ft E–W, Lots 10–11 Block 6, north side of E. 2nd St.; flanked west by Wyoming National Bank Building, east by Fashion Crossroads (similar proportions/style); brick painted white with dark-brown limestone/terra-cotta trim by nomination. South: recessed centre entrance flanked by plate-glass display windows, limestone pedimented end entrances (doors replaced by display windows, surrounds remain), secondary cornice with incised sign band ("TRIBUNE BUILDING" / "J.E. HANWAY" / "APARTMENTS"), board-and-batten kickplates, second story five centre casements with transoms plus two arched end windows (arch tops aligned with transom line), third story three triple double-hung groups over brick belt course, ornate projecting bracketed cornice with terra-cotta geometric detail (circles/diamonds/squares, painted dark brown), red clay tile cornice roof later asphalt-covered, brick chimneys at both cornice ends. North alley: industrial sash sets, arched third-story windows, steel fire escape and delivery door, flat-roofed masonry elevator-shaft penthouse.
- Nomination photos viewed in cache: `94000041-ph-01.png` (south front: white facade, dark trim, tile cornice slope, end chimneys, bank mesh facade at left/west, neighbour at right/east) and `94000041-ph-03.png` (SW street view: Tribune between bank and east neighbour row).
- Model: `render.png` (SW view), `README.md`, `sculpt.py` geometry (block x −30.05..−14.20 = 15.85 m wide at west end of a 60.4×30.9 m outline), glTF materials (white wall, cream trim, red-brown roof, dark accent).
- Hash check: `candidate.gltf` sha256 `1246b74f921baae113ecb8a4ffb79127ee434a11c8e87c7454fa77f167fee548` == `rounds/stage-3.gltf` (identical). Verified.

## Identity / footprint check

The named Overture footprint `19728304-…` ("Tribune Building", height 9.70 m) is 60.4×30.9 m: depth matches documented 104 ft, but width is roughly four times the documented 52 ft — merged with the east neighbour(s). The model correctly refuses to model the whole outline as Tribune and instead places a documented 15.85 m-wide block at the west end against the bank. That placement is plausible (Section 7 adjacency, photo 3) but unverified: the NRHP point falls just west inside the bank-side footprint, no party-wall/parcel evidence in the package fixes the block's exact east–west offset within the merged outline, and the anchor is the merged outline's ring vertex-mean ~22 m east of the modelled block, unverified. A provisional placement inside a merged outline cannot be passed on facade appearance alone, however good the facade is.

footprintProblem: too-big

## Scores

| Category | Score | Basis |
|---|---:|---|
| Massing | 3.5 | Documented three-story 52×104 ft block, flat roof, cornice slope, elevator penthouse, blank party walls; docked because west-end placement within merged outline is provisional and penthouse/chimney scale is approximate. |
| Openings | 3.5 | South counts right (centre entrance, 2 display windows, 2 end entrances, 5 casements, 2 arched ends, 3 triple groups) and north sash/arched/delivery set present; centre entrance is flat, not recessed; arched end windows too tall/full-arched vs photo alignment with transoms. |
| Features | 3.0 | Sign band (unlettered), secondary cornice, belt course, bracket frieze, projecting cornice, pediments, kickplate, fire escape attempted; pediments tiny, bracket/geometric terra-cotta detail reads as a dark band, tile cornice slope nearly invisible (thin red line in render vs prominent slope in photo 1). |
| Materials | 3.0 | White-painted brick correct; but trim is cream where Section 7/photos give dark-brown limestone/terra-cotta (sign band and kickplate should not read cream), chimneys white not brick, red roof material also caps the penthouse. |
| Footprint | 2.0 | Too-big merged outline (~4× documented width); modelled block at west end is an unverified placement, anchor east of the model and unverified. |
| **Mean** | **3.00** | |

Verdict: HELD

Pass-bar assessment: pass requires mean ≥3.5, no category <3, footprint ≥3. Mean 3.00 and footprint 2.0 fail the bar despite a competent facade. The blocker is placement evidence, not appearance: until the block's position within the merged outline is verified, this cannot pass.

## Largest remaining discrepancy

Placement uncertainty inside the merged footprint: the shipped block occupies the western quarter of a 60.4 m outline on adjacency reasoning alone, with the anchor ~22 m east of the model — if the true party walls sit even one bay east or west, the model overlaps the bank or Fashion Crossroads on the map while looking correct in isolation.

## Specific fixes

1. Verify placement before any quality pass: fix east/west party walls from parcel/lot data (Lots 10–11 Block 6), a dated aerial/street-level source, or footprint splitting against the bank and Fashion Crossroads outlines; then re-anchor to the modelled block's sculpt origin and record the evidence. Keep footprintProblem too-big until the source outline is split.
2. Recess the centre entrance with flanking display windows and brick pier as documented; lower/flatten arched end windows so arch tops align with the centre transom line.
3. Make the cornice read: deepen the tile cornice slope to photo proportion, enlarge pedimented end-entrance surrounds, and give the bracket frieze discrete brackets + geometric terra-cotta blocks instead of a continuous dark band; letter or incise the sign band.
4. Correct materials: dark-brown trim for limestone/terra-cotta elements (sign band, cornices, pediments), brick chimneys, asphalt cap on penthouse (reserve red tile for the cornice slope).
5. Re-render from south and SW after fixes and compare directly with photos 1/3 (chimney height, cornice projection, ground-floor pier rhythm).

## Re-judge (stage 5)

Independent re-judge; I did not sculpt or fix this model. Ship-everything applies: HELD means below the pass bar, not withheld. Evidence: stage-3 judge above (nomination Section 7 + photos 1/3), stage-5 README fix note including its placement-verification attempt, `render.png` (SW view, viewed, incl. enlarged crop), glTF materials/bbox. Hash check: `candidate.gltf` sha256 `5bba8451cff17bb5811b59f56e0eaf6f85aede9172e20262598aaa73a47f1971` == `rounds/stage-5.gltf` (byte-identical). Verified.

Identity: the modelled object is the documented three-story 52×104 ft Tribune block, but its placement remains provisional and unverified. The named footprint `19728304-…` is 60.4×30.9 m (depth matches 104 ft, width ≈4× the documented 52 ft — merged with the east neighbour[s]); the block sits at the west end (local x −30.5..−13.8) against the bank on adjacency reasoning alone. Stage 5 sought verification and did not get it: the nomination gives address/lots/adjacency only, and Mapillary had no imagery of the E. 2nd St. frontage (0 panoramas within 250 m; nearest checked image a plaza SE of the block, none used). Anchor remains the merged outline's ring vertex-mean, east of the model, unverified. A provisional placement inside a merged outline is not passed on facade appearance, however improved.

footprintProblem: too-big

| Category | Score | Basis |
|---|---:|---|
| Massing | 3.5 | Documented three-story block, flat asphalt roof, elevator penthouse, blank party walls, brick end chimneys; docked for provisional west-end placement and approximate penthouse/chimney scale. |
| Openings | 4.0 | South counts correct, centre entrance now recessed behind piers/header, arched end windows lowered to the transom line, north sash/arched/delivery set retained; display/end glazing reads very dark and flat. |
| Features | 3.5 | Discrete bracket frieze with geometric terra-cotta blocks, enlarged pedimented end entrances, sign band with incised word-group ticks; tile cornice slope still reads as a thin red line in the render vs the prominent slope in photo 1, and the sign band is unlettered. |
| Materials | 4.0 | White-painted brick, dark-brown limestone/terra-cotta trim ([0.23,0.17,0.13], no longer cream), brick chimneys, asphalt penthouse cap, dark kickplates — matches Section 7/photos. |
| Footprint | 2.0 | Too-big merged outline (~4× documented width); west-end placement unverified after a documented verification attempt, anchor east of the model and unverified. |
| **Mean** | **3.40** | |

Verdict: HELD

Pass-bar assessment: mean 3.40 < 3.5 and footprint 2.0 < 3 — fails, despite no category below 3 and a materially improved facade. The blocker remains placement evidence, not appearance: until the party walls are fixed from parcel/lot data, a dated aerial/street-level source, or footprint splitting, this cannot pass.

## Largest remaining discrepancy

Placement uncertainty inside the merged footprint, unchanged from stage 3: the block occupies the western quarter of a 60.4 m outline on adjacency reasoning alone, with the anchor east of the model — if the true party walls sit even one bay east or west, the model overlaps the bank or Fashion Crossroads on the map while looking correct in isolation.

Regression check (stage 3 → 5): no regression found. Bbox is essentially unchanged (16.6→16.8 m wide, same depth/height and west-end offset); recessed entrance, lowered arched windows, discrete brackets, enlarged pediments, dark-brown trim, brick chimneys and asphalt penthouse cap are additive/corrective. Stage-3 fixes 2–4 are substantially addressed (cornice slope still weak in render); fix 1 (placement verification) was attempted, did not verify, and remains the blocker.
