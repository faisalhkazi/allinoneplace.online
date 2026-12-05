/* Single source of truth for categories and tools.
   Drives homepage, search, navigation and (later) sitemap and related tools.
   Rule: only list tools that actually work. `added` (YYYY-MM-DD) feeds "Recently added".
   Modal tools open via ?tool=<key> on their collection page. */
window.AOP_CATEGORIES = [
  {id:'calculators', name:'Calculators',      blurb:'Percentage, age, BMI, EMI, tip and scientific.'},
  {id:'business',    name:'Business',         blurb:'GST, margins, markup, break-even and invoices.'},
  {id:'finance',     name:'Loans & Cards',    blurb:'How loans work, EMI planning and card comparisons.'},
  {id:'developer',   name:'Developer',        blurb:'JSON, JWT, Base64, regex, timestamps and more.'},
  {id:'website',     name:'Website Tools',    blurb:'QR codes, passwords, meta tags, sitemaps.'},
  {id:'qa',          name:'QA & Testing',     blurb:'Test cases, bug reports, test data and SQL.'},
  {id:'career',      name:'Career',           blurb:'Resume builder, analyzer and interview prep.'},
  {id:'islamic',     name:'Islamic',          blurb:'Zakat, prayer, Quran, Hadith and daily duas.'},
  {id:'create',      name:'Create & Learn',   blurb:'Website builder, templates, education and AI tool picks.'}
];

window.AOP_TOOLS = [
  // Calculators
  {n:'Date Calculator', d:'Days between dates, or add and subtract time.', c:'calculators', u:'tools/date-calculator/', k:'days between weekdays add subtract', added:'2026-12-05'},
  {n:'Discount Calculator', d:'Sale price, savings and percent off.', c:'calculators', u:'tools/discount-calculator/', k:'sale percent off coupon', added:'2026-12-05'},
  {n:'Salary Calculator', d:'Convert pay between hourly, monthly and yearly.', c:'calculators', u:'tools/salary-calculator/', k:'wage hourly annual pay', added:'2026-12-05'},
  {n:'Income Tax Calculator', d:'Estimate tax from your own brackets.', c:'calculators', u:'tools/income-tax-calculator/', k:'slabs progressive take home', added:'2026-12-05'},
  {n:'Scientific Calculator', d:'Advanced math, functions and memory.', c:'calculators', u:'calculator.html', k:'math trig log sqrt', pop:1},
  {n:'Percentage Calculator', d:'Percent of, change and difference in one place.', c:'calculators', u:'percentage-calculator.html', k:'percent discount increase', pop:1},
  {n:'Age Calculator', d:'Exact age in years, months and days.', c:'calculators', u:'age-calculator.html', k:'birthday date of birth', pop:1},
  {n:'BMI Calculator', d:'Body mass index with a clear health range.', c:'calculators', u:'bmi-calculator.html', k:'weight height health'},
  {n:'EMI Calculator', d:'Monthly loan payment, interest and total cost.', c:'calculators', u:'emi-calculator.html', k:'loan interest installment', pop:1},
  {n:'Tip Calculator', d:'Split a bill and add a tip in seconds.', c:'calculators', u:'tip-calculator.html', k:'bill split restaurant'},

  // Business
  {n:'Business Expense Calculator', d:'Monthly, annual and first-year costs with CSV export.', c:'business', u:'tools/business-expense-calculator/', k:'costs budget spending', added:'2026-12-05'},
  {n:'GST Calculator', d:'Add or remove GST and see CGST and SGST.', c:'business', u:'gst-calculator.html', k:'tax vat inclusive exclusive', pop:1},
  {n:'Profit Margin Calculator', d:'Profit, margin and markup from cost and price.', c:'business', u:'profit-margin-calculator.html', k:'gross margin selling price'},
  {n:'Markup Calculator', d:'Find the selling price for a target markup.', c:'business', u:'markup-calculator.html', k:'pricing cost'},
  {n:'Break-even Calculator', d:'Units needed to cover your fixed costs.', c:'business', u:'break-even-calculator.html', k:'fixed costs units'},
  {n:'Invoice Calculator', d:'Line items, tax and totals for an invoice.', c:'business', u:'invoice-calculator.html', k:'billing totals'},
  {n:'Invoice Generator', d:'Create a printable invoice preview.', c:'business', u:'website-tools.html?tool=invoice', k:'bill receipt pdf'},
  {n:'Business Name Generator', d:'Brainstorm brandable business names.', c:'business', u:'website-tools.html?tool=business', k:'brand startup naming'},

  // Loans & Cards
  {n:'Loans Overview', d:'Home, car, bike, personal and education loans explained.', c:'finance', u:'loans.html', k:'borrow interest rates', pop:1},
  {n:'Home Loan', d:'How home loans work and what to compare.', c:'finance', u:'home-loan.html', k:'mortgage housing'},
  {n:'Car Loan', d:'Car financing basics and EMI planning.', c:'finance', u:'car-loan.html', k:'auto vehicle'},
  {n:'Bike Loan', d:'Two-wheeler financing basics.', c:'finance', u:'bike-loan.html', k:'motorcycle scooter'},
  {n:'Personal Loan', d:'Unsecured loans: costs, eligibility, comparisons.', c:'finance', u:'personal-loan.html', k:'unsecured'},
  {n:'Education Loan', d:'Funding studies: how education loans work.', c:'finance', u:'education-loan.html', k:'student tuition'},
  {n:'Credit Cards Guide', d:'How to choose a credit card. Comparisons coming soon.', c:'finance', u:'credit-cards.html', k:'rewards cashback bank', pop:1},

  // Developer
  {n:'URL Encoder / Decoder', d:'Percent-encode and decode URLs and query strings.', c:'developer', u:'tools/url-encoder-decoder/', k:'percent encode query', added:'2026-12-05'},
  {n:'Hash Generator', d:'MD5, SHA-1, SHA-256 and SHA-512 of any text.', c:'developer', u:'tools/hash-generator/', k:'md5 sha checksum', added:'2026-12-05'},
  {n:'JSON Compare', d:'See what was added, removed or changed between two JSON documents.', c:'developer', u:'tools/json-compare/', k:'diff difference', added:'2026-12-05'},
  {n:'HTTP Request Builder', d:'Generate cURL, fetch and Python code for a request.', c:'developer', u:'tools/http-request-builder/', k:'curl api request code', added:'2026-12-05'},
  {n:'JSON Formatter', d:'Beautify and minify JSON instantly.', c:'developer', u:'api-tools.html?tool=jsonfmt', k:'pretty print beautify', pop:1},
  {n:'JSON Validator', d:'Check JSON syntax and find the error.', c:'developer', u:'api-tools.html?tool=jsonvalid', k:'lint syntax'},
  {n:'API Response Formatter', d:'Make raw API responses readable.', c:'developer', u:'api-tools.html?tool=api-response-formatter', k:'rest http'},
  {n:'JWT Decoder', d:'Inspect JWT header and payload locally.', c:'developer', u:'api-tools.html?tool=jwt-decoder', k:'token auth bearer', pop:1},
  {n:'HTTP Status Checker', d:'Check a URL\'s HTTP status (browser limits apply).', c:'developer', u:'api-tools.html?tool=http-status-checker', k:'url response code'},
  {n:'Base64 Encoder / Decoder', d:'Encode and decode Base64 text.', c:'developer', u:'website-tools.html?tool=base64', k:'encode decode'},
  {n:'Timestamp Converter', d:'Convert Unix timestamps and dates.', c:'developer', u:'website-tools.html?tool=timestamp', k:'epoch unix date'},
  {n:'UUID Generator', d:'Generate random UUIDs.', c:'developer', u:'website-tools.html?tool=uuid', k:'guid identifier'},
  {n:'Regex Tester', d:'Test regular expressions with live matches.', c:'developer', u:'testing-tools.html?tool=regex-tester', k:'regular expression pattern'},
  {n:'Color Converter', d:'Convert between HEX, RGB and HSL.', c:'developer', u:'website-tools.html?tool=color', k:'hex rgb hsl css'},
  {n:'HTML Formatter', d:'Clean up and indent HTML.', c:'developer', u:'website-tools.html?tool=htmlfmt', k:'beautify markup'},
  {n:'File Converter', d:'Convert common text, data and office files.', c:'developer', u:'file-converter.html', k:'pdf docx xlsx pptx csv'},

  // Website tools
  {n:'Word Counter', d:'Words, characters, sentences and reading time.', c:'website', u:'tools/word-counter/', k:'count characters text length', added:'2026-12-05'},
  {n:'QR Code Generator', d:'Create a QR code for any link or text.', c:'website', u:'website-tools.html?tool=qr', k:'qrcode scan', pop:1},
  {n:'Password Generator', d:'Strong random passwords, made in your browser.', c:'website', u:'website-tools.html?tool=password', k:'secure random', pop:1},
  {n:'Barcode Generator', d:'Generate barcodes for products and labels.', c:'website', u:'website-tools.html?tool=barcode', k:'ean upc code128'},
  {n:'URL Shortener', d:'Shorten long links.', c:'website', u:'website-tools.html?tool=shortener', k:'link short'},
  {n:'Meta Tag Generator', d:'Generate SEO and social meta tags.', c:'website', u:'website-tools.html?tool=meta', k:'seo open graph'},
  {n:'Favicon Generator', d:'Create a favicon for your site.', c:'website', u:'website-tools.html?tool=favicon', k:'icon'},
  {n:'Sitemap Generator', d:'Build an XML sitemap from your URLs.', c:'website', u:'website-tools.html?tool=sitemap', k:'seo xml'},
  {n:'Robots.txt Generator', d:'Write a robots.txt for crawlers.', c:'website', u:'website-tools.html?tool=robots', k:'seo crawler'},
  {n:'Website Monitor', d:'Check whether a site responds.', c:'website', u:'website-monitor.html', k:'uptime availability'},

  // QA
  {n:'XPath Tester', d:'Evaluate XPath on HTML or XML and see the matches.', c:'qa', u:'tools/xpath-tester/', k:'selector xml html selenium', added:'2026-12-05'},
  {n:'Test Case Generator', d:'Draft structured test cases from a feature.', c:'qa', u:'testing-tools.html?tool=test-case-generator', k:'testing qa scenario'},
  {n:'Bug Report Generator', d:'Write a clear, reproducible bug report.', c:'qa', u:'testing-tools.html?tool=bug-report-generator', k:'defect jira'},
  {n:'Test Data Generator', d:'Create CSV test data fast.', c:'qa', u:'testing-tools.html?tool=test-data-generator', k:'csv sample fake'},
  {n:'Random Test Data', d:'Random names, emails and values for testing.', c:'qa', u:'testing-tools.html?tool=random-test-data-generator', k:'user data fake'},
  {n:'SQL Query Generator', d:'Generate common SQL queries.', c:'qa', u:'testing-tools.html?tool=sql-query-generator', k:'database select'},

  // Career
  {n:'ATS Resume Builder', d:'Build a recruiter-friendly resume.', c:'career', u:'resume-builder.html', k:'cv curriculum vitae', pop:1},
  {n:'Resume Analyzer', d:'Score your resume against a job.', c:'career', u:'career-tools.html?tool=resume-analyzer', k:'ats cv'},
  {n:'Job Description Analyzer', d:'Pull out the skills a job really wants.', c:'career', u:'career-tools.html?tool=job-description-analyzer', k:'keywords jd'},
  {n:'Mock Interview', d:'Practice answering interview questions.', c:'career', u:'career-tools.html?tool=mock-interview', k:'interview prep'},
  {n:'QA Interview Questions', d:'Generate QA interview questions.', c:'career', u:'career-tools.html?tool=qa-interview-question-generator', k:'testing interview'},

  // Islamic
  {n:'Zakat Calculator', d:'Estimate your zakat.', c:'islamic', u:'islamic-tools.html?tool=zakat', k:'charity nisab'},
  {n:'Prayer Times Helper', d:'Prayer time helper.', c:'islamic', u:'islamic-tools.html?tool=prayer', k:'salah namaz'},
  {n:'Qibla Helper', d:'Find the direction of the Qibla.', c:'islamic', u:'islamic-tools.html?tool=qibla', k:'direction mecca'},
  {n:'Hijri Date Helper', d:'Convert between Hijri and Gregorian dates.', c:'islamic', u:'islamic-tools.html?tool=hijri', k:'calendar islamic date'},
  {n:'Ramadan Countdown', d:'Days until Ramadan.', c:'islamic', u:'islamic-tools.html?tool=ramadan', k:'fasting'},
  {n:'Tasbeeh Counter', d:'A simple digital tasbeeh.', c:'islamic', u:'islamic-tools.html?tool=tasbeeh', k:'dhikr counter'},
  {n:'Daily Dua', d:'A dua for everyday moments.', c:'islamic', u:'islamic-tools.html?tool=dua', k:'supplication'},
  {n:'Quran Resources', d:'Read and explore the Quran.', c:'islamic', u:'islamic-tools.html?tool=quran', k:'quran recitation'},
  {n:'Hadith Resources', d:'Explore Hadith collections.', c:'islamic', u:'islamic-tools.html?tool=hadith', k:'sunnah'},
  {n:'Islamic Quiz', d:'Test your Islamic knowledge.', c:'islamic', u:'islamic-tools.html?tool=quiz', k:'trivia'},

  // Create & Learn
  {n:'Website Builder', d:'Start a site from a ready-made template.', c:'create', u:'website-builder.html', k:'template html', added:'2026-09-27'},
  {n:'Website Templates', d:'Free multi-page templates to download.', c:'create', u:'templates.html', k:'download zip', added:'2026-09-27'},
  {n:'Education Hub', d:'Learning resources and study help.', c:'create', u:'education.html', k:'study learn', added:'2026-09-28'},
  {n:'AI Tools Guide', d:'Honest picks of AI tools for work and content.', c:'create', u:'ai-tools-advice.html', k:'chatgpt claude canva writing'},
  {n:'Videos', d:'Watch the latest videos.', c:'create', u:'videos.html', k:'youtube'}
];

/* Site-wide configuration. Leave blank until real values exist. */
window.AOP_CONFIG = {
  newsletterAction: '',   // POST endpoint of your email provider; section stays hidden while empty
  youtube: 'https://www.youtube.com/@NoorHadithUrdu'
};
