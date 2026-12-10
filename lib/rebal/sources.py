"""Read-only access to the cockpit Postgres and the S3 bucket.

DB: PG_PRICE_* from wm-aiReports/.env; the session is set read-only and credentials are never printed.
S3: s3://wm-sagemaker-data, profile 682914319924_WmReadOnlyPermissionSet (run `aws sso login` first).
"""
import functools

from .config import ENV_FILE, S3_BUCKET, S3_PROFILE


@functools.lru_cache(maxsize=1)
def _conn():
    import psycopg2
    env = {}
    for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("PG_PRICE_") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    conn = psycopg2.connect(
        host=env["PG_PRICE_HOST"], port=env["PG_PRICE_PORT"], dbname=env["PG_PRICE_DBNAME"],
        user=env["PG_PRICE_USER"], password=env["PG_PRICE_PASSWORD"],
        connect_timeout=15, options="-c statement_timeout=120000",
    )
    conn.set_session(readonly=True, autocommit=True)
    return conn


def query(sql, args=()):
    """Rows as dicts. SELECT only; the session is read-only."""
    with _conn().cursor() as cur:
        cur.execute(sql, args)
        cols = [c.name for c in cur.description]
        return [dict(zip(cols, r)) for r in cur.fetchall()]


@functools.lru_cache(maxsize=1)
def s3():
    import boto3
    return boto3.Session(profile_name=S3_PROFILE).client("s3")


def s3_list(prefix):
    """All objects under a prefix: list of (key, size, last_modified)."""
    out = []
    for page in s3().get_paginator("list_objects_v2").paginate(Bucket=S3_BUCKET, Prefix=prefix):
        out += [(o["Key"], o["Size"], o["LastModified"]) for o in page.get("Contents", [])]
    return out


def s3_subfolders(prefix):
    """Immediate sub-folder names under a prefix (e.g. the quarter folders of a ticker)."""
    names = []
    for page in s3().get_paginator("list_objects_v2").paginate(Bucket=S3_BUCKET, Prefix=prefix, Delimiter="/"):
        names += [p["Prefix"][len(prefix):].rstrip("/") for p in page.get("CommonPrefixes", [])]
    return names


def s3_get(key):
    return s3().get_object(Bucket=S3_BUCKET, Key=key)["Body"].read()


def holdings(scid):
    """Current constituents from smallcase_meta (same as Redash 1235's latest rebalance)."""
    return query("""select constituent_ticker as ticker, constituent_name as name, sid, weight, segment, last_rebalanced
                    from smallcase_meta where scid=%s order by weight desc""", (scid,))
