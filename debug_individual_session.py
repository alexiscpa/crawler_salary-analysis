import requests
from bs4 import BeautifulSoup
import time

def debug_individual_session():
    code = '2423'
    session = requests.Session()
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    }
    
    # Step 1: Visit the page to get cookies
    print("Visiting main page to establish session...")
    try:
        main_url = "https://mopsov.twse.com.tw/mops/web/t149sb02"
        session.get(main_url, headers=headers, timeout=20)
        print("Session established.")
    except Exception as e:
        print(f"Failed to visit main page: {e}")
        return

    # Step 2: POST to ajax endpoint
    url = "https://mopsov.twse.com.tw/mops/web/ajax_t149sb02"
    payload = {
        'encodeURIComponent': '1',
        'step': '1',
        'firstin': '1',
        'off': '1',
        'co_id': code,
        'year': '113', 
        'season': '4', 
        'ifrs': 'Y', 
    }
    
    headers['Referer'] = main_url
    headers['Content-Type'] = 'application/x-www-form-urlencoded'
    
    print(f"Requesting Individual Revenue (113) for {code}...")
    try:
        res = session.post(url, data=payload, headers=headers, timeout=20)
        print(f"Status: {res.status_code}")
        
        if res.status_code == 200:
            if '營業收入' in res.text:
                print("Found '營業收入'!")
                soup = BeautifulSoup(res.text, 'html.parser')
                target = soup.find(['th', 'td'], string=lambda x: x and '營業收入' in x and len(x) < 20)
                if target:
                    siblings = target.find_next_siblings('td')
                    vals = [s.text.strip() for s in siblings]
                    print(f"Values: {vals}")
                else:
                    print("Could not locate extraction target in DOM.")
            else:
                print("Keyword '營業收入' not found in response.")
                print("Snippet:", res.text[:200])
    except Exception as e:
        print(f"Request failed: {e}")

if __name__ == "__main__":
    debug_individual_session()
