import requests
from bs4 import BeautifulSoup
import time
import pandas as pd

def debug_individual():
    code = '2423'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    }
    
    # Check ajax_t149sb02 (Individual Income Statement) with Retry
    print("\n--- Checking ajax_t149sb02 (Individual Income Statement) for Year 113 ---")
    url_ind = "https://mopsov.twse.com.tw/mops/web/ajax_t149sb02"
    payload_ind = {
        'encodeURIComponent': '1',
        'step': '1',
        'firstin': '1',
        'off': '1',
        'co_id': code,
        'year': '113', 
        'season': '4',
        'ifrs': 'Y', 
    }
    
    res_ind = None
    for i in range(3):
        try:
            print(f"Attempt {i+1}...")
            res_ind = requests.post(url_ind, data=payload_ind, headers=headers, timeout=20)
            if res_ind.status_code == 200:
                print("Request successful.")
                break
            print(f"Status Code: {res_ind.status_code}")
            time.sleep(3)
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(3)
            
    if res_ind and '營業收入' in res_ind.text:
        print("Found '營業收入' in t149sb02!")
        soup = BeautifulSoup(res_ind.text, 'html.parser')
        
        rev_node = soup.find(['th', 'td'], string=lambda x: x and '營業收入' in x)
        if rev_node:
            print(f"Found Node: {rev_node}")
            siblings = rev_node.find_next_siblings('td')
            # Extract text values
            vals = [s.text.strip().replace(',', '') for s in siblings]
            print(f"Row Values: {vals}")
    else:
        print("NOT FOUND '營業收入' in t149sb02")
        print("Response snippet:")
        print(res_ind.text[:500])

if __name__ == "__main__":
    debug_individual()
