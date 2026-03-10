import argparse

from app.config import load_config
from app.database import Database


def main() -> None:
    parser = argparse.ArgumentParser(description="TelegramCasino admin utility")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_balance = subparsers.add_parser("add-balance")
    add_balance.add_argument("telegram_id", type=int)
    add_balance.add_argument("amount", type=int)
    add_balance.add_argument("--admin-id", type=int, default=0)
    add_balance.add_argument("--reason", default="cli_add_balance")

    take_balance = subparsers.add_parser("take-balance")
    take_balance.add_argument("telegram_id", type=int)
    take_balance.add_argument("amount", type=int)
    take_balance.add_argument("--admin-id", type=int, default=0)
    take_balance.add_argument("--reason", default="cli_take_balance")

    ban = subparsers.add_parser("ban")
    ban.add_argument("telegram_id", type=int)

    unban = subparsers.add_parser("unban")
    unban.add_argument("telegram_id", type=int)

    show_user = subparsers.add_parser("userinfo")
    show_user.add_argument("telegram_id", type=int)

    history = subparsers.add_parser("history")
    history.add_argument("telegram_id", type=int)
    history.add_argument("--limit", type=int, default=10)

    args = parser.parse_args()
    config = load_config(require_token=False)
    db = Database(config.db_path)
    db.init()

    if args.command == "add-balance":
        user = db.ensure_user(args.telegram_id)
        db.change_balance(
            telegram_id=args.telegram_id,
            amount=args.amount,
            kind="admin_credit",
            details=args.reason,
            admin_id=args.admin_id,
        )
        updated = db.get_user(args.telegram_id)
        print(f"Balance updated: {user['telegram_id']} -> {updated['balance']}")
        return

    if args.command == "take-balance":
        db.ensure_user(args.telegram_id)
        db.change_balance(
            telegram_id=args.telegram_id,
            amount=-args.amount,
            kind="admin_debit",
            details=args.reason,
            admin_id=args.admin_id,
        )
        updated = db.get_user(args.telegram_id)
        print(f"Balance updated: {updated['telegram_id']} -> {updated['balance']}")
        return

    if args.command == "ban":
        db.ensure_user(args.telegram_id)
        db.set_ban(args.telegram_id, True)
        print(f"User {args.telegram_id} banned")
        return

    if args.command == "unban":
        db.ensure_user(args.telegram_id)
        db.set_ban(args.telegram_id, False)
        print(f"User {args.telegram_id} unbanned")
        return

    if args.command == "userinfo":
        user = db.get_user(args.telegram_id)
        if not user:
            print("User not found")
            return
        for key in (
            "telegram_id",
            "username",
            "full_name",
            "balance",
            "is_banned",
            "language",
            "games_played",
            "wins",
            "losses",
            "total_wagered",
            "total_won",
            "last_daily_at",
        ):
            print(f"{key}: {user[key]}")
        return

    if args.command == "history":
        rows = db.get_transactions(args.telegram_id, limit=args.limit)
        for row in rows:
            print(
                f"{row['created_at']} | {row['kind']} | amount={row['amount']} | "
                f"balance={row['balance_after']} | details={row['details']} | admin={row['admin_id']}"
            )


if __name__ == "__main__":
    main()
