"""Manage Excellent-issued Gemini clients in the hosted server's OAuth database."""
import argparse
import json
import os
from pathlib import Path
import secrets
import sqlite3
import time

from pydantic import AnyHttpUrl

from . import auth, hosted, hosted_store


def _add(store, name, path, issuer):
    now = int(time.time())
    info = auth.OAuthClientInformationFull(
        client_id=secrets.token_urlsafe(32), client_secret=secrets.token_urlsafe(32),
        client_id_issued_at=now, client_name="Gemini", redirect_uris=[auth.GEMINI_REDIRECT],
        token_endpoint_auth_method="client_secret_post", scope=" ".join(auth.DEFAULT_SCOPES),
        grant_types=["authorization_code", "refresh_token"])
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as output:
            output.write(f"""Server URL: {issuer}/mcp
Client ID: {info.client_id}
Client secret: {info.client_secret}
Authorization URL: {issuer}/authorize
Token URL: {issuer}/token
Scopes: {info.scope}
Enable PKCE Support: ON
Use HTTP Basic Authentication: OFF

The HTTP Basic Authentication box must stay OFF.
""")
        with store._conn(write=True) as c:
            mark = c.execute("INSERT INTO gemini_clients(client_id, name, created_at) "
                             "VALUES (?, ?, ?) ON CONFLICT(name) DO NOTHING",
                             (info.client_id, name, now))
            if not mark.rowcount:
                raise SystemExit("A Gemini client with that name already exists.")
            c.execute("INSERT INTO clients(client_id, info_json) VALUES (?, ?)",
                      (info.client_id, info.model_dump_json()))
    except BaseException:
        path.unlink()
        raise


def _remove(store, name):
    with store._conn(write=True) as c:
        row = c.execute("SELECT client_id FROM gemini_clients WHERE name=?", (name,)).fetchone()
        if row is None:
            raise SystemExit("No such Gemini client.")
        client_id = row[0]
        # Snapshot grant IDs before deleting any codes or tokens. Connections only hold grant IDs.
        grants = {r[0] for table, payload in auth._GRANT_ROWS for r in c.execute(
            f"SELECT json_extract({payload}, '$.grant_id') FROM {table} "
            f"WHERE json_extract({payload}, '$.client_id')=?", (client_id,))}
        store._delete_grants(c, "IN (SELECT value FROM json_each(?))", json.dumps(list(grants)))
        c.execute("DELETE FROM pending WHERE json_extract(data_json, '$.client_id')=?", (client_id,))
        c.execute("DELETE FROM clients WHERE client_id=?", (client_id,))
        c.execute("DELETE FROM gemini_clients WHERE client_id=?", (client_id,))


def main(argv=None):
    parser = argparse.ArgumentParser(prog="py -m ebmcp.gemini_client")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add")
    add.add_argument("name")
    add.add_argument("--out", type=Path, required=True)
    commands.add_parser("list")
    commands.add_parser("remove").add_argument("name")
    args = parser.parse_args(argv)
    env = os.environ
    hosted.check_start(env)
    try:
        db_path = env["EBMCP_HOSTED_OAUTH_DB"].strip()
        store = hosted_store.HostedOAuthStore(db_path, hosted_store.read_key(env))
        if args.command == "list":
            with store._conn() as c:
                for row in c.execute("SELECT name, client_id, datetime(created_at, 'unixepoch') "
                                     "FROM gemini_clients ORDER BY name"):
                    print(*row, sep="\t")
        elif not args.name.strip() or not args.name.isprintable():
            parser.error("Use a nonempty, printable name.")
        elif args.command == "add":
            _add(store, args.name, args.out, str(AnyHttpUrl(hosted._issuer(env))).rstrip("/"))
        else:
            _remove(store, args.name)
    except FileExistsError:
        parser.error("The output file already exists.")
    except hosted_store.BadKey as exc:
        parser.error(str(exc))
    except OSError:
        parser.error("Could not write the output file. In the container use a folder it may write to, such as /data.")
    except (sqlite3.Error, ValueError):
        parser.error("Could not use the hosted database.")


if __name__ == "__main__":
    main()
