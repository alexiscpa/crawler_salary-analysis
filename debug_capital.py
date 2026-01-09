import requests
from bs4 import BeautifulSoup

def debug_capital():
    code = '2423'
    # 使用 ajax_t05st03 (公司基本資料)
    url = "https://mopsov.twse.com.tw/mops/web/ajax_t05st03"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    }
    
    payload = {
        'encodeURIComponent': '1',
        'step': '1',
        'firstin': '1',
        'off': '1',
        'queryName': 'co_id',
        'inpuType': 'co_id',
        'TYPEK': 'all',
        'co_id': code,
    }
    
    print(f"Requesting Capital for {code}...")
    response = requests.post(url, data=payload, headers=headers)
    print(f"Status: {response.status_code}")
    
    if '實收資本額' in response.text:
        idx = response.text.find('實收資本額')
        print(f"FOUND '實收資本額' at index {idx}")
        # Print surrounding context
        start = max(0, idx - 100)
        end = min(len(response.text), idx + 1000) # Print enough to see the value
        print("--- Context Start ---")
        print(response.text[start:end])
        print("--- Context End ---")
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Test original selector
        capital_node = soup.find(['th', 'td'], string=lambda x: x and '實收資本額' in x)
        print(f"BeautiulSoup Find Result: {capital_node}")
        
        if capital_node:
            sibling = capital_node.find_next_sibling('td')
            print(f"Next Sibling TD: {sibling}")
    else:
        print("NOT FOUND '實收資本額' in response text")
        # Print start of response to see if it's an error page or empty
        print(response.text[:500])

if __name__ == "__main__":
    debug_capital()
