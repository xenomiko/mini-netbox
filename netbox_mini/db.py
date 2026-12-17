from contextlib import contextmanager
import pymysql
from pymysql.constants import CLIENT
from pymysql.cursors import DictCursor
from netbox_mini.config import DbConfig, load_config


def connect(config: DbConfig | None = None) -> pymysql.connections.Connection:
    cfg = config or load_config()
    return pymysql.connect(
        host=cfg.host,
        port=cfg.port,
        user=cfg.user,
        password=cfg.password,
        database=cfg.name,
        charset="utf8mb4",
        cursorclass=DictCursor,
        autocommit=False,
        client_flag=CLIENT.FOUND_ROWS,
        connect_timeout=5,
    )


@contextmanager
def transaction(config: DbConfig | None = None):
    conn = connect(config)
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
