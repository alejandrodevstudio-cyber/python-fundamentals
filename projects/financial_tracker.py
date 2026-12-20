"""Track income and expenses using exact decimal arithmetic."""
import argparse
from decimal import Decimal, InvalidOperation

def balance(entries):
    total = Decimal('0')
    for kind, amount in entries:
        try:
            value = Decimal(str(amount))
        except InvalidOperation as exc:
            raise ValueError("Invalid transaction amount") from exc
        if not value.is_finite() or value < 0 or kind not in ('income', 'expense'):
            raise ValueError('Invalid transaction')
        total += value if kind == 'income' else -value
    return total

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--income', action='append', default=[])
    parser.add_argument('--expense', action='append', default=[])
    args = parser.parse_args()
    entries = [('income', x) for x in args.income] + [('expense', x) for x in args.expense]
    print(f'Balance: {balance(entries):.2f}')

if __name__ == '__main__':
    main()
