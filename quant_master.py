import os

# 3 Vertical Data Matrix
verticals = [
    {"name": "Debt-Relief", "code": "debt", "payout": "80"},
    {"name": "Personal-Injury-Legal", "code": "legal", "payout": "250"},
    {"name": "Solar-Energy-Savings", "code": "solar", "payout": "60"}
]

# 50 State Matrix
states = ["TX", "CA", "NY", "FL", "IL", "PA", "OH", "GA", "NC", "MI", "NJ", "VA", "WA", "AZ", "MA", "TN", "IN", "MO", "MD", "WI"]

# QUANT COMPILER
def generate_empire():
    urls = [f"https://bohlaletsinana-png.github.io/us-engine/"]
    os.makedirs("pages", exist_ok=True)
    
    for state in states:
        for v in verticals:
            slug = f"{v['code']}-{state.lower()}"
            filename = f"{slug}.html"
            content = f"""<!DOCTYPE html>
<html>
<head>
<title>{v['name']} in {state} | Financial Request</title>
<meta name="description" content="Get {v['name']} options in {state}. Secure online request.">
</head>
<body>
    <h1>{v['name']} Solutions in {state}</h1>
    <div id="rsForm"></div>
    <script src="https://www.rndframe.com/server/web/js/json.min.js"></script>
    <script>
    var inputOptions = {{
       UserID: '57bAzTuNGSSPGBoSoorXXYqa_pvC4jF9wHZrvQzKwZo.',
       Style: 'STYLE3',
       FormID: 'INSTALLMENT_STEP',
       SubID: '{slug}-seo'
    }};
    document.write('<script src="https://www.rndframe.com/server/init.php?vn='+encodeURIComponent(JSON.stringify(inputOptions))+'"><\\/script>');
    </script>
    <p>Disclaimer: Not a lender. Service for {state} residents.</p>
</body>
</html>"""
            with open(filename, "w") as f:
                f.write(content)
            urls.append(f"https://bohlaletsinana-png.github.io/us-engine/{filename}")
    
    with open("sitemap.xml", "w") as sf:
        sf.write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + 
                 "".join([f"<url><loc>{u}</loc></url>" for u in urls]) + '</urlset>')
    print("EMPIRE MULTIPLIED: 60+ Nodes Live.")

if __name__ == "__main__":
    generate_empire()
