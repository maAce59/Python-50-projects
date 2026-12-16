import csv
import json
import os

FILE_TO_OPEN = 'api_data.csv'
FILE_TO_SAVE_TO = 'api_data_converted.json'

def load_csv(filename = FILE_TO_OPEN):

    if not os.path.exists(filename):
        print("No file found")
        return []

    with open(filename, 'r', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def convert_to_json(data, filename = FILE_TO_SAVE_TO):
    if not data:
        print("NO DATA FOUND")
        return

    with open(filename, 'w', encoding='utf-8', newline='') as f:
        json.dump(data, f, indent= 2)


def main():
    print("Converting csv to json .........")
    data = load_csv()
    convert_to_json(data)
    if data:
        print(f"Converted {len(list(data))} into {FILE_TO_SAVE_TO} file")


if __name__ == "__main__":
    main()


    