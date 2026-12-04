import json
import sys
from typing import TypeGuard
MAX_VALUE = 1_000_000_000


def valid(v: object) -> TypeGuard[int]:
    return type(v) is int and 0 <= v <= MAX_VALUE


def solve(x):
    if not isinstance(x, dict):
        return {"id": None, "error": "INVALID_INPUT"}
    oid, subtotal, shipping, eligible = x.get("id"), x.get("subtotal"), x.get("shipping"), x.get("eligible") #------Added eligible------
    if not (isinstance(oid, str) and valid(subtotal) and valid(shipping) and valid(eligible) and eligible <= subtotal):
        return {"id": oid, "error": "INVALID_INPUT"}
    
    # 9% and rounding down
    discount = min(eligible * 9 // 100, 95_000) if eligible > 520_000 else 0
    if subtotal >= 1_080_000:
        shipping = 0
    return {"id": oid, "automatic_discount": discount, "voucher_discount": 0,
            "shipping": shipping, "total": subtotal - discount + shipping}


def parse_int(s):
    return int(s) if len(s) <= 20 else MAX_VALUE + 1


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            rows = json.load(f, parse_int=parse_int)
    else:
        rows = json.load(sys.stdin, parse_int=parse_int)
    output = json.dumps([solve(x) for x in rows], indent=2)
    with open("output_v2.json", "w", encoding="utf-8") as f:
        f.write(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
