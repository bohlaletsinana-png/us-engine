import os

# The Quant Matrix: 30 Major US Metropolitan Financial Hubs
target_cities = [
    {"city": "Houston", "state": "TX", "region": "Harris County", "code": "houston"},
    {"city": "Chicago", "state": "IL", "region": "Cook County", "code": "chicago"},
    {"city": "Phoenix", "state": "AZ", "region": "Maricopa County", "code": "phoenix"},
    {"city": "Miami", "state": "FL", "region": "Miami-Dade County", "code": "miami"},
    {"city": "Atlanta", "state": "GA", "region": "Fulton County", "code": "atlanta"},
    {"city": "Philadelphia", "state": "PA", "region": "Philadelphia County", "code": "philadelphia"},
    {"city": "Los-Angeles", "state": "CA", "region": "Los Angeles County", "code": "los-angeles"},
    {"city": "New-York", "state": "NY", "region": "Manhattan Borough", "code": "new-york"},
    {"city": "San-Antonio", "state": "TX", "region": "Bexar County", "code": "san-antonio"},
    {"city": "San-Diego", "state": "CA", "region": "San Diego County", "code": "san-diego"},
    {"city": "Dallas", "state": "TX", "region": "Dallas County", "code": "dallas"},
    {"city": "Austin", "state": "TX", "region": "Travis County", "code": "austin"},
    {"city": "Jacksonville", "state": "FL", "region": "Duval County", "code": "jacksonville"},
    {"city": "Fort-Worth", "state": "TX", "region": "Tarrant County", "code": "fort-worth"},
    {"city": "Columbus", "state": "OH", "region": "Franklin County", "code": "columbus"},
    {"city": "Charlotte", "state": "NC", "region": "Mecklenburg County", "code": "charlotte"},
    {"city": "San-Francisco", "state": "CA", "region": "San Francisco County", "code": "san-francisco"},
    {"city": "Indianapolis", "state": "IN", "region": "Marion County", "code": "indianapolis"},
    {"city": "Seattle", "state": "WA", "region": "King County", "code": "seattle"},
    {"city": "Denver", "state": "CO", "region": "Denver County", "code": "denver"},
    {"city": "Washington", "state": "DC", "region": "District of Columbia", "code": "washington-dc"},
    {"city": "Boston", "state": "MA", "region": "Suffolk County", "code": "boston"},
    {"city": "El-Paso", "state": "TX", "region": "El Paso County", "code": "el-paso"},
    {"city": "Nashville", "state": "TN", "region": "Davidson County", "code": "nashville"},
    {"city": "Detroit", "state": "MI", "region": "Wayne County", "code": "detroit"},
    {"city": "Oklahoma-City", "state": "OK", "region": "Oklahoma County", "code": "oklahoma-city"},
    {"city": "Las-Vegas", "state": "NV", "region": "Clark County", "code": "las-vegas"},
    {"city": "Louisville", "state": "KY", "region": "Jefferson County", "code": "louisville"},
    {"city": "Baltimore", "state": "MD", "region": "Baltimore City", "code": "baltimore"},
    {"city": "Milwaukee", "state": "WI", "region": "Milwaukee County", "code": "milwaukee"}
]

DOMAIN = "https://bohlaletsinana-png.github.io/us-engine"

def get_template(city, state, region, code):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{city} Financial & Loan Solutions</title>
    <meta name="description" content="Review accredited financial restructuring and loan options available for residents across {city}, {state} ({region}).">
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; line-height: 1.6; color: #1e293b; max-width: 650px; margin: 40px auto; padding: 20px; background: #f8fafc; }}
        .hero {{ background: #0f172a; color: white; padding: 30px; border-radius: 8px; text-align: center; }}
        .form-container {{ background: white; border: 1px solid #cbd5e1; padding: 25px; border-radius: 8px; margin-top: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); }}
        .local-note {{ background: #e0f2fe; color: #0369a1; padding: 12px; border-radius: 6px; margin-bottom: 15px; font-size: 14px; text-align: center; }}
        footer {{ text-align: center; font-size: 12px; color: #64748b; margin-top: 30px; }}
    </style>
</head>
<body>
    <div class="hero">
        <h1>{city} Financial & Loan Solutions</h1>
        <p>Review accredited financial restructuring and loan options available for residents across {city}, {state}.</p>
    </div>
    <div class="form-container">
        <div class="local-note">📍 Serving {city}, {region}, and surrounding {state} areas.</div>
        <h3>Check Your Eligibility</h3>
        <script src="https://www.rndframe.com/server/web/js/json.min.js" type="text/javascript"></script>
        <script type='text/javascript'>
        var srcURL= 'https://www.rndframe.com/server';
        var inputOptions = {{
           UserID: '57bAzTuNGSSPGBoSoorXXYqa_pvC4jF9wHZrvQzKwZo.',
           Style: 'STYLE3',
           FormID: 'INSTALLMENT_STEP',
           SubID: '{code}-seo',
           SubID2: '',
           SubID3: '',
           Domain: '',
           Height: 'AUTO',
           StepAmountSelect: 'buttons'
        }};
        document.write('<scr'+'ipt type="text/javascript" src="'+ srcURL +'/init.php?vn=' + encodeURIComponent(JSON.stringify(inputOptions)) + ''></scr'+'ipt>');
        if(!inputOptions.TargetDivID){{document.write('<di'+'v id="rsForm"></di'+'v>');}}
        </script>
    </div>
    <footer>
        <p>Disclaimer: This website does not constitute an offer or solicitation to lend. The Operator of this website is NOT A LENDER and does not make loan or credit decisions.</p>
    </footer>
</body>
</html>
"""

def compile_empire():
    urls = [f"{DOMAIN}/"]
    for item in target_cities:
        filename = f"{item['code']}.html"
        rendered_html = get_template(item['city'], item['state'], item['region'], item['code'])
        with open(filename, "w", encoding="utf-8") as f:
            f.write(rendered_html)
        urls.append(f"{DOMAIN}/{filename}")
        print(f"Compiled: {filename}")

    sitemap_content = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for url in urls:
        priority = "1.0" if url == f"{DOMAIN}/" else "0.8"
        sitemap_content += f"  <url>\n    <loc>{url}</loc>\n    <changefreq>weekly</changefreq>\n    <priority>{priority}</priority>\n  </url>\n"
    sitemap_content += '</urlset>'

    with open("sitemap.xml", "w", encoding="utf-8") as sf:
        sf.write(sitemap_content)
    print("\nEMPIRE COMPILED SUCCESSFULLY!")

if __name__ == "__main__":
    compile_empire()
