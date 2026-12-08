import os
import glob

# 1. Remove mismatched test pages safely (keeps google*.html intact)
for pattern in ("debt-*.html", "legal-*.html", "solar-*.html"):
    for old_file in glob.glob(pattern):
        os.remove(old_file)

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
JS_USER_ID = "57bAzTunGSSPGBoSoorXXYqa_pvC4jF9wHZrvQzKwZo."
LINK_ID = "57bAzTunGSSPGBoSoorXXyQa_pvC4jF9wHZrvQzKwZo."

ROUND_SKY_SCRIPT = """<script src="https://www.rndframe.com/server/web/js/json.min.js" type="text/javascript"></script>
        <script type='text/javascript'>
        var srcURL= 'https://www.rndframe.com/server';
        var inputOptions = {
           UserID: '__JS_UID__',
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
        </script>
        <div class="fallback-box">
            <p>Trouble viewing the form above? Continue directly below:</p>
            <a class="cta-btn" href="https://www.honestloans.net?id=__LINK_UID__&subId=__SUBID__" target="_blank" rel="noopener noreferrer">Open Secure Request Portal &rarr;</a>
        </div>"""

CALCULATOR_HTML = """
    <div class="card">
        <h3>Installment Payment &amp; Cost Estimator</h3>
        <p style="font-size:14px;color:#475569;">Plan your monthly budget and view total estimated repayment costs before submitting a request. For educational estimation only.</p>
        <div class="calc-grid">
            <div>
                <label>Amount ($100 - $2,500):</label>
                <input type="number" id="calcAmt" value="1500" min="100" max="2500">
            </div>
            <div>
                <label>Term (Months):</label>
                <select id="calcTerm">
                    <option value="6">6 Months</option>
                    <option value="12" selected>12 Months</option>
                    <option value="18">18 Months</option>
                    <option value="24">24 Months</option>
                </select>
            </div>
            <div>
                <label>Sample Rate (APR %):</label>
                <select id="calcApr">
                    <option value="15">15% APR</option>
                    <option value="24" selected>24% APR</option>
                    <option value="35">35% APR</option>
                </select>
            </div>
        </div>
        <button type="button" class="calc-btn" onclick="calcEst()">Calculate Breakdown</button>
        <div id="calcOut" class="calc-result">
            Monthly Payment: <strong>$141.84</strong> | Total Interest: <strong>$202.07</strong> | Total Paid: <strong>$1,702.07</strong>
        </div>
        <script>
        function calcEst() {
            var p = Math.min(2500, Math.max(100, parseFloat(document.getElementById('calcAmt').value) || 1500));
            var n = parseInt(document.getElementById('calcTerm').value);
            var r = (parseFloat(document.getElementById('calcApr').value) / 100) / 12;
            var m = (p * r * Math.pow(1 + r, n)) / (Math.pow(1 + r, n) - 1);
            var total = m * n;
            var interest = total - p;
            document.getElementById('calcOut').innerHTML =
                'Monthly Payment: <strong>$' + m.toFixed(2) + '</strong> | ' +
                'Total Interest: <strong>$' + interest.toFixed(2) + '</strong> | ' +
                'Total Paid: <strong>$' + total.toFixed(2) + '</strong>';
        }
        </script>
    </div>"""

COMPLIANCE_FOOTER = """<footer>
        <p><strong>Disclosure Statement:</strong> This website does not constitute an offer or solicitation to lend. The Operator of this website is NOT A LENDER, does not make loan or credit decisions, and does not broker loans. The operator of this Web Site is not an agent, representative, or broker of any lender and does not endorse or charge you for any service or product. This website provides a referral service only. Completion of this request in no way guarantees that you will be approved for a loan offer, and loans are not available in all states. Short-term loans are not a long-term financial solution. Amounts, rates, and renewal policies vary by state and lender. Please borrow responsibly.</p>
        <p><a href="index.html">National Installment Directory</a></p>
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
        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; line-height: 1.65; color: #1e293b; max-width: 720px; margin: 30px auto; padding: 20px; background: #f8fafc; }
        .hero { background: #0f172a; color: white; padding: 30px; border-radius: 8px; text-align: center; }
        .hero h1 { margin-top: 0; font-size: 25px; }
        .card { background: white; border: 1px solid #cbd5e1; padding: 24px; border-radius: 8px; margin-top: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.04); }
        .local-note { background: #e0f2fe; color: #0369a1; padding: 12px; border-radius: 6px; margin-bottom: 15px; font-size: 14px; text-align: center; }
        .fallback-box { margin-top: 16px; padding-top: 14px; border-top: 1px solid #e2e8f0; text-align: center; font-size: 13px; color: #475569; }
        .cta-btn { display: inline-block; background: #2563eb; color: #ffffff; padding: 12px 22px; border-radius: 6px; font-weight: 600; text-decoration: none; font-size: 15px; }
        .calc-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 12px; margin-bottom: 14px; }
        .calc-grid label { display: block; font-size: 13px; font-weight: 600; margin-bottom: 4px; }
        .calc-grid input, .calc-grid select { width: 100%; padding: 9px; border: 1px solid #cbd5e1; border-radius: 6px; box-sizing: border-box; }
        .calc-btn { background: #0f172a; color: white; border: none; padding: 10px 16px; border-radius: 6px; cursor: pointer; font-weight: 600; }
        .calc-result { margin-top: 12px; padding: 12px; background: #f1f5f9; border-radius: 6px; font-size: 14px; }
        .directory ul { padding-left: 20px; columns: 2; }
        .directory li { margin-bottom: 8px; font-size: 14px; }
        .directory a, footer a { color: #2563eb; text-decoration: none; }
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
        <h3>Confidential Online Request</h3>
        __SCRIPT__
    </div>

    __CALC__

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
        <h3>Installment Loan Overview for {city}, {state_full}</h3>
        <p>Residents in {city} and {region} looking for structured installment payment schedules can calculate estimated monthly repayments above, then submit a safe and secure request online.</p>
        <h4>Key Details for {city} Borrowers</h4>
        <p><strong>Easy Process:</strong> Submitting an online request is quick and convenient from any mobile or desktop device, and funds may be available as soon as the next business day depending on lender review and bank processing.</p>
        <p><strong>State Rules:</strong> Available loan amounts up to $2,500, repayment schedules, and lender availability depend on {state_full} laws and individual lender terms.</p>
    </div>"""

        script_html = (ROUND_SKY_SCRIPT
            .replace("__JS_UID__", JS_USER_ID)
            .replace("__LINK_UID__", LINK_ID)
            .replace("__SUBID__", f"{code}-seo")
        )

        page_html = (PAGE_TEMPLATE
            .replace("__CANONICAL__", canonical)
            .replace("__TITLE__", f"{city}, {state} Installment Loan Estimator & Options")
            .replace("__META_DESC__", f"Estimate monthly payments, total interest, and submit a confidential installment request in {city}, {state_full} ({region}).")
            .replace("__H1__", f"{city}, {state} Installment Estimator &amp; Options")
            .replace("__SUBHEAD__", f"Budget planning and confidential online request portal for {city}, {state_full}.")
            .replace("__LOCAL_BANNER__", f'<div class="local-note">Serving {city}, {region}, and surrounding {state} communities.</div>')
            .replace("__SCRIPT__", script_html)
            .replace("__CALC__", CALCULATOR_HTML)
            .replace("__BODY_CONTENT__", body_html)
            .replace("__FOOTER__", COMPLIANCE_FOOTER)
        )

        with open(filename, "w", encoding="utf-8") as f:
            f.write(page_html)
        urls.append(canonical)

    hub_body = f"""
    <div class="card directory">
        <h3>US Regional Financial Directory (30 Metropolitan Hubs)</h3>
        <p>Select your city below to view local installment planning tools and request portals:</p>
        <ul>{"".join(directory_links)}</ul>
    </div>"""

    hub_script = (ROUND_SKY_SCRIPT
        .replace("__JS_UID__", JS_USER_ID)
        .replace("__LINK_UID__", LINK_ID)
        .replace("__SUBID__", "national-hub")
    )

    hub_html = (PAGE_TEMPLATE
        .replace("__CANONICAL__", f"{DOMAIN}/")
        .replace("__TITLE__", "US Installment Estimator & Financial Options | National Hub")
        .replace("__META_DESC__", "Calculate monthly installment estimates, total interest, and submit a confidential online request across 30 major US cities.")
        .replace("__H1__", "US Installment Estimator &amp; Request Portal")
        .replace("__SUBHEAD__", "Confidential online options across 30 US metropolitan regions.")
        .replace("__LOCAL_BANNER__", '<div class="local-note">Available for eligible US residents aged 18+ in participating states.</div>')
        .replace("__SCRIPT__", hub_script)
        .replace("__CALC__", CALCULATOR_HTML)
        .replace("__BODY_CONTENT__", hub_body)
        .replace("__FOOTER__", COMPLIANCE_FOOTER.replace('<p><a href="index.html">National Installment Directory</a></p>', ''))
    )

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(hub_html)

    sitemap_content = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for url in urls:
        priority = "1.0" if url == f"{DOMAIN}/" else "0.8"
        sitemap_content += f"  <url>\n    <loc>{url}</loc>\n    <changefreq>weekly</changefreq>\n    <priority>{priority}</priority>\n  </url>\n"
    sitemap_content += '</urlset>'

    with open("sitemap.xml", "w", encoding="utf-8") as sf:
        sf.write(sitemap_content)

    with open("robots.txt", "w", encoding="utf-8") as rf:
        rf.write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")

    print("CLEAN QUANT REBUILD COMPLETE!")

if __name__ == "__main__":
    compile_empire()
