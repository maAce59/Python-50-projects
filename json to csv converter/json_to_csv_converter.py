import os
import json
import csv

FILE_TO_OPEN = 'api_data.json'
FILE_TO_SAVE_TO = 'api_data.csv'



def load_json(filename = FILE_TO_OPEN):
    if not os.path.exists(filename):
      print("JSON File doesn't exist")
      return []                        # since a JSON file of records or items often represents a list, returning [] means whatever calls load_json() always gets a list back--not 'None' (which raises 'TypeError' when you try to loop over it or call .append())

    with open(filename, 'r', encoding= 'utf-8') as f:
      return json.load(f)
       


def convert_to_csv(data, filename = FILE_TO_SAVE_TO):
   if not data:
      print("No data")
      return
   with open(filename, 'w', newline='', encoding='utf-8') as f:
      writer = csv.DictWriter(f, fieldnames=data[0].keys())
      writer.writeheader()
      for record in data:
         writer.writerow(record)

   print(f"converted {len(data)} records into csv file {filename}")


def main():
   print("Converting JSON to CSV .....")
   data = load_json(FILE_TO_OPEN)
   convert_to_csv(data, FILE_TO_SAVE_TO)

if __name__ == "__main__":
   main()
   
   