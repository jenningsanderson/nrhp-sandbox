#!/usr/bin/env python3
"""Publish nrhp_buildings.parquet to S3. Dry-run by default; --execute to upload.

Config via environment (no credentials in files/chat):
  NRHP_S3_BUCKET   default yetigeolabs-nrhp-usw2 (Jennings bucket, us-west-2)
  NRHP_S3_PREFIX   default "" (bucket root)
  NRHP_PUBLIC_BASE base URL the files are served from
                   default https://nrhp.yetigeolabs.com (CloudFront) for the default
                   bucket, else https://<bucket>.s3.<region>.amazonaws.com
  AWS_PROFILE      your profile; AWS_REGION / AWS_DEFAULT_REGION default us-west-2
Uses boto3 if installed, else aws CLI.
Uploads:
  <prefix>/v<YYYY-MM-DD>-<sha8>.parquet   immutable, Cache-Control public,max-age=31536000,immutable
  <prefix>/latest.parquet                 copy, Cache-Control public,max-age=300
  <prefix>/latest.json                    {version,url,sha256,bytes,publishedAt} max-age=300
Then verifies Range GET (206) + parquet footer read from public URL,
and writes models/parquet-release.json (url/version/sha256) for the release record.
"""
import argparse, datetime, hashlib, json, os, pathlib, shutil, subprocess, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
PARQUET = ROOT / "models" / "nrhp_buildings.parquet"

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--execute", action="store_true", help="actually upload (default dry-run)")
    ap.add_argument("--parquet", default=str(PARQUET))
    args = ap.parse_args()
    bucket = os.environ.get("NRHP_S3_BUCKET", "yetigeolabs-nrhp-usw2")
    prefix = os.environ.get("NRHP_S3_PREFIX", "").strip("/")
    region = os.environ.get("AWS_REGION") or os.environ.get("AWS_DEFAULT_REGION") or "us-west-2"
    default_base = ("https://nrhp.yetigeolabs.com" if bucket == "yetigeolabs-nrhp-usw2"
                    else f"https://{bucket}.s3.{region}.amazonaws.com")
    base = (os.environ.get("NRHP_PUBLIC_BASE") or default_base).rstrip("/")
    p = pathlib.Path(args.parquet)
    digest, size = sha256(p), p.stat().st_size
    version = f"v{datetime.date.today().isoformat()}-{digest[:8]}"
    _p = f"{prefix}/" if prefix else ""
    vkey, lkey, jkey = f"{_p}{version}.parquet", f"{_p}latest.parquet", f"{_p}latest.json"
    meta = {"version": version, "url": f"{base}/{vkey}", "latestUrl": f"{base}/{lkey}",
            "sha256": digest, "bytes": size,
            "publishedAt": datetime.datetime.now(datetime.timezone.utc).isoformat()}
    print(json.dumps(meta, indent=2))
    if not args.execute:
        print(f"DRY-RUN: would upload {p} ({size/1e6:.1f} MB) to s3://{bucket}/{vkey}, copy to {lkey}, write {jkey}")
        return
    try:
        import boto3
        s3 = boto3.Session(profile_name=os.environ.get("AWS_PROFILE"), region_name=region).client("s3")
        s3.upload_file(str(p), bucket, vkey, ExtraArgs={
            "ContentType": "application/vnd.apache.parquet",
            "CacheControl": "public, max-age=31536000, immutable",
            "Metadata": {"sha256": digest, "version": version}})
        s3.copy_object(Bucket=bucket, Key=lkey, CopySource={"Bucket": bucket, "Key": vkey},
                       ContentType="application/vnd.apache.parquet",
                       CacheControl="public, max-age=300", MetadataDirective="REPLACE",
                       Metadata={"sha256": digest, "version": version})
        s3.put_object(Bucket=bucket, Key=jkey, Body=json.dumps(meta, indent=2).encode(),
                      ContentType="application/json", CacheControl="public, max-age=300")
    except ImportError:
        if not shutil.which("aws"):
            sys.exit("Install boto3 or aws CLI")
        env = dict(os.environ)
        def run(cmd): subprocess.run(cmd, check=True, env=env)
        run(["aws", "s3", "cp", str(p), f"s3://{bucket}/{vkey}",
             "--content-type", "application/vnd.apache.parquet",
             "--cache-control", "public, max-age=31536000, immutable",
             "--metadata", f"sha256={digest},version={version}"])
        run(["aws", "s3", "cp", f"s3://{bucket}/{vkey}", f"s3://{bucket}/{lkey}",
             "--content-type", "application/vnd.apache.parquet",
             "--cache-control", "public, max-age=300", "--metadata-directive", "REPLACE",
             "--metadata", f"sha256={digest},version={version}"])
        tmp = pathlib.Path("/tmp/nrhp-latest.json"); tmp.write_text(json.dumps(meta, indent=2))
        run(["aws", "s3", "cp", str(tmp), f"s3://{bucket}/{jkey}",
             "--content-type", "application/json", "--cache-control", "public, max-age=300"])
    # Verify range + footer from public URL
    req = urllib.request.Request(meta["url"], headers={"Range": f"bytes={size-8}-{size-1}"})
    with urllib.request.urlopen(req) as r:
        assert r.status == 206, f"Range GET returned {r.status}, expected 206"
        tail = r.read()
        assert tail[-4:] == b"PAR1", "parquet magic missing at EOF"
    print("Range 206 + PAR1 footer magic OK:", meta["url"])
    try:
        import pyarrow.parquet as pq, fsspec  # optional
        pf = pq.ParquetFile(fsspec.open(meta["url"], "rb").open())
        print("Footer rows:", pf.metadata.num_rows, "row groups:", pf.metadata.num_row_groups)
    except Exception as e:
        print("Footer full read skipped (pyarrow/fsspec):", e)
    out = ROOT / "models" / "parquet-release.json"
    out.write_text(json.dumps(meta, indent=2) + "\n")
    print("Wrote", out, "- commit this so the release is recorded.")

if __name__ == "__main__":
    main()
