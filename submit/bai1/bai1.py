import csv
import json
from pathlib import Path

def read_csv(file_path):
    with open(file_path, 'r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        return [row for row in reader]

def write_csv_clean(file_path, data):
    with open(file_path, 'w', newline='', encoding='utf-8') as file:
        fieldnames = ["order_id", "customer_id", "revenue_vnd"]
        writer = csv.DictWriter(file, fieldnames=fieldnames,extrasaction='ignore') # extrasaction is used to ignore the extra unnedded cols
        writer.writeheader()
        writer.writerows(data)

def write_csv_excluded(file_path, data):
    with open(file_path, 'w', newline='', encoding='utf-8') as file:
        fieldnames = ["order_id", "reason"]
        writer = csv.DictWriter(file, fieldnames=fieldnames,extrasaction='ignore') # extrasaction is used to ignore the extra unnedded cols
        writer.writeheader()
        writer.writerows(data)

def write_json_summary(file_path, summary):
    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(summary, file, ensure_ascii=False, indent=2)

# Keep dupes and write into excluded.csv +
# Only keep completed +
# No negs, only VND and USD, convert USD to VND +
# clean = order_id, customer_id, revenue_vnd +
# excluded = order_id, reason (Uu tien: DUPLICATE, STATUS, MISSING_AMOUNT, NEGATIVE_AMOUNT, CURRENCY) +
# summary.json = {"valid_orders": 0, "revenue_vnd": 0, "revenue_by_customer": 0} +

def main():
    # AI added this for convinience, ensures no mixed up when running
    project_root = Path(__file__).resolve().parents[2] 
    input_file = project_root / "orders.csv"
    clean_file = project_root / "submit/bai1/clean.csv"
    excluded_file = project_root / "submit/bai1/excluded.csv"
    summary_file = project_root / "submit/bai1/summary.json"
    #---------------------------------------------------------
    
    rows = read_csv(input_file)
    excluded_rows = []
    clean_data = []
    duplicate_check = set()
    for row in rows: # loop with indexing
        order_id = row['order_id'].strip()
        if order_id in duplicate_check:
            excluded_rows.append({"order_id": order_id, "reason": "DUPLICATE"})
            continue
        duplicate_check.add(order_id)
        
        status = row['status'].strip().upper()
        amount = row['amount'].strip()
        currency = row['currency'].strip().upper()

        if status != 'COMPLETED':
            reason = 'STATUS'
        elif not amount:
            reason = 'MISSING_AMOUNT'
        else:
            try:
                amount = float(amount)
            except ValueError:
                reason = 'MISSING_AMOUNT'
            else:
                if amount < 0:
                    reason = 'NEGATIVE_AMOUNT'
                elif currency not in ('VND', 'USD'):
                    reason = 'CURRENCY'
                else:
                    revenue_vnd = amount * (24_600 if currency == 'USD' else 1)
                    clean_data.append({
                        'order_id': order_id,
                        'customer_id': row['customer_id'].strip(),
                        'revenue_vnd': revenue_vnd,
                    })
                    continue
        excluded_rows.append({"order_id": order_id, "reason": reason})

    write_csv_clean(clean_file, clean_data)
    write_csv_excluded(excluded_file, excluded_rows)
    
    
    revenue_by_customer = {}
    for row in clean_data:
        customer_id = row['customer_id']
        revenue_by_customer[customer_id] = revenue_by_customer.get(customer_id, 0) + row['revenue_vnd']
        
    write_json_summary(summary_file, {"valid_orders": len(clean_data), "revenue_vnd": sum(row['revenue_vnd'] for row in clean_data), "revenue_by_customer": revenue_by_customer})

if __name__ == "__main__":
    main()