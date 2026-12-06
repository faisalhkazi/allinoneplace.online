#!/usr/bin/env python3
"""Adds written explanation (how it works, formula, worked example, FAQ) to the older hand-built calculator pages
and intro text to hub pages. Idempotent: skips pages that already contain data-seo-copy."""
import html, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def faq(items):
    return ''.join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in items)

def block(title, paras, example, items):
    s = '<section class="tool-section" data-seo-copy="1"><h2>How the %s works</h2>' % title
    s += ''.join('<p>%s</p>' % p for p in paras)
    s += '<h3>Worked example</h3><p>%s</p>' % example
    s += '</section><section class="tool-section faq"><h2>Frequently asked questions</h2>%s</section>' % faq(items)
    return '<div class="wrap narrow">' + s + '</div>'

PAGES = {
'markup-calculator.html': ('Markup Calculator', [
 'Markup is the amount you add on top of what an item costs you to arrive at the selling price. It is expressed as a percentage of cost. If an item costs you 500 and you want a 30% markup, you add 30% of 500 (which is 150) and sell it for 650.',
 'The formula is: selling price = cost x (1 + markup / 100). Enter your cost and the markup you want, and the calculator applies this formula and shows the selling price. Everything is calculated in your browser; nothing you type is sent anywhere.',
 'Markup is often confused with margin. Markup is measured against cost, while margin is measured against the selling price. A 30% markup gives a margin of about 23%. Use the Profit Margin Calculator if you want to work from the selling price instead.'],
 'Cost 500 and markup 30%: markup amount = 500 x 0.30 = 150, so the selling price is 500 + 150 = 650.',
 [('What is a good markup percentage?','It depends on the business. Retail often uses 25 to 100 percent, while services and handmade goods can be higher. Check your overheads and what customers will pay rather than copying a number.'),
  ('Is markup the same as profit margin?','No. Markup is profit divided by cost; margin is profit divided by selling price. The same sale always has a lower margin percentage than markup percentage.'),
  ('Does the result include tax?','No. The result is a pre-tax selling price. Use the GST Calculator to add or remove GST afterwards.')]),
'invoice-calculator.html': ('Invoice Calculator', [
 'This calculator works out the total of a simple invoice line: quantity times unit price, less any discount, plus tax. It is useful for quick quotes and for checking the totals on an invoice you have already prepared.',
 'The steps are: subtotal = quantity x unit price; discounted amount = subtotal x (1 - discount / 100); tax = discounted amount x tax rate / 100; total = discounted amount + tax. Discount is applied before tax, which is how most invoices are prepared.',
 'For a full printable invoice with your business name and several line items, use the Invoice Generator in the Business category.'],
 '10 items at 250 each with a 10% discount and 18% tax: subtotal 2,500; after discount 2,250; tax 405; total 2,655.',
 [('Is discount applied before or after tax?','Here it is applied before tax, so tax is charged on the reduced amount. Some businesses invoice differently, so follow the rule that applies to you.'),
  ('Can I use it for GST invoices?','Yes, enter the GST rate as the tax percentage. For a CGST and SGST split use the GST Calculator.'),
  ('Does it save my invoice?','No. It only calculates. Nothing is stored or uploaded.')]),
'break-even-calculator.html': ('Break-even Calculator', [
 'The break-even point is the number of units you must sell before your income covers all of your costs. Below that number you make a loss; above it, each additional unit adds profit.',
 'Enter your fixed costs (rent, salaries, subscriptions: costs that do not change with volume), the variable cost per unit (materials, packaging, delivery) and your selling price per unit. The calculator divides fixed costs by the contribution per unit: break-even units = fixed costs / (price - variable cost).',
 'If the selling price is not higher than the variable cost per unit, you can never break even, because each sale loses money. The calculator tells you when that is the case.'],
 'Fixed costs 50,000, variable cost 40 per unit, price 90 per unit: contribution is 50 per unit, so break-even is 50,000 / 50 = 1,000 units.',
 [('What counts as a fixed cost?','Costs you pay regardless of sales: rent, insurance, salaried staff, software subscriptions and loan repayments.'),
  ('What counts as a variable cost?','Costs that rise with each unit sold: raw materials, packaging, payment fees and shipping.'),
  ('Does break-even include my own salary?','Only if you include it in fixed costs. Many owners do, so the result shows when the business can pay them.')]),
'tip-calculator.html': ('Tip Calculator', [
 'Enter the bill amount, pick a tip percentage (or type your own) and the number of people sharing. The calculator shows the tip, the total and what each person pays.',
 'The tip is the bill multiplied by the percentage. The total is the bill plus the tip, and the per-person amount is the total divided by the number of people. Results update as you change the inputs.',
 'Tipping customs differ between countries and restaurants, and some places already add a service charge. Check your bill before adding a tip.'],
 'Bill 2,400 with a 10% tip split between 4 people: tip 240, total 2,640, 660 each.',
 [('How much should I tip?','Customs vary. Many places use 10 to 20 percent. If a service charge is already on the bill, an extra tip is optional.'),
  ('Can I split unevenly?','This tool splits equally. For uneven splits, work out each share from the total.'),
  ('Is my bill stored?','No. The calculation happens in your browser only.')]),
'profit-margin-calculator.html': ('Profit Margin Calculator', [
 'Profit margin shows how much of each sale you keep as profit. Enter what the item costs you and what you sell it for, and the calculator gives the profit amount, the margin and the markup.',
 'The formulas are: profit = selling price - cost; margin = profit / selling price x 100; markup = profit / cost x 100. Margin is always measured against the selling price, so it can never exceed 100 percent.',
 'Remember that cost here should include everything you spend to deliver the item, not only the purchase price. Otherwise the margin looks better than it is.'],
 'Cost 700 and selling price 1,000: profit 300, margin 300 / 1,000 = 30%, markup 300 / 700 = about 42.9%.',
 [('What is the difference between margin and markup?','Margin divides profit by the selling price; markup divides profit by cost. The same sale has a higher markup than margin.'),
  ('What is a healthy margin?','It varies widely by industry. Compare with similar businesses and make sure it covers your overheads.'),
  ('Does it include tax?','No. Enter pre-tax figures for a meaningful margin.')]),
'gst-calculator.html': ('GST Calculator', [
 'GST (Goods and Services Tax) is added to the price of most goods and services in India. This calculator adds GST to a pre-tax amount, showing the GST amount, its CGST and SGST halves, and the final total.',
 'The formulas are: GST amount = amount x rate / 100; total = amount + GST amount. For a sale within one state the tax is split equally into CGST (central) and SGST (state). For a sale between states, the whole amount is charged as IGST.',
 'Common GST slabs are 5, 12, 18 and 28 percent, but the rate for a product depends on its classification. Check the official GST rate for your product or service before invoicing.'],
 'Amount 10,000 at 18% GST: GST is 1,800 (900 CGST + 900 SGST), so the total is 11,800.',
 [('How do I remove GST from a GST-inclusive price?','Divide the total by (1 + rate / 100). For 11,800 at 18% that is 11,800 / 1.18 = 10,000.'),
  ('What is the difference between CGST, SGST and IGST?','CGST and SGST are the central and state shares of GST on sales within a state. IGST is the single tax on sales between states.'),
  ('Is this tax advice?','No. It is a calculator. Confirm rates and rules with the GST portal or a tax professional.')]),
'age-calculator.html': ('Age Calculator', [
 'Enter a date of birth and the calculator works out the exact age in years, months and days, the total number of days lived and the days left until the next birthday.',
 'It counts complete calendar years and months from the birth date to today, using your device date. Leap years are handled correctly, and someone born on 29 February is counted in the usual way.',
 'Your date of birth stays in your browser. It is not saved or sent to any server.'],
 'Born on 15 March 1990 and checked on 15 March 2025: the age is exactly 35 years, 0 months and 0 days.',
 [('Does it handle leap years?','Yes. Leap days are included when counting days and when finding the next birthday.'),
  ('Why might the days differ from other calculators?','Different tools count month lengths differently. This one counts whole calendar months first, then the remaining days.'),
  ('Is my birth date stored?','No. Everything runs locally in your browser.')]),
'bmi-calculator.html': ('BMI Calculator', [
 'Body Mass Index (BMI) is a simple number comparing weight with height. Enter your height and weight in metric or imperial units and the calculator shows your BMI and the standard category.',
 'The formula is BMI = weight in kilograms / (height in metres) squared. The World Health Organization categories for adults are: under 18.5 underweight, 18.5 to 24.9 normal weight, 25 to 29.9 overweight and 30 or above obese.',
 'BMI is only a screening number. It does not measure body fat or muscle, and it is not suitable for children, pregnant women or athletes with high muscle mass. It is not medical advice; speak to a doctor about your health.'],
 'Weight 70 kg and height 1.75 m: BMI = 70 / (1.75 x 1.75) = 70 / 3.0625 = about 22.9, which is in the normal range.',
 [('Is BMI accurate?','It is a rough guide for most adults. It cannot tell muscle from fat, so use it alongside other measures.'),
  ('Does it work for children?','No. Children use age-and-sex-specific percentile charts.'),
  ('Is my data stored?','No. The calculation runs in your browser and nothing is saved.')]),
'percentage-calculator.html': ('Percentage Calculator', [
 'Choose the type of percentage question you have and enter the two numbers. The calculator can find a percentage of a value, work out what percent one number is of another, and measure percentage change.',
 'The formulas are: X% of Y = Y x X / 100; X is what percent of Y = X / Y x 100; percentage change = (new - old) / old x 100. A positive change is an increase and a negative one is a decrease.',
 'Percentages are used for discounts, marks, interest, tax and growth, so having the formulas on hand saves time when you do not have a calculator open.'],
 '15% of 480 = 480 x 15 / 100 = 72. A price rising from 80 to 100 is a change of (100 - 80) / 80 x 100 = 25%.',
 [('How do I calculate a discount?','Find the percentage of the price and subtract it. 20% off 1,500 is 300 off, giving 1,200.'),
  ('Why is a 50% rise followed by a 50% fall not back to the start?','The second change applies to a larger number. 100 rising 50% is 150; falling 50% is 75.'),
  ('Can I enter decimals?','Yes. Decimal values such as 12.5 are supported.')]),
'emi-calculator.html': ('EMI Calculator', [
 'EMI stands for Equated Monthly Instalment: the fixed amount you pay each month to repay a loan. Enter the loan amount, the yearly interest rate and the term in years to see your EMI, the total interest and the total repayment.',
 'The standard formula is EMI = P x r x (1 + r)^n / ((1 + r)^n - 1), where P is the principal, r is the monthly interest rate (annual rate / 12 / 100) and n is the number of monthly payments. Most banks use this reducing-balance method.',
 'The result is an estimate. Your lender may add processing fees, insurance or a slightly different rounding method, so use their official schedule before signing.'],
 'A loan of 5,00,000 at 10% a year for 5 years: r = 0.10 / 12, n = 60, EMI is about 10,624, total repayment about 6,37,400 and total interest about 1,37,400.',
 [('What affects my EMI most?','The loan amount, the interest rate and the term. A longer term lowers the EMI but increases total interest.'),
  ('Does it include processing fees?','No. Fees and charges depend on the lender and are not included.'),
  ('Is this a loan offer?','No. This is a calculator only. We do not lend money or arrange loans.')]),
'calculator.html': ('Scientific Calculator', [
 'This calculator handles everyday arithmetic as well as scientific functions: powers and roots, logarithms, trigonometry, factorials and constants such as pi and e. Use the buttons or your keyboard to enter an expression.',
 'You can switch between degrees and radians for trigonometric functions, use the inverse toggle for arcsin, arccos and arctan, and review earlier results in the history panel. The expression is evaluated following the usual order of operations: brackets, powers, multiplication and division, then addition and subtraction.',
 'Calculations are done in your browser. Very large or very small results may be shown in scientific notation, and floating-point arithmetic can show tiny rounding differences such as 0.1 + 0.2.'],
 'sin(30) in degree mode gives 0.5; 2^10 gives 1024; 5! gives 120.',
 [('Why do I get a slightly odd answer like 0.30000000000000004?','Computers store decimals in binary, which cannot represent some values exactly. The result is correct to about 15 digits.'),
  ('Should I use degrees or radians?','Use degrees for most school problems unless a question says radians. The angle toggle shows the current mode.'),
  ('Is my history saved?','Only in your own browser and only while you use the page. It is not sent anywhere.')]),
}

HUBS = {
'business-calculators.html': 'These business calculators cover the numbers small businesses check most often: pricing, margins, markup, GST, invoice totals and break-even. Each tool explains the formula it uses and includes a worked example, so you can follow the calculation rather than just trust a number. Results are estimates for planning; confirm tax and accounting decisions with a qualified professional. All calculations run in your browser and your figures are never uploaded.',
'career-tools.html': 'Career tools help you prepare job applications: build a clean resume, then compare it with a job description to see which keywords and skills you may be missing. They run in your browser, so your resume text stays on your device. The suggestions are guidance to help you improve your wording, not a guarantee of any hiring outcome.',
'api-tools.html': 'API tools for developers: format and compare JSON, decode JWTs, build HTTP requests, and encode or decode values you meet while working with web services. Each tool explains what it does and its limits, and everything runs locally in your browser, so tokens and payloads you paste are not sent to our servers. Avoid pasting production secrets into any online tool as a general habit.',
'testing-tools.html': 'Testing tools for QA engineers and developers: generate test data, draft test cases, check regular expressions and XPath, and create UUIDs and hashes. They are designed to save time on routine checks. The data produced is fictional and meant for testing only, and all generation happens in your browser.',
'website-tools.html': 'Website and business tools for site owners: generate meta tags, robots.txt, sitemaps and favicons, format HTML, create QR codes and barcodes, and prepare invoices. Each tool explains how its output is used and where to place it. Everything runs in your browser; check the generated files before publishing them on your own site.',
}

SKIP = {'gst-calculator.html','age-calculator.html','bmi-calculator.html','emi-calculator.html','profit-margin-calculator.html','percentage-calculator.html'}  # already have full copy

def main():
    changed = []
    for f, (title, paras, ex, items) in PAGES.items():
        if f in SKIP:
            continue
        p = os.path.join(ROOT, f)
        t = open(p, encoding='utf-8').read()
        if 'data-seo-copy' in t:
            continue
        b = block(title.replace(' Calculator', ' calculator').replace('Scientific calculator', 'scientific calculator'), paras, ex, items)
        t = t.replace('\n</main>', b + '\n</main>', 1) if '\n</main>' in t else t.replace('</main>', b + '</main>', 1)
        open(p, 'w', encoding='utf-8').write(t); changed.append(f)
    for f, txt in HUBS.items():
        p = os.path.join(ROOT, f)
        t = open(p, encoding='utf-8').read()
        if 'data-seo-copy' in t:
            continue
        b = '<div class="wrap narrow"><section class="tool-section" data-seo-copy="1"><h2>About these tools</h2><p>%s</p></section></div>' % txt
        t = t.replace('</main>', b + '</main>', 1)
        open(p, 'w', encoding='utf-8').write(t); changed.append(f)
    print('updated', len(changed), changed)
main()
