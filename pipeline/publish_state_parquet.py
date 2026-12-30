#!/usr/bin/env python3
"""Upload a state's parquet (from build-state-parquet) to S3.

Dry run by default: checks the file and prints what would be uploaded.
Usage: uv run publish-state-parquet montana [--parquet montana.parquet] [--execute]

Credentials are the usual AWS ones, never stored here: a local login
(`aws sso login`, optionally AWS_PROFILE=...), or the role that the
publish-parquet-s3 workflow assumes.

Uploads:
  <state>/v<YYYY-MM-DD>-<sha8>.parquet   never changes, cached for a year
  <state>/latest.parquet                 copy, cached for 5 minutes
  <state>/latest.json                    {version,url,latestUrl,sha256,bytes,rows,publishedAt}
  <state>/latest-buildings.json          every building without its model, and which file to read models from
  states.json                            {states}: every state with a latest.parquet
The map shows the states in states.json, so a newly published state appears by
itself. It opens from each one's latest-buildings.json, then reads models out of the versioned
file it names. After an upload, the latest files are cleared from CloudFront, so
new visitors get the new ones at once. A browser that already loaded the old
ones can keep them for up to 5 minutes.
"""
import argparse, datetime, hashlib, json, sys, urllib.request
from pathlib import Path

import pyarrow.parquet as pq
import yaml

ROOT = Path(__file__).resolve().parent.parent
BUCKET = "yetigeolabs-nrhp-usw2"
REGION = "us-west-2"
PUBLIC_BASE = "https://nrhp.yetigeolabs.com"
DISTRIBUTION = "E3ITYIQVT4IRFR"  # CloudFront for PUBLIC_BASE: DistributionId of the nrhp-site stack
PARQUET_TYPE = "application/vnd.apache.parquet"
# What the map shows before a model is loaded (site/src/geoparquet/catalog.ts)
LIST_COLUMNS = ["gers_id", "nrhp_refs", "name", "state", "county", "city", "address", "publishable",
                "lon", "lat", "height_m", "model_format", "model_bytes", "materials_json"]
MIN_COVERAGE = 0.9  # share of the state's publishable buildings that must be in the file


def expected_rows(state_dir):
    """Buildings with a sculpt script. The build ships held ones too, but only if they have a location."""
    scripts = set()  # a listing with several buildings has one script
    for index in state_dir.glob("*/index.yaml"):
        for e in ((yaml.safe_load(index.read_text()) or {}).get("models") or {}).values():
            located = {str(w.get("ref")) for w in e.get("web") or [] if w.get("lon") is not None}
            for ref in map(str, e.get("nrhpRefs") or []):
                if e.get("status") != "held" or ref in located or (e.get("anchor") or {}).get("verified"):
                    scripts.add(index.parent / ref / "sculpt.py")
    return sum(s.exists() for s in scripts)


def check(path, state, sculpted, allow_partial=False):
    """Return the row count, or exit if this file shouldn't be published."""
    if not path.is_file():
        sys.exit(f"{path} not found. Build it first: uv run build-state-parquet {state}")
    schema = pq.read_schema(path)
    if b"geo" not in (schema.metadata or {}) or "state" not in schema.names:
        sys.exit(f"{path} is not a GeoParquet file from build-state-parquet")
    states = pq.read_table(path, columns=["state"])["state"].to_pylist()
    if set(states) != {state}:
        sys.exit(f"{path} holds {sorted(set(map(str, states))) or 'no rows'}, expected only {state}")
    if len(states) < MIN_COVERAGE * sculpted and not allow_partial:
        sys.exit(f"{path} has {len(states)} of {state}'s {sculpted} sculpted buildings. "
                 "Check the build's skipped list, or pass --allow-partial to publish it anyway.")
    return len(states)


def release(path, state, rows, now):
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    version = f"v{now.date().isoformat()}-{digest[:8]}"
    return {"version": version,
            "url": f"{PUBLIC_BASE}/{state}/{version}.parquet",
            "latestUrl": f"{PUBLIC_BASE}/{state}/latest.parquet",
            "sha256": digest, "bytes": len(data), "rows": rows,
            "publishedAt": now.isoformat()}


def building_list(path, meta):
    """The buildings in file order: the map relies on that to find the row group each one is in."""
    with path.open("rb") as f:
        f.seek(-8, 2)
        footer = int.from_bytes(f.read(4), "little") + 8
    columns = [c for c in LIST_COLUMNS if c in pq.read_schema(path).names]
    return {"version": meta["version"], "url": meta["url"], "bytes": meta["bytes"], "footerBytes": footer,
            "buildings": pq.read_table(path, columns=columns).to_pylist()}


def upload(s3, path, state, meta):
    """Versioned file first, so the latest files never point at something missing."""
    versioned = f"{state}/{meta['version']}.parquet"
    tags = {"sha256": meta["sha256"], "version": meta["version"]}
    s3.upload_file(str(path), BUCKET, versioned, ExtraArgs={
        "ContentType": PARQUET_TYPE, "Metadata": tags,
        "CacheControl": "public, max-age=31536000, immutable"})
    s3.copy_object(Bucket=BUCKET, Key=f"{state}/latest.parquet",
                   CopySource={"Bucket": BUCKET, "Key": versioned},
                   ContentType=PARQUET_TYPE, CacheControl="public, max-age=300",
                   MetadataDirective="REPLACE", Metadata=tags)
    s3.put_object(Bucket=BUCKET, Key=f"{state}/latest.json",
                  Body=json.dumps(meta, indent=2).encode(),
                  ContentType="application/json", CacheControl="public, max-age=300")
    s3.put_object(Bucket=BUCKET, Key=f"{state}/latest-buildings.json",
                  Body=json.dumps(building_list(path, meta), separators=(",", ":")).encode(),
                  ContentType="application/json", CacheControl="public, max-age=300")


def publish_states(s3):
    """List the states that have a file. Built from the bucket itself, so it can't drift from it."""
    pages = s3.get_paginator("list_objects_v2").paginate(Bucket=BUCKET)
    keys = [o["Key"] for page in pages for o in page.get("Contents", [])]
    states = sorted(k.split("/")[0] for k in keys if k.count("/") == 1 and k.endswith("/latest.parquet"))
    s3.put_object(Bucket=BUCKET, Key="states.json", Body=json.dumps({"states": states}).encode(),
                  ContentType="application/json", CacheControl="public, max-age=300")
    print("On the map:", ", ".join(states))


def clear_cache(cloudfront, state, meta):
    """Clear the latest files from CloudFront and wait until that has reached every location."""
    paths = [f"/{state}/{name}" for name in ("latest.parquet", "latest.json", "latest-buildings.json")] + ["/states.json"]
    made = cloudfront.create_invalidation(DistributionId=DISTRIBUTION, InvalidationBatch={
        "Paths": {"Quantity": len(paths), "Items": paths},
        "CallerReference": f"{state}-{meta['version']}-{meta['publishedAt']}"})
    print("Clearing the CloudFront cache...", flush=True)
    cloudfront.get_waiter("invalidation_completed").wait(
        DistributionId=DISTRIBUTION, Id=made["Invalidation"]["Id"],
        WaiterConfig={"Delay": 5, "MaxAttempts": 36})
    print("Cleared:", " ".join(paths))


def verify(meta):
    size = meta["bytes"]
    req = urllib.request.Request(meta["url"], headers={"Range": f"bytes={size - 4}-{size - 1}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        if r.status != 206 or r.read() != b"PAR1":
            sys.exit(f"Uploaded, but {meta['url']} did not serve the parquet footer")
    print("Verified:", meta["url"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("state", help="state directory name under models/, e.g. montana")
    ap.add_argument("--parquet", type=Path, help="default: <state>.parquet")
    ap.add_argument("--execute", action="store_true", help="actually upload")
    ap.add_argument("--allow-partial", action="store_true",
                    help=f"publish even if under {MIN_COVERAGE:.0%}% of the sculpted buildings are in the file")
    a = ap.parse_args()
    known = sorted(p.name for p in (ROOT / "models").iterdir() if p.is_dir())
    if a.state not in known:
        ap.error(f"unknown state {a.state!r}; choose from {', '.join(known)}")
    path = a.parquet or Path(f"{a.state}.parquet")
    sculpted = expected_rows(ROOT / "models" / a.state)
    rows = check(path, a.state, sculpted, a.allow_partial)
    meta = release(path, a.state, rows, datetime.datetime.now(datetime.timezone.utc))
    print(json.dumps(meta, indent=2))
    print(f"{rows} of {sculpted} sculpted buildings, {meta['bytes'] / 1e6:.1f} MB")
    if not a.execute:
        print(f"Dry run: would upload to s3://{BUCKET}/{a.state}/. Add --execute to publish.")
        return
    import boto3
    from botocore.exceptions import BotoCoreError, ClientError
    aws = boto3.Session(region_name=REGION)
    try:
        upload(aws.client("s3"), path, a.state, meta)
        publish_states(aws.client("s3"))
    except (BotoCoreError, ClientError) as e:
        sys.exit(f"Upload failed: {e}\nIf you're running locally, sign in with `aws sso login`.")
    verify(meta)
    try:
        clear_cache(aws.client("cloudfront"), a.state, meta)
    except (BotoCoreError, ClientError) as e:  # the upload itself worked
        print(f"Uploaded, but couldn't confirm the CloudFront cache was cleared: {e}\n"
              "The map will show the new file within about 5 minutes anyway.", file=sys.stderr)


if __name__ == "__main__":
    main()
