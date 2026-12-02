import os
import json
import requests

def main():
    raw_dir = os.path.join('data','raw')
    os.makedirs(raw_dir,exist_ok = True)

    series_ids = ['CES5000000001', 'CES3000000001', 'CES7000000001']
    url = "https://api.bls.gov/publicAPI/v2/timeseries/data/"
    headers = {'Content-type': 'application/json'}


    date_ranges = [
        ("2000", "2019"),
        ("2020", "2025")
    ]

    all_responses = []

    for start_year, end_year in date_ranges:
        print(f"Requesting raw data from {start_year} to {end_year}...")
        payload = {
            "seriesid": series_ids,
            "startyear": start_year,
            "endyear": end_year
        }
        
        try:
            response = requests.post(url, data=json.dumps(payload), headers=headers)
            response.raise_for_status()
            response_data = response.json()
            
            # Save response along with metadata about the requested range
            all_responses.append({
                "requested_range": f"{start_year}_{end_year}",
                "api_response": response_data
            })
        except Exception as e:
            print(f"Error querying range {start_year}-{end_year}: {e}")
            return


    output_file_path = os.path.join(raw_dir, 'bls_raw_employment.json')
    with open(output_file_path, 'w', encoding='utf-8') as f:
        json.dump(all_responses, f, indent=4)

    print(f"\nSuccess! Raw response data stored at: {output_file_path}")
    print("You are now ready to move onto the Clean phase!")

if __name__ == '__main__':
    main()







