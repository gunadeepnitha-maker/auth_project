"""Checks the MySQL login, creates auth_db and saves the login for Django."""
import getpass
import json
import re
import sys
from pathlib import Path

import pymysql

CONFIG = Path(__file__).resolve().parent / 'db_config.json'


def connect(cfg):
    return pymysql.connect(host='127.0.0.1', port=3306,
                           user=cfg['user'], password=cfg['password'])


def main():
    try:
        cfg = json.loads(CONFIG.read_text(encoding='utf-8'))
        conn = connect(cfg)
    except (OSError, ValueError, KeyError, pymysql.err.OperationalError):
        user = input('MySQL username (press Enter for root): ').strip() or 'root'
        print('Type your MySQL password and press Enter (nothing shows while typing).')
        cfg = {'user': user, 'password': getpass.getpass('MySQL password: ')}
        try:
            conn = connect(cfg)
        except pymysql.err.OperationalError as e:
            code = e.args[0]
            if code == 1045:
                sys.exit('ERROR: Wrong MySQL username or password. Run again.')
            if code == 2003:
                sys.exit('ERROR: MySQL server is not running. Start the MySQL service and run again.')
            sys.exit(f'ERROR: {e}')

    with conn, conn.cursor() as cur:
        cur.execute('SELECT VERSION()')
        version = cur.fetchone()[0]
        numbers = tuple(int(n) for n in re.match(r'(\d+)\.(\d+)\.(\d+)', version).groups())
        needed = (10, 5, 0) if 'mariadb' in version.lower() else (8, 0, 11)
        if numbers < needed:
            sys.exit(f'ERROR: Your database ({version}) is too old. Install MySQL 8.4.')
        cur.execute('CREATE DATABASE IF NOT EXISTS auth_db CHARACTER SET utf8mb4')

    CONFIG.write_text(json.dumps(cfg), encoding='utf-8')
    print(f'Database ready (server {version}).')


main()
