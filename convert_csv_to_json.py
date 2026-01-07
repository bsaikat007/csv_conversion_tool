import csv
import json
import argparse
import sys
import os

def parse_value(value):
    """
    Attempt to convert string values to more specific types:
    - integers
    - floats
    - booleans
    - nulls
    """
    value = value.strip()
    
    if value.lower() in ('true', 'yes'):
        return True
    if value.lower() in ('false', 'no'):
        return False
    if value.lower() in ('null', 'none', ''):
        return None
        
    try:
        return int(value)
    except ValueError:
        pass
        
    try:
        return float(value)
    except ValueError:
        pass
        
    return value

def convert_csv_to_json(csv_file_path, json_file_path):
    """
    Reads a CSV file and writes it as a JSON array of objects.
    """
    if not os.path.exists(csv_file_path):
        print(f"Error: File not found: {csv_file_path}")
        sys.exit(1)

    data = []
    
    try:
        with open(csv_file_path, mode='r', encoding='utf-8-sig') as csv_file:
            # simple sniffer to detect delimiter
            sample = csv_file.read(1024)
            csv_file.seek(0)
            dialect = csv.Sniffer().sniff(sample)
            
            reader = csv.DictReader(csv_file, dialect=dialect)
            
            for row in reader:
                # Type conversion for each field
                processed_row = {k: parse_value(v) for k, v in row.items()}
                data.append(processed_row)
                
    except Exception as e:
        print(f"Error reading CSV: {e}")
        sys.exit(1)

    try:
        with open(json_file_path, mode='w', encoding='utf-8') as json_file:
            json.dump(data, json_file, indent=4)
        print(f"Successfully converted {len(data)} rows to {json_file_path}")
    except Exception as e:
        print(f"Error writing JSON: {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Convert CSV/TXT to JSON for mobile app import.')
    parser.add_argument('input_file', help='Path to the input file (.csv or .txt)')
    parser.add_argument('json_file', help='Path to the output JSON file')

    args = parser.parse_args()
    
    convert_csv_to_json(args.input_file, args.json_file)
