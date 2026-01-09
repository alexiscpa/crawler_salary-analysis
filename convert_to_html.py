import markdown
import codecs

def convert_md_to_html():
    input_file = "analysis_report.md"
    output_file = "analysis_report.html"
    
    try:
        with codecs.open(input_file, mode="r", encoding="utf-8") as f:
            text = f.read()
            
        html_content = markdown.markdown(text, extensions=['tables'])
        
        # Add some basic CSS for better readability
        html_template = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
    body {{
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
        line-height: 1.6;
        color: #333;
        max-width: 800px;
        margin: 0 auto;
        padding: 20px;
    }}
    h1, h2, h3 {{
        color: #2c3e50;
        margin-top: 24px;
        margin-bottom: 16px;
    }}
    h1 {{ border-bottom: 2px solid #eee; padding-bottom: 10px; }}
    h2 {{ border-bottom: 1px solid #eee; padding-bottom: 8px; }}
    table {{
        border-collapse: collapse;
        width: 100%;
        margin: 20px 0;
    }}
    th, td {{
        border: 1px solid #dfe2e5;
        padding: 8px 12px;
        text-align: left;
    }}
    th {{
        background-color: #f6f8fa;
        font-weight: 600;
    }}
    tr:nth-child(even) {{
        background-color: #f8f9fa;
    }}
    code {{
        background-color: #f6f8fa;
        padding: 2px 4px;
        border-radius: 3px;
        font-family: Consolas, monospace;
    }}
    blockquote {{
        border-left: 4px solid #dfe2e5;
        color: #6a737d;
        padding-left: 16px;
        margin-left: 0;
    }}
</style>
</head>
<body>
{html_content}
</body>
</html>
"""
        
        with codecs.open(output_file, "w", encoding="utf-8") as f:
            f.write(html_template)
            
        print(f"Successfully created {output_file}")
        
    except Exception as e:
        print(f"Error converting file: {e}")

if __name__ == "__main__":
    convert_md_to_html()
