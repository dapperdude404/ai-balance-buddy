"""Opt-in storage. Identity must come from verified OIDC claims."""
import hashlib
import json
CONSENT_VERSION="3.0"
def identity_key(issuer,subject):
    if not issuer or not subject: raise ValueError("Missing verified identity")
    return hashlib.sha256(json.dumps([issuer,subject]).encode()).hexdigest()
def connect(dsn):
    import psycopg
    return psycopg.connect(dsn,connect_timeout=5)
def save(conn,owner,score,probabilities,consent):
    if consent is not True: raise ValueError("Explicit consent required")
    with conn.cursor() as cur:
        cur.execute("INSERT INTO assessments_v3(owner,score,probabilities,consent_version) VALUES (%s,%s,%s::jsonb,%s)",(owner,score,json.dumps(probabilities),CONSENT_VERSION))
def history(conn,owner):
    with conn.cursor() as cur:
        cur.execute("SELECT created_at,score,probabilities FROM assessments_v3 WHERE owner=%s ORDER BY created_at DESC LIMIT 100",(owner,))
        return cur.fetchall()
def delete_history(conn,owner):
    with conn.cursor() as cur:
        cur.execute("DELETE FROM assessments_v3 WHERE owner=%s",(owner,))
        return cur.rowcount
