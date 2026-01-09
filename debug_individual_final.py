import requests
from bs4 import BeautifulSoup
import time
import pandas as pd

def debug_individual_final():
    code = '2423'
    # Use headers that mimic a real browser to avoid connection drops
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Referer': 'https://mopsov.twse.com.tw/mops/web/t149sb02',
        'Origin': 'https://mopsov.twse.com.tw',
        'Content-Type': 'application/x-www-form-urlencoded',
    }
    
    # Endpoint: ajax_t149sb02 (Individual Income Statement)
    # This is the standard endpoint for "個別損益表"
    url = "https://mopsov.twse.com.tw/mops/web/ajax_t149sb02"
    
    payload = {
        'encodeURIComponent': '1',
        'step': '1',
        'firstin': '1',
        'off': '1',
        'co_id': code,
        'year': '113', 
        'season': '4', # Q4 usually implies Full Year if available
        'ifrs': 'Y', 
    }
    
    print(f"Testing {url} for {code} Year 113 (Individual)...")
    
    for attempt in range(1, 4):
        try:
            print(f"Attempt {attempt}...")
            res = requests.post(url, data=payload, headers=headers, timeout=30)
            
            if res.status_code == 200:
                soup = BeautifulSoup(res.text, 'html.parser')
                
                # Look for '營業收入'
                target_node = soup.find(['th', 'td'], string=lambda x: x and '營業收入' in x and len(x) < 20)
                
                if target_node:
                    print("Found '營業收入' row!")
                    # Check siblings for values
                    siblings = target_node.find_next_siblings('td')
                    vals = [s.text.strip().replace(',', '') for s in siblings]
                    print(f"Values found: {vals}")
                    # Usually the first value is the Current Year (113)
                    if vals:
                        try:
                            val_float = float(vals[0])
                            print(f"Parsed Revenue: {val_float}")
                            print(f"In Billions (assuming thousands unit): {val_float / 100000:.4f} 億")
                            return # Success
                        except:
                            print("Could not parse value as float")
                else:
                    print(f"Keyword '營業收入' not found. Response length: {len(res.text)}")
                    # print(res.text[:1000]) # Debug preview
                break
            else:
                print(f"HTTP {res.status_code}")
                time.sleep(2)
        except Exception as e:
            print(f"Exception: {e}")
            time.sleep(2)

if __name__ == "__main__":
    debug_individual_final()
