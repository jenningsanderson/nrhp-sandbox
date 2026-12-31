# Laramie County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-laramie-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 59 · sculpt scripts: 42 · packages built: 42 · package failures: 0 · census refs without sculpt: 18
- Index counts: `{"entries": 59, "finished": 14, "held": 27, "queued": 0, "unmatched": 18, "publishableRefs": 14}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001191](00001191/README.md) | Federal Office Building--Cheyenne | Cheyenne | `23b092c9-5bbd-49c2-83f3-4c4414498144` | finished | PASS | 3.8 |
| [03001024](03001024/README.md) | Cheyenne Flour Milling Company | Cheyenne | `c393ac1c-42b1-46c4-9647-5e0eeabe6480` | finished | PASS | 3.5 |
| [03001025](03001025/README.md) | Texas Oil Company | Cheyenne | `c701dc61-4c18-4982-9a14-406b28923812` | finished | PASS | 3.7 |
| [03001026](03001026/README.md) | Laramie County Milk Producers Cooperative Association | Cheyenne | `6f076280-fa73-4f76-8c02-0a7147d486f0` | finished | PASS | 3.5 |
| [03001028](03001028/README.md) | McCord-Brady Company | Cheyenne | `c21ed16d-6165-4908-8b03-0a95880f79db` | finished | PASS | 3.5 |
| [03001029](03001029/README.md) | Wyoming Fuel Company | Cheyenne | `24552bfc-93df-482f-90a9-a21e9cb4e52c` | held | HELD | 3.1 |
| [03001030](03001030/README.md) | Continental Oil Company | Cheyenne | `e7f7fdbf-56ba-48de-bb81-425f026b8b84` | held | HELD | 2.9 |
| [05000698](05000698/README.md) | Cheyenne High School | Cheyenne | `90995efa-528f-4c40-b7bd-1f1917b542d5` | finished | PASS | 3.5 |
| [05000699](05000699/README.md) | Lulu McCormick Junior High School | Cheyenne | `fccd480f-160a-4799-9687-74d59070afae` | held | HELD | 3.3 |
| [05000700](05000700/README.md) | Mabel Fincher School | Cheyenne | `0387d95c-0837-4ed5-b353-44429528e33b` | held | HELD | 3.4 |
| [05000701](05000701/README.md) | Deming School | Cheyenne | `2469b849-53f2-4519-85e4-9aa9133b2243` | finished | PASS | 3.5 |
| [05000703](05000703/README.md) | Park Addition School | Cheyenne | `d7c6b397-798b-4008-880a-df025c0c098b` | held | HELD | 3.2 |
| [05000704](05000704/README.md) | Churchill Public School | Cheyenne | `cbdf73fe-f617-427d-b0ec-006f3ed8191b` | held | HELD | 3.3 |
| [05000705](05000705/README.md) | Hebard Public School | Cheyenne | `a0bc7d4c-2aa9-4805-b7e7-0b9b8f09ee59` | finished | PASS | 3.7 |
| [05000706](05000706/README.md) | Johnson Public School | Cheyenne | `90995efa-528f-4c40-b7bd-1f1917b542d5` | held | HELD | 3.3 |
| [05000707](05000707/README.md) | Storey Gymnasium | Cheyenne | `8ec4c009-8262-42bb-9235-14f0cf6ebb42` | finished | PASS | 3.5 |
| [100001052](100001052/README.md) | United States Post Office and Court House | Cheyenne | `0a587476-e10f-4606-b1d6-4aed35c9ef9c` | held | HELD | 3.4 |
| [100001575](100001575/README.md) | Mt. Sinai Synagogue | Cheyenne | `848c2623-b93f-4da3-940a-dd787c5b0a97` | held | HELD | 3.2 |
| [13000239](13000239/README.md) | Cheyenne Veterans Administration Hospital Historic District | Cheyenne | `5a3dbca9-eab1-41ec-bd42-77d17e59f6e3` | held | HELD | 2.7 |
| [69000192](69000192/README.md) | Governor's Mansion | Cheyenne | `1c375e43-a273-427d-b359-c0b3308493ae` | finished | PASS | 3.6 |
| [70000673](70000673/README.md) | St. Mark's Episcopal Church | Cheyenne | `0012483f-db52-4e7a-aa66-8d8bfb2d1dc1` | held | HELD | 3.0 |
| [73001933](73001933/README.md) | Atlas Theatre | Cheyenne | `fc6e3d37-78f5-4d8e-b45f-5426c7071b77` | held | HELD | 3.2 |
| [73001934](73001934/README.md) | Union Pacific Railroad Depot | Cheyenne | `66448b10-fca9-4766-bacd-42e302a2bed5` | held | HELD | 2.9 |
| [73001935](73001935/README.md) | Wyoming State Capitol | Cheyenne | `51a89435-1bcf-4e90-9337-3d743f90923d` | held | HELD | 3.4 |
| [74002026](74002026/README.md) | St. Mary's Catholic Cathedral | Cheyenne | `c0b7fe96-b585-47e9-94d1-8ea2eef6f288` | held | HELD | 3.2 |
| [75001902](75001902/README.md) | First United Methodist Church | Cheyenne | `ba92d95c-b614-4165-8f68-4f2240971572` | held | HELD | 3.2 |
| [75001904](75001904/README.md) | Frewen, Moreton, House | Cheyenne | `925d9457-7e7a-44d9-abbb-b2b488ba8221` | held | HELD | 2.9 |
| [76001955](76001955/README.md) | Nagle-Warren Mansion | Cheyenne | `962a2e6b-052c-4f04-a6f9-c64e8a13d718` | held | HELD | 3.3 |
| [78002828](78002828/README.md) | City and County Building | Cheyenne | `f75458e8-3f0d-44d4-b140-864897c24437` | finished | PASS | 3.8 |
| [78002829](78002829/README.md) | Van Tassell Carriage Barn | Cheyenne | `62222fd9-27d9-4ab1-8f18-d40904766c5c` | finished | PASS | 3.5 |
| [79002610](79002610/README.md) | Baxter Ranch Headquarters Buildings | Cheyenne | `d8e95e24-50f1-4857-b8d1-f1be17e3b8ce` | held | HELD | 3.3 |
| [79002611](79002611/README.md) | Castle on 19th Street | Cheyenne | `2457556a-0068-4ef4-9e07-3c5695ebe039` | finished | PASS | 3.6 |
| [79002612](79002612/README.md) | Crook House | Cheyenne | `d953b898-8a57-43bf-bb28-0728967cc280` | held | HELD | 3.2 |
| [79002613](79002613/README.md) | Keefe Row | Cheyenne | `07759b04-fcc5-45bc-849e-7064121e90fa` | held | HELD | 3.1 |
| [79003679](79003679/README.md) | Ferdinand Lafrentz House | Cheyenne | `7f4e622d-47f7-4393-b8f6-fcd484025660` | held | HELD | 3.1 |
| [80004050](80004050/README.md) | Whipple-Lacey House | Cheyenne | `7eedf027-7004-40bd-98ed-ff863f239b0a` | held | HELD | 3.1 |
| [82001833](82001833/README.md) | William Sturgis House | Cheyenne | `47d09a3d-bd07-42fe-936a-dd87a6088ebc` | held | HELD | 3.1 |
| [84000162](84000162/README.md) | Masonic Temple | Cheyenne | `4b669ae2-bd0b-4697-b08c-88bbf14016ae` | held | HELD | 3.3 |
| [84003685](84003685/README.md) | Hynds Lodge | Cheyenne | `326a4160-6c91-4e8e-a576-f029ab921cfc` | finished | PASS | 3.6 |
| [85000249](85000249/README.md) | Boeing/United Airlines Terminal Building, Hangar and Fountain | Cheyenne | `299a0d25-4ee1-455a-9c36-6faa42622e36` | held | HELD | 3.2 |
| [90001001](90001001/README.md) | Beatty, Charles L., House | Cheyenne | `274f1a88-1dd6-44f9-8d8c-a3d1627a21da` | finished | PASS | 3.5 |
| [96000228](96000228/README.md) | Pine Bluffs High School | Pine Bluffs | `aa8f980d-425f-4f19-9509-c2f23e6ea834` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 05000702 Corlett School — status unmatched, held: held-unmatched demolished: Corlett School demolished, removed from Register 2015-12-01, replacement school on site; top candidate is replacement building, no historic footprint, no model (footprintProblem demolished)
- 06000939 Cheyenne South Side Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08001305 Moore Haven Heights Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000565 Crow Creek--Cole Ranch Headquarters Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100009836 Quebec 01 Launch Control Facility — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14000999 Dubois Block — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 69000191 Fort David A. Russell — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78003434 Downtown Cheyenne Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80004048 Capitol North Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80004049 Downtown Cheyenne Historic District (Boundary Increase I) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83004290 Dereemer Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84003884 Rainsford Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87000777 McDonald Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000522 Downtown Cheyenne Historic District (Boundary Increase II) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000560 Lakeview Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90001389 Remount Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000930 Union Pacific Roundhouse, Turntable and Machine Shop — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96000909 Downtown Cheyenne Historic District (Boundary Increase III) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
