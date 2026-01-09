import requests
from bs4 import BeautifulSoup
import pandas as pd

def debug_t164():
    code = '2423'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    }
    
    url = "https://mopsov.twse.com.tw/mops/web/ajax_t164sb04"
    # Try getting Consolidated first (default)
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
    
    print("Requesting ajax_t164sb04 for 2423 Year 113...")
    try:
        res = requests.post(url, data=payload, headers=headers, timeout=20)
        print(f"Status: {res.status_code}")
        
        if res.status_code == 200:
            if '營業收入' in res.text:
                print("Found '營業收入'!")
                soup = BeautifulSoup(res.text, 'html.parser')
                # Try to parse table
                try:
                    dfs = pd.read_html(res.text)
                    for i, df in enumerate(dfs):
                        print(f"Table {i}:")
                        print(df.head())
                        # Check specific row
                        mask = df.apply(lambda x: x.astype(str).str.contains('營業收入').any(), axis=1)
                        if mask.any():
                             print("Revenue Row found:")
                             print(df[mask])
                        
                             # Extract value
                             # Usually columns are like: Item, Value, ...
                             # Let's verify the columns
                             for idx, row in df[mask].iterrows():
                                  print(f"Row {idx} data: {row.tolist()}")
                                  # Try to find the first numeric value
                                  for item in row.tolist():
                                      try:
                                          val = float(str(item).replace(',', ''))
                                          print(f"Potential Revenue Value: {val}")
                                          print(f"In Billions (assuming thousands): {val / 100000:.4f}")
                                      except:
                                          pass
                except:
                    print("Pandas parse failed, using soup")
                    target = soup.find(['th', 'td'], string=lambda x: x and '營業收入' in x)
                    if target:
                        print(f"Target: {target}")
                        print(f"Siblings: {[s.text for s in target.find_next_siblings('td')]}")
            else:
                print("Keyword '營業收入' not found.")
                print(res.text[:500])
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    debug_t164()
