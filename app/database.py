import sqlite3
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path


def utcnow_iso() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


class Database:
    def __init__(self, path: str) -> None:
        self.path = str(Path(path))

    @contextmanager
    def connect(self):
        connection = sqlite3.connect(self.path)
        connection.row_factory = sqlite3.Row
        try:
            yield connection
            connection.commit()
        finally:
            connection.close()

    def init(self) -> None:
        with self.connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS users (
                    telegram_id INTEGER PRIMARY KEY,
                    username TEXT,
                    full_name TEXT NOT NULL DEFAULT '',
                    balance INTEGER NOT NULL DEFAULT 0,
                    is_banned INTEGER NOT NULL DEFAULT 0,
                    accepted_rules INTEGER NOT NULL DEFAULT 0,
                    language TEXT,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    last_daily_at TEXT,
                    last_action_at TEXT,
                    games_played INTEGER NOT NULL DEFAULT 0,
                    wins INTEGER NOT NULL DEFAULT 0,
                    losses INTEGER NOT NULL DEFAULT 0,
                    total_wagered INTEGER NOT NULL DEFAULT 0,
                    total_won INTEGER NOT NULL DEFAULT 0
                );

                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    telegram_id INTEGER NOT NULL,
                    kind TEXT NOT NULL,
                    amount INTEGER NOT NULL,
                    balance_after INTEGER NOT NULL,
                    details TEXT,
                    admin_id INTEGER NOT NULL DEFAULT 0,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (telegram_id) REFERENCES users (telegram_id)
                );
                """
            )

    def ensure_user(
        self,
        telegram_id: int,
        username: str | None = None,
        full_name: str | None = None,
        language: str | None = None,
    ) -> sqlite3.Row:
        user = self.get_user(telegram_id)
        now = utcnow_iso()
        if not user:
            with self.connect() as conn:
                conn.execute(
                    """
                    INSERT INTO users (
                        telegram_id, username, full_name, language, created_at, updated_at
                    ) VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (telegram_id, username, full_name or "", language, now, now),
                )
            return self.get_user(telegram_id)

        with self.connect() as conn:
            conn.execute(
                """
                UPDATE users
                SET username = ?, full_name = ?, language = COALESCE(language, ?), updated_at = ?
                WHERE telegram_id = ?
                """,
                (username, full_name or "", language, now, telegram_id),
            )
        return self.get_user(telegram_id)

    def get_user(self, telegram_id: int):
        with self.connect() as conn:
            return conn.execute(
                "SELECT * FROM users WHERE telegram_id = ?",
                (telegram_id,),
            ).fetchone()

    def set_language(self, telegram_id: int, language: str) -> None:
        with self.connect() as conn:
            conn.execute(
                "UPDATE users SET language = ?, updated_at = ? WHERE telegram_id = ?",
                (language, utcnow_iso(), telegram_id),
            )

    def accept_rules(self, telegram_id: int, bonus_amount: int) -> None:
        user = self.get_user(telegram_id)
        if not user or user["accepted_rules"]:
            return
        self.change_balance(
            telegram_id=telegram_id,
            amount=bonus_amount,
            kind="welcome_bonus",
            details="rules_accepted",
        )
        with self.connect() as conn:
            conn.execute(
                "UPDATE users SET accepted_rules = 1, updated_at = ? WHERE telegram_id = ?",
                (utcnow_iso(), telegram_id),
            )

    def change_balance(
        self,
        telegram_id: int,
        amount: int,
        kind: str,
        details: str = "",
        admin_id: int = 0,
    ) -> int:
        with self.connect() as conn:
            user = conn.execute(
                "SELECT balance FROM users WHERE telegram_id = ?",
                (telegram_id,),
            ).fetchone()
            if not user:
                raise ValueError("User not found")

            new_balance = max(0, int(user["balance"]) + amount)
            conn.execute(
                "UPDATE users SET balance = ?, updated_at = ? WHERE telegram_id = ?",
                (new_balance, utcnow_iso(), telegram_id),
            )
            conn.execute(
                """
                INSERT INTO transactions (
                    telegram_id, kind, amount, balance_after, details, admin_id, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (telegram_id, kind, amount, new_balance, details, admin_id, utcnow_iso()),
            )
            return new_balance

    def set_ban(self, telegram_id: int, is_banned: bool) -> None:
        with self.connect() as conn:
            conn.execute(
                "UPDATE users SET is_banned = ?, updated_at = ? WHERE telegram_id = ?",
                (1 if is_banned else 0, utcnow_iso(), telegram_id),
            )

    def update_last_action(self, telegram_id: int, timestamp: str) -> None:
        with self.connect() as conn:
            conn.execute(
                "UPDATE users SET last_action_at = ?, updated_at = ? WHERE telegram_id = ?",
                (timestamp, utcnow_iso(), telegram_id),
            )

    def claim_daily(self, telegram_id: int, amount: int) -> int:
        balance = self.change_balance(
            telegram_id=telegram_id,
            amount=amount,
            kind="daily_bonus",
            details="daily_claim",
        )
        with self.connect() as conn:
            now = utcnow_iso()
            conn.execute(
                "UPDATE users SET last_daily_at = ?, updated_at = ? WHERE telegram_id = ?",
                (now, now, telegram_id),
            )
        return balance

    def get_top_users(self, limit: int = 10):
        with self.connect() as conn:
            return conn.execute(
                """
                SELECT telegram_id, full_name, username, balance
                FROM users
                WHERE accepted_rules = 1
                ORDER BY balance DESC, total_won DESC, wins DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()

    def get_transactions(self, telegram_id: int, limit: int = 10):
        with self.connect() as conn:
            return conn.execute(
                """
                SELECT created_at, kind, amount, balance_after, details, admin_id
                FROM transactions
                WHERE telegram_id = ?
                ORDER BY id DESC
                LIMIT ?
                """,
                (telegram_id, limit),
            ).fetchall()

    def settle_game(
        self,
        telegram_id: int,
        game: str,
        bet: int,
        payout: int,
        result: str,
    ) -> int:
        with self.connect() as conn:
            row = conn.execute(
                """
                SELECT balance, total_won
                FROM users
                WHERE telegram_id = ?
                """,
                (telegram_id,),
            ).fetchone()
            if not row:
                raise ValueError("User not found")

            balance = int(row["balance"])
            if balance < bet:
                raise ValueError("Insufficient balance")

            new_balance = balance - bet
            total_won = int(row["total_won"])
            won = payout > 0
            if payout:
                new_balance += payout
                total_won += payout
            net = payout - bet

            conn.execute(
                """
                UPDATE users
                SET balance = ?,
                    games_played = games_played + 1,
                    wins = wins + ?,
                    losses = losses + ?,
                    total_wagered = total_wagered + ?,
                    total_won = ?,
                    updated_at = ?
                WHERE telegram_id = ?
                """,
                (
                    new_balance,
                    1 if won else 0,
                    0 if won else 1,
                    bet,
                    total_won,
                    utcnow_iso(),
                    telegram_id,
                ),
            )
            conn.execute(
                """
                INSERT INTO transactions (
                    telegram_id, kind, amount, balance_after, details, admin_id, created_at
                ) VALUES (?, ?, ?, ?, ?, 0, ?)
                """,
                (
                    telegram_id,
                    f"{game}_win" if won else f"{game}_loss",
                    net,
                    new_balance,
                    result,
                    utcnow_iso(),
                ),
            )
            return new_balance
