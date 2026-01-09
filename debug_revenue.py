import requests
from bs4 import BeautifulSoup
import pandas as pd

def debug_revenue():
    code = '2423'
    url_fin = "https://mopsov.twse.com.tw/mops/web/ajax_t146sb05"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    }
    payload_fin = {
       'encodeURIComponent': '1',
       'step': '1',
       'firstin': '1',
       'off': '1',
       'co_id': code,
       'year': '113', 
       'season': '4',
    }
    
    print(f"Fetching revenue data for {code}...")
    res = requests.post(url_fin, data=payload_fin, headers=headers)
    soup = BeautifulSoup(res.text, 'html.parser')
    
    # Try reading tables with pandas to visualize structure
    try:
        dfs = pd.read_html(res.text)
        print(f"Found {len(dfs)} tables.")
        for i, df in enumerate(dfs):
            print(f"\n--- Table {i} ---")
            print(df.head(10))
            # Check if this table has revenue
            if df.apply(lambda x: x.astype(str).str.contains('營業收入').any()).any():
                print(">>> This table contains '營業收入'")
                print(df[df.apply(lambda row: row.astype(str).str.contains('營業收入').any(), axis=1)])
                
    except Exception as e:
        print(f"Pandas read_html failed: {e}")
        print("Falling back to raw soup inspection")

    # Manual inspection of '營業收入' row
    # Also find the header row to identify column years
    header_tr = soup.find('tr', class_='th') # Typically where headers are, or just first tr
    if not header_tr:
        # Try finding a row with '年度' or '年'
        header_th = soup.find('th', string=lambda x: x and ('年度' in x or '112' in x))
        if header_th:
            header_tr = header_th.parent

    if header_tr:
        print(f"\nHeader Row: {[th.text.strip() for th in header_tr.find_all(['th', 'td'])]}")
    else:
        print("\nHeader Row NOT FOUND")

    rev_node = soup.find(['th', 'td'], string=lambda x: x and '營業收入' in x)
    if rev_node:
        print(f"\nFound '營業收入' node: {rev_node}")
        siblings = rev_node.find_next_siblings('td')
        print(f"Data values: {[s.text.strip() for s in siblings]}")
    else:
        print("\n'營業收入' node NOT FOUND")

if __name__ == "__main__":
    debug_revenue()
