# Bannock County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-bannock-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 30 · sculpt scripts: 22 · packages built: 22 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 30, "finished": 10, "held": 12, "queued": 0, "unmatched": 8, "publishableRefs": 10}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100007013](100007013/README.md) | Bethel Baptist Church | Pocatello | `4552a226-13ff-4d83-b4de-8b7887e8976b` | finished | PASS | 4.0 |
| [73000679](73000679/README.md) | Pocatello Carnegie Library | Pocatello | `fedc3551-13de-406e-bc34-6f56b1536925` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [73000680](73000680/README.md) | Standrod House | Pocatello | `5584c14a-a8a2-4990-8cb5-70c65091a587` | finished | PASS | 3.8 |
| [77000452](77000452/README.md) | Pocatello Federal Building | Pocatello | `a585e87e-6b66-42b6-b6bb-0dd4a8bb915c` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}] |
| [77000453](77000453/README.md) | Sullivan-Kinney House | Pocatello | `49af56f4-d04d-449a-ac01-cababf7da42d` | finished | PASS | 3.6 |
| [78001043](78001043/README.md) | Hood, John, House | Pocatello | `c3b2cd65-fb0f-4c50-ba61-bdd195b8e194` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/2 = 3.00'}] |
| [78001044](78001044/README.md) | St. Joseph's Catholic Church | Pocatello | `999c8210-98f1-4e00-92ca-2fa0a3ce8f6d` | finished | PASS | 4.2 |
| [78001045](78001045/README.md) | Trinity Episcopal Church | Pocatello | `d5982d5d-1218-4494-b1cd-222f296dff33` | finished | PASS | 3.6 |
| [79000770](79000770/README.md) | Riverside Inn | Lava Hot Springs | `b58d3702-0036-4f3c-87f1-8063d57dc859` | finished | PASS | 3.8 |
| [79000771](79000771/README.md) | McCammon State Bank Building | McCammon | `e687c0f2-7130-415e-87df-7efa8155c4f4` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}] |
| [79000772](79000772/README.md) | Brady Memorial Chapel | Pocatello | `310599a3-ad79-4f6c-82d1-b95de5276b83` | finished | PASS | 4.2 |
| [79000773](79000773/README.md) | Church of the Assumption | Pocatello | `7c745cb6-60f2-493c-ae3a-af7441a0fdb0` | finished | PASS | 3.8 |
| [80001292](80001292/README.md) | Whitestone Hotel | Lava Hot Springs | `6588273a-6ac1-4077-bf9a-e3291a280ce7` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [80001293](80001293/README.md) | Harkness, H. O., Stable Building | McCammon | `2e3cce69-c72c-4c26-87d4-956bace12eb1` | held | HELD | [{'label': 'Re-Judge', 'scores': 'mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.'}, {'label': 'Final', 'scores': '3/3/3/3/2.5 = 2.90'}] |
| [83000259](83000259/README.md) | Hyde, William A., House | Pocatello | `e7d5b1c5-4e4b-4340-bdf9-41cb1695b8f8` | held | HELD | [{'label': 'Re-Judge', 'scores': 'mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.'}, {'label': 'Final', 'scores': '2.5/3/3/3.5/2.5 = 2.90'}, {'label': 'Re-Judge', 'scores': 'mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.'}, {'label': 'Final', 'scores': '3/3/3.5/3.5/2.5 = 3.10'}] |
| [85000057](85000057/README.md) | Quinn Apartments | Pocatello | `d5f66c71-6d26-4d27-8f23-5d132173eacb` | finished | PASS | [{'label': 'Re-Judge', 'scores': 'mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.'}, {'label': 'Final', 'scores': '3.5/3/3/3.5/4 = 3.40'}, {'label': 'Re-Judge', 'scores': 'mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4 = 3.60'}] |
| [85002159](85002159/README.md) | Rice-Packard House | Pocatello | `ebfa9985-d10e-44b1-a9d2-4ec253272f5b` | held | HELD | [{'label': 'Re-Judge', 'scores': 'mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.'}, {'label': 'Final', 'scores': '2.5/2.5/2.5/3/4 = 2.90'}, {'label': 'Re-Judge', 'scores': 'mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.'}, {'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [85003425](85003425/README.md) | Woolley Apartments | Pocatello | `15c0e1e4-e651-435c-8282-6e3c01759543` | held | HELD | [{'label': 'Re-Judge', 'scores': 'mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.'}, {'label': 'Final', 'scores': '3.5/3.5/3/3/3 = 3.20'}] |
| [90001737](90001737/README.md) | A. F. R. Building | Pocatello | `9afdca6b-1ed4-4357-82ed-3a17bc751f62` | held | HELD | [{'label': 'Re-Judge', 'scores': 'mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.'}, {'label': 'Final', 'scores': '3/3/3/3/2.5 = 2.90'}] |
| [93000994](93000994/README.md) | Idaho State University Administration Building | Pocatello | `d04fe591-24ea-4576-ae85-6275df15f748` | held | HELD | [{'label': 'Re-Judge', 'scores': 'mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.'}, {'label': 'Final', 'scores': '2.5/3/2.5/3.5/3 = 2.90'}] |
| [97000764](97000764/README.md) | Lava High School Gymnasium | Lava Hot Springs | `7cc8e550-376e-4c47-8bc7-6ddf79b9d2e4` | held | HELD | [{'label': 'Re-Judge', 'scores': 'mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.'}, {'label': 'Final', 'scores': '3/3/3/3.5/2.5 = 3.00'}] |
| [99001474](99001474/README.md) | L.D.S. Ward Building | Lava Hot Springs | `6d500719-18ab-4a99-a35b-6f22f53f6aba` | held | HELD | [{'label': 'Re-Judge', 'scores': 'mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.'}, {'label': 'Final', 'scores': '3/3/2.5/3.5/4 = 3.20'}] |

## Census refs without a sculpt script yet

- 03000102 Pocatello Westside Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000126 Lincoln--Johnson Avenues Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08000249 Old Town Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000306 Fort Hall — status unmatched, held: site: tier S, never forced into a building footprint
- 82002505 Pocatello Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84001008 Idaho State University Neighborhood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001361 East Side Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96000946 Pocatello Warehouse Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
