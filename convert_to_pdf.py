"""
Converts DOCUMENTATION.md to a styled HTML file that can be printed to PDF.
"""
import markdown

# Read the markdown file
with open("DOCUMENTATION.md", "r", encoding="utf-8") as f:
    md_content = f.read()

# Convert markdown to HTML
html_body = markdown.markdown(md_content, extensions=["tables", "fenced_code"])

# Wrap in a full HTML document with print-friendly CSS
html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>blood care+ — Project Documentation</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

        body {{
            font-family: 'Inter', 'Segoe UI', sans-serif;
            max-width: 850px;
            margin: 40px auto;
            padding: 0 30px;
            color: #1a1a1a;
            line-height: 1.7;
            font-size: 14px;
        }}

        h1 {{
            color: #DC3545;
            font-size: 28px;
            border-bottom: 3px solid #DC3545;
            padding-bottom: 10px;
            margin-top: 40px;
        }}

        h2 {{
            color: #212529;
            font-size: 20px;
            border-bottom: 2px solid #e9ecef;
            padding-bottom: 8px;
            margin-top: 35px;
        }}

        h3 {{
            color: #495057;
            font-size: 16px;
            margin-top: 25px;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 15px 0;
            font-size: 13px;
        }}

        th {{
            background-color: #212529;
            color: white;
            padding: 10px 12px;
            text-align: left;
            font-weight: 600;
        }}

        td {{
            padding: 8px 12px;
            border-bottom: 1px solid #dee2e6;
        }}

        tr:nth-child(even) {{
            background-color: #f8f9fa;
        }}

        code {{
            background-color: #f1f3f5;
            padding: 2px 6px;
            border-radius: 4px;
            font-size: 13px;
            font-family: 'Consolas', 'Courier New', monospace;
        }}

        pre {{
            background-color: #1e1e1e;
            color: #d4d4d4;
            padding: 18px;
            border-radius: 8px;
            overflow-x: auto;
            font-size: 12.5px;
            line-height: 1.5;
        }}

        pre code {{
            background: none;
            padding: 0;
            color: inherit;
        }}

        hr {{
            border: none;
            border-top: 2px solid #e9ecef;
            margin: 35px 0;
        }}

        ul, ol {{
            padding-left: 25px;
        }}

        li {{
            margin-bottom: 4px;
        }}

        strong {{
            color: #212529;
        }}

        /* Print styles */
        @media print {{
            body {{
                margin: 0;
                padding: 20px;
                font-size: 12px;
            }}
            pre {{
                white-space: pre-wrap;
                word-wrap: break-word;
            }}
            h1, h2 {{
                page-break-after: avoid;
            }}
            table {{
                page-break-inside: avoid;
            }}
        }}

        /* Cover page styling for first h1 */
        body > h1:first-child {{
            text-align: center;
            font-size: 34px;
            margin-top: 80px;
            margin-bottom: 40px;
            border-bottom: 4px solid #DC3545;
        }}
    </style>
</head>
<body>
{html_body}
</body>
</html>"""

# Write the HTML file
output_path = "DOCUMENTATION.html"
with open(output_path, "w", encoding="utf-8") as f:
    f.write(html_doc)

print(f"HTML documentation created: {output_path}")
print()
print("TO SAVE AS PDF:")
print("  1. Open DOCUMENTATION.html in your browser (double-click it)")
print("  2. Press Ctrl+P (Print)")
print("  3. Change 'Destination' to 'Save as PDF'")
print("  4. Click 'Save'")
print()
print("Done!")
