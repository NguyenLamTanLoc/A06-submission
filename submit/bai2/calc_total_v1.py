import json,sys
from typing import TypeGuard
MAX_VALUE = 1_000_000_000

def valid(v: object) -> TypeGuard[int]:
    return type(v) is int and 0 <= v <= MAX_VALUE

def solve(x):
    if not isinstance(x, dict): # Checks if x is a dict, if not returns invalid
        return {"id": None, "error": "INVALID_INPUT"}
    oid, subtotal, shipping = x.get("id"), x.get("subtotal"), x.get("shipping")
    if not (isinstance(oid, str) and valid(subtotal) and valid(shipping)): # Type checking with isinstance
        return {"id": oid, "error": "INVALID_INPUT"}
    automatic_discount = min(subtotal * 9 // 100, 95_000) if subtotal > 520_000 else 0
    if subtotal >= 1_080_000:
        shipping = 0
    total = subtotal - automatic_discount + shipping
    return {"id": oid, "automatic_discount": automatic_discount,
            "voucher_discount": 0, "shipping": shipping, "total": total}

def parse_int(s):
    return int(s) if len(s) <= 20 else MAX_VALUE + 1

def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            rows = json.load(f, parse_int=parse_int)
    else:
        rows = json.load(sys.stdin, parse_int=parse_int)
        
    output = json.dumps([solve(x) for x in rows], indent=2)

    with open("output_v1.json", "w", encoding="utf-8") as f:
        f.write(output + "\n")
    print(output)
    
if __name__=='__main__':
    main()
