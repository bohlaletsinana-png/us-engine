import os

target_cities = [
    {"city": "Houston", "state": "TX", "region": "Harris County", "code": "houston"},
    {"city": "Chicago", "state": "IL", "region": "Cook County", "code": "chicago"},
    {"city": "Phoenix", "state": "AZ", "region": "Maricopa County", "code": "phoenix"},
    {"city": "Miami", "state": "FL", "region": "Miami-Dade County", "code": "miami"},
    {"city": "Atlanta", "state": "GA", "region": "Fulton County", "code": "atlanta"},
    {"city": "Philadelphia", "state": "PA", "region": "Philadelphia County", "code": "philadelphia"},
    {"city": "Los Angeles", "state": "CA", "region": "Los Angeles County", "code": "los-angeles"},
    {"city": "New York", "state": "NY", "region": "Manhattan Borough", "code": "new-york"},
    {"city": "San Antonio", "state": "TX", "region": "Bexar County", "code": "san-antonio"},
    {"city": "San Diego", "state": "CA", "region": "San Diego County", "code": "san-diego"},
    {"city": "Dallas", "state": "TX", "region": "Dallas County", "code": "dallas"},
    {"city": "Austin", "state": "TX", "region": "Travis County", "code": "austin"},
    {"city": "Jacksonville", "state": "FL", "region": "Duval County", "code": "jacksonville"},
    {"city": "Fort Worth", "state": "TX", "region": "Tarrant County", "code": "fort-worth"},
    {"city": "Columbus", "state": "OH", "region": "Franklin County", "code": "columbus"},
    {"city": "Charlotte", "state": "NC", "region": "Mecklenburg County", "code": "charlotte"},
    {"city": "San Francisco", "state": "CA", "region": "San Francisco County", "code": "san-francisco"},
    {"city": "Indianapolis", "state": "IN", "region": "Marion County", "code": "indianapolis"},
    {"city": "Seattle", "state": "WA", "region": "King County", "code": "seattle"},
    {"city": "Denver", "state": "CO", "region": "Denver County", "code": "denver"},
    {"city": "Washington", "state": "DC", "region": "District of Columbia", "code": "washington-dc"},
    {"city": "Boston", "state": "MA", "region": "Suffolk County", "code": "boston"},
    {"city": "El Paso", "state": "TX", "region": "El Paso County", "code": "el-paso"},
    {"city": "Nashville", "state": "TN", "region": "Davidson County", "code": "nashville"},
    {"city": "Detroit", "state": "MI", "region": "Wayne County", "code": "detroit"},
    {"city": "Oklahoma City", "state": "OK", "region": "Oklahoma County", "code": "oklahoma-city"},
    {"city": "Las Vegas", "state": "NV", "region": "Clark County", "code": "las-vegas"},
    {"city": "Louisville", "state": "KY", "region": "Jefferson County", "code": "louisville"},
    {"city": "Baltimore", "state": "MD", "region": "Baltimore City", "code": "baltimore"},
    {"city": "Milwaukee", "state": "WI", "region": "Milwaukee County", "code": "milwaukee"}
]

state_names = {
    "TX": "Texas", "IL": "Illinois", "AZ": "Arizona", "FL": "Florida",
    "GA": "Georgia", "PA": "Pennsylvania", "CA": "California", "NY": "New York",
    "OH": "Ohio", "NC": "North Carolina", "IN": "Indiana", "WA": "Washington",
    "CO": "Colorado", "DC": "District of Columbia", "MA": "Massachusetts",
    "TN": "Tennessee", "MI": "Michigan", "OK": "Oklahoma", "NV": "Nevada",
    "KY": "Kentucky", "MD": "Maryland", "WI": "Wisconsin"
}

DOMAIN = "https://bohlaletsinana-png.github.io/us-engine"

ROUND_SKY_SCRIPT = """<script src="https://www.rndframe.com/server/web/js/json.min.js" type="text/javascript"></script>
        <script type='text/javascript'>
        var srcURL= 'https://www.rndframe.com/server';
        var inputOptions = {
           UserID: '57bAzTuNGSSPGBoSoorXXYqa_pvC4jF9wHZrvQzKwZo.',
           Style: 'STYLE3',
           FormID: 'INSTALLMENT_STEP',
           SubID: '__SUBID__',
           SubID2: '',
           SubID3: '',
           Domain: '',
           Height: 'AUTO',
           StepAmountSelect: 'buttons'
        };
        document.write('<scr'+'ipt type="text/javascript" src="'+ srcURL +'/init.php?vn=' + encodeURIComponent(JSON.stringify(inputOptions)) + '"></scr'+'ipt>');
        if(!inputOptions.TargetDivID){document.write('<di'+'v id="rsForm"></di'+'v>');}
        </script>"""

COMPLIANCE_FOOTER = """<footer>
        <p><strong>Important Disclosure:</strong> This website does not constitute an offer or solicitation to lend. The Operator of this website is NOT A LENDER, does not make loan or credit decisions, and does not broker loans. The operator of this Web Site is not an agent, representative, or broker of any lender and does not endorse or charge you for any service or product. This website provides a referral service only. Completion of an online request in no way guarantees loan approval or a specific loan amount, and loans are not available in all states. Short-term loans are not a long-term financial solution. Amounts, rates, and repayment terms vary by state and lender. Please borrow responsibly.</p>
        <p><a href="index.html">Back to National Financial Directory</a></p>
    </footer>"""

PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="__CANONICAL__">
    <title>__TITLE__</title>
    <meta name="description" content="__META_DESC__">
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; line-height: 1.65; color: #1e293b; max-width: 700px; margin: 30px auto; padding: 20px; background: #f8fafc; }
        .hero { background: #0f172a; color: white; padding: 30px; border-radius: 8px; text-align: center; }
        .hero h1 { margin-top: 0; font-size: 26px; }
        .card { background: white; border: 1px solid #cbd5e1; padding: 25px; border-radius: 8px; margin-top: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); }
        .local-note { background: #e0f2fe; color: #0369a1; padding: 12px; border-radius: 6px; margin-bottom: 15px; font-size: 14px; text-align: center; }
        .info-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin: 15px 0; }
        .info-box { background: #f1f5f9; padding: 12px; border-radius: 6px; font-size: 14px; }
        .directory ul { padding-left: 20px; columns: 2; }
        .directory li { margin-bottom: 8px; font-size: 14px; }
        .directory a, footer a { color: #2563eb; text-decoration: none; }
        .directory a:hover, footer a:hover { text-decoration: underline; }
        footer { text-align: center; font-size: 12px; color: #64748b; margin-top: 30px; line-height: 1.5; }
    </style>
</head>
<body>
    <div class="hero">
        <h1>__H1__</h1>
        <p>__SUBHEAD__</p>
    </div>

    <div class="card">
        __LOCAL_BANNER__
        <h3>Quick &amp; Confidential Online Request</h3>
        __SCRIPT__
    </div>

    __BODY_CONTENT__

    __FOOTER__
</body>
</html>
"""

def compile_empire():
    urls = [f"{DOMAIN}/"]
    directory_links = []

    for item in target_cities:
        city = item["city"]
        state = item["state"]
        state_full = state_names.get(state, state)
        region = item["region"]
        code = item["code"]
        filename = f"{code}.html"
        canonical = f"{DOMAIN}/{filename}"

        directory_links.append(f'<li><a href="{filename}">{city}, {state}</a></li>')

        body_html = f"""
    <div class="card">
        <h3>Installment &amp; Financial Options in {city}, {state_full}</h3>
        <p>Residents across {city} and {region} seeking structured installment financing or personal budget flexibility can submit a confidential online request above to review options from participating lenders.</p>
        <div class="info-grid">
            <div class="info-box"><strong>Service Region:</strong><br>{city}, {region} ({state})</div>
            <div class="info-box"><strong>Process Type:</strong><br>Safe &amp; Secure Online Request</div>
        </div>
        <h4>Common Questions for {city} Borrowers</h4>
        <p><strong>How fast is the online process?</strong><br>Submitting a request takes only a few minutes, and if an option is presented by a lender, funds may be available as soon as the next business day depending on bank processing times.</p>
        <p><strong>Do terms vary in {state_full}?</strong><br>Yes. Available installment amounts, repayment schedules, and state lending rules depend on {state_full} regulations and individual lender underwriting.</p>
    </div>"""

        script_html = ROUND_SKY_SCRIPT.replace("__SUBID__", f"{code}-seo")

        page_html = (PAGE_TEMPLATE
            .replace("__CANONICAL__", canonical)
            .replace("__TITLE__", f"{city}, {state} Personal Loan & Financial Options")
            .replace("__META_DESC__", f"Convenient and confidential installment loan request options for residents of {city}, {state_full} ({region}).")
            .replace("__H1__", f"{city}, {state} Financial &amp; Installment Options")
            .replace("__SUBHEAD__", f"Review personal installment options available for residents across {city}, {state_full}.")
            .replace("__LOCAL_BANNER__", f'<div class="local-note">Serving {city}, {region}, and surrounding {state} communities.</div>')
            .replace("__SCRIPT__", script_html)
            .replace("__BODY_CONTENT__", body_html)
            .replace("__FOOTER__", COMPLIANCE_FOOTER)
        )

        with open(filename, "w", encoding="utf-8") as f:
            f.write(page_html)
        urls.append(canonical)
        print(f"Compiled: {filename}")

    # Auto-build Master Hub index.html linking ALL 30 cities
    hub_body = f"""
    <div class="card directory">
        <h3>US Regional Financial Directory (30 Major Hubs)</h3>
        <p>Select your metropolitan area below to view regional installment and financial request pages:</p>
        <ul>
            {"".join(directory_links)}
        </ul>
    </div>"""

    hub_script = ROUND_SKY_SCRIPT.replace("__SUBID__", "national-hub")
    hub_html = (PAGE_TEMPLATE
        .replace("__CANONICAL__", f"{DOMAIN}/")
        .replace("__TITLE__", "US Financial & Installment Options | National Directory")
        .replace("__META_DESC__", "Confidential online request portal for installment and personal financial options across 30 major US metropolitan areas.")
        .replace("__H1__", "US Financial &amp; Installment Options")
        .replace("__SUBHEAD__", "National Directory &amp; Regional Financial Request Portal")
        .replace("__LOCAL_BANNER__", '<div class="local-note">Available for eligible US residents aged 18+ across participating states.</div>')
        .replace("__SCRIPT__", hub_script)
        .replace("__BODY_CONTENT__", hub_body)
        .replace("__FOOTER__", COMPLIANCE_FOOTER.replace('<p><a href="index.html">Back to National Financial Directory</a></p>', ''))
    )

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(hub_html)

    # Auto-build sitemap.xml
    sitemap_content = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for url in urls:
        priority = "1.0" if url == f"{DOMAIN}/" else "0.8"
        sitemap_content += f"  <url>\n    <loc>{url}</loc>\n    <changefreq>weekly</changefreq>\n    <priority>{priority}</priority>\n  </url>\n"
    sitemap_content += '</urlset>'

    with open("sitemap.xml", "w", encoding="utf-8") as sf:
        sf.write(sitemap_content)

    # Auto-build robots.txt for Google & Bing crawlers
    robots_content = f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n"
    with open("robots.txt", "w", encoding="utf-8") as rf:
        rf.write(robots_content)

    print("\nQUANT UPGRADE COMPLETE: Fixed JS tag, built 30 rich pages, updated index.html, sitemap.xml, and robots.txt!")

if __name__ == "__main__":
    compile_empire()
