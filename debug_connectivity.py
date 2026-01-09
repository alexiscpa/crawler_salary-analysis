import requests
import time

def debug_connectivity():
    code = '2423'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    }
    
    # Try the previously working Consolidated endpoint for 112
    url = "https://mopsov.twse.com.tw/mops/web/ajax_t146sb05"
    payload = {
       'encodeURIComponent': '1',
       'step': '1',
       'firstin': '1',
       'off': '1',
       'co_id': code,
       'year': '112', 
       'season': '4',
    }
    
    try:
        print("Testing connectivity with Year 112 request...")
        res = requests.post(url, data=payload, headers=headers, timeout=20)
        print(f"Status: {res.status_code}")
        if res.status_code == 200:
            print("Success! IP is likely NOT blocked.")
            print(f"Response length: {len(res.text)}")
        else:
            print("Failed.")
    except Exception as e:
        print(f"Connectivity test failed: {e}")

if __name__ == "__main__":
    debug_connectivity()
