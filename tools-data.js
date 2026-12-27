/* Single source of truth for categories and tools.
   Drives homepage, search, navigation and (later) sitemap and related tools.
   Rule: only list tools that actually work. `added` (YYYY-MM-DD) feeds "Recently added".
   Modal tools open via ?tool=<key> on their collection page. */
window.AOP_CATEGORIES = [
  {id:'calculators', name:'Calculators',      blurb:'Percentage, age, BMI, EMI, tip and scientific.'},
  {id:'business',    name:'Business',         blurb:'GST, margins, markup, break-even and invoices.'},
  {id:'finance',     name:'Loans & Cards',    blurb:'How loans work, EMI planning and card comparisons.'},
  {id:'developer',   name:'Developer',        blurb:'JSON, JWT, Base64, regex, timestamps and more.'},
  {id:'website',     name:'Website Tools',    blurb:'Passwords, barcodes, meta tags and sitemaps.'},
  {id:'qa',          name:'QA & Testing',     blurb:'Test cases, bug reports, test data and SQL.'},
  {id:'career',      name:'Career',           blurb:'Resume builder, salary calculators, typing test and interview prep.'},
  {id:'text',        name:'Text & Social',    blurb:'Case converter, word counter, caption formatter and QR codes.'},
  {id:'media',       name:'Media',            blurb:'Audio trimmer, video to GIF, screen and voice recorders.'},
  {id:'health',      name:'Health & Daily Life', blurb:'Calorie, water, electricity bill and fuel cost calculators.'},
  {id:'converters',  name:'Converters',       blurb:'Number to words, CGPA to percentage and time zones.'},
  {id:'teacher',     name:'Teacher Toolkit',  blurb:'Report cards, ID cards, learning games and daily classroom tools.'},
  {id:'gaming',      name:'Gaming Tools',     blurb:'Sensitivity converter, crosshair generator and more for players.'},
  {id:'islamic',     name:'Islamic',          blurb:'Zakat, prayer, Quran, Hadith and daily duas.'},
  {id:'create',      name:'Create & Learn',   blurb:'Website builder, templates, education and AI tool picks.'}
];

window.AOP_TOOLS = [
  // Calculators
  {n:'Date Calculator', d:'Days between dates, or add and subtract time.', c:'calculators', u:'tools/date-calculator/', k:'days between weekdays add subtract', added:'2026-12-05'},
  {n:'Discount Calculator', d:'Sale price, savings and percent off.', c:'calculators', u:'tools/discount-calculator/', k:'sale percent off coupon', added:'2026-12-05'},
  {n:'Salary Calculator', d:'Convert pay between hourly, monthly and yearly.', c:'calculators', u:'tools/salary-calculator/', k:'wage hourly annual pay', added:'2026-12-05', r:'tools/hra-exemption-gratuity-calculator/'},
  {n:'Income Tax Calculator', d:'Estimate tax from your own brackets.', c:'calculators', u:'tools/income-tax-calculator/', k:'slabs progressive take home', added:'2026-12-05', r:'tools/ctc-to-in-hand-salary-calculator/'},
  {n:'Scientific Calculator', d:'Advanced math, functions and memory.', c:'calculators', u:'calculator.html', k:'math trig log sqrt', pop:1},
  {n:'Percentage Calculator', d:'Percent of, change and difference in one place.', c:'calculators', u:'percentage-calculator.html', k:'percent discount increase', pop:1},
  {n:'Age Calculator', d:'Exact age in years, months and days.', c:'calculators', u:'age-calculator.html', k:'birthday date of birth', pop:1},
  {n:'BMI Calculator', d:'Body mass index with a clear health range.', c:'calculators', u:'bmi-calculator.html', k:'weight height health', r:'tools/tdee-calorie-macro-calculator/'},
  {n:'EMI Calculator', d:'Monthly loan payment, interest and total cost.', c:'calculators', u:'emi-calculator.html', k:'loan interest installment', pop:1},
  {n:'Tip Calculator', d:'Split a bill and add a tip in seconds.', c:'calculators', u:'tip-calculator.html', k:'bill split restaurant'},

  // Business
  {n:'Business Expense Calculator', d:'Monthly, annual and first-year costs with CSV export.', c:'business', u:'tools/business-expense-calculator/', k:'costs budget spending', added:'2026-12-05'},
  {n:'GST Calculator', d:'Add or remove GST and see CGST and SGST.', c:'business', u:'gst-calculator.html', k:'tax vat inclusive exclusive', pop:1},
  {n:'Profit Margin Calculator', d:'Profit, margin and markup from cost and price.', c:'business', u:'profit-margin-calculator.html', k:'gross margin selling price'},
  {n:'Markup Calculator', d:'Find the selling price for a target markup.', c:'business', u:'markup-calculator.html', k:'pricing cost'},
  {n:'Break-even Calculator', d:'Units needed to cover your fixed costs.', c:'business', u:'break-even-calculator.html', k:'fixed costs units'},
  {n:'Invoice Calculator', d:'Line items, tax and totals for an invoice.', c:'business', u:'invoice-calculator.html', k:'billing totals'},
  {n:'Invoice Generator', d:'Create a printable invoice preview.', c:'business', u:'tools/invoice-generator/', k:'bill receipt pdf', r:'tools/number-to-words-converter/'},
  {n:'Business Name Generator', d:'Brainstorm brandable business names.', c:'business', u:'tools/business-name-generator/', added:'2026-12-05', k:'brand startup naming'},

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
  {n:'JSON Formatter', d:'Beautify and minify JSON instantly.', c:'developer', u:'tools/json-formatter/', k:'pretty print beautify', pop:1},
  {n:'JSON Validator', d:'Check JSON syntax and find the error.', c:'developer', u:'tools/json-validator/', k:'lint syntax'},
  {n:'API Response Formatter', d:'Make raw API responses readable.', c:'developer', u:'tools/api-response-formatter/', k:'rest http'},
  {n:'JWT Decoder', d:'Inspect JWT header and payload locally.', c:'developer', u:'tools/jwt-decoder/', k:'token auth bearer', pop:1},
  {n:'HTTP Status Checker', d:'Check a URL\'s HTTP status (browser limits apply).', c:'developer', u:'api-tools.html?tool=http-status-checker', k:'url response code'},
  {n:'Base64 Encoder / Decoder', d:'Encode and decode Base64 text.', c:'developer', u:'tools/base64-encoder-decoder/', k:'encode decode'},
  {n:'Timestamp Converter', d:'Convert Unix timestamps and dates.', c:'developer', u:'tools/timestamp-converter/', k:'epoch unix date', r:'tools/time-zone-converter/'},
  {n:'UUID Generator', d:'Generate random UUIDs.', c:'developer', u:'tools/uuid-generator/', k:'guid identifier'},
  {n:'Regex Tester', d:'Test regular expressions with live matches.', c:'developer', u:'tools/regex-tester/', k:'regular expression pattern'},
  {n:'Color Converter', d:'Convert between HEX, RGB and HSL.', c:'developer', u:'tools/color-converter/', k:'hex rgb hsl css'},
  {n:'HTML Formatter', d:'Clean up and indent HTML.', c:'developer', u:'tools/html-formatter/', k:'beautify markup'},
  {n:'File Converter', d:'Convert common text, data and office files.', c:'developer', u:'file-converter.html', k:'pdf docx xlsx pptx csv'},

  // Website tools
  {n:'Word Counter', d:'Words, characters, reading time and social media limits.', c:'text', u:'tools/word-counter/', k:'count characters text length', added:'2026-12-05', r:'tools/case-converter-text-cleaner/'},
  {n:'QR Code Generator', d:'QR codes for links, Wi-Fi, vCard and UPI payments.', c:'text', u:'tools/qr-code-generator/', added:'2026-12-05', k:'qrcode scan', pop:1, r:'tools/barcode-generator/'},
  {n:'Password Generator', d:'Strong random passwords, made in your browser.', c:'website', u:'tools/password-generator/', k:'secure random', pop:1},
  {n:'Barcode Generator', d:'Generate barcodes for products and labels.', c:'website', u:'tools/barcode-generator/', added:'2026-12-05', k:'ean upc code128', r:'tools/qr-code-generator/'},
  {n:'URL Shortener', d:'Shorten long links.', c:'website', u:'website-tools.html?tool=shortener', k:'link short'},
  {n:'Meta Tag Generator', d:'Generate SEO and social meta tags.', c:'website', u:'tools/meta-tag-generator/', k:'seo open graph'},
  {n:'Favicon Generator', d:'Create a favicon for your site.', c:'website', u:'tools/favicon-generator/', k:'icon'},
  {n:'Sitemap Generator', d:'Build an XML sitemap from your URLs.', c:'website', u:'tools/sitemap-generator/', k:'seo xml'},
  {n:'Robots.txt Generator', d:'Write a robots.txt for crawlers.', c:'website', u:'tools/robots-txt-generator/', k:'seo crawler'},
  {n:'Website Monitor', d:'Check whether a site responds.', c:'website', u:'website-monitor.html', k:'uptime availability'},

  // QA
  {n:'XPath Tester', d:'Evaluate XPath on HTML or XML and see the matches.', c:'qa', u:'tools/xpath-tester/', k:'selector xml html selenium', added:'2026-12-05'},
  {n:'Test Case Generator', d:'Positive, negative and boundary cases from your fields.', c:'qa', u:'tools/test-case-generator/', added:'2026-12-05', k:'testing qa scenario'},
  {n:'Bug Report Generator', d:'Write a clear, reproducible bug report.', c:'qa', u:'testing-tools.html?tool=bug-report-generator', k:'defect jira'},
  {n:'Test Data Generator', d:'Schema-based fake CSV and JSON, with optional seed.', c:'qa', u:'tools/test-data-generator/', added:'2026-12-05', k:'csv sample fake'},
  {n:'SQL Query Builder', d:'Build SELECT, INSERT, UPDATE and DELETE safely.', c:'qa', u:'tools/sql-query-builder/', added:'2026-12-05', k:'database select'},

  // Career
  {n:'ATS Resume Builder', d:'100 free resume templates. PDF and Word download.', c:'career', u:'resume-builder.html', k:'cv curriculum vitae', pop:1, r:'tools/typing-speed-test/'},
  {n:'Resume & Job Match Analyzer', d:'See which job keywords your resume covers.', c:'career', u:'tools/resume-job-match-analyzer/', added:'2026-12-05', k:'ats cv'},
  {n:'CTC to In-Hand Salary Calculator', d:'Monthly take-home from CTC with PF, tax and regime comparison.', c:'career', u:'tools/ctc-to-in-hand-salary-calculator/', k:'ctc in hand salary india pf professional tax old new regime take home', added:'2026-12-11', r:'tools/income-tax-calculator/'},
  {n:'HRA Exemption & Gratuity Calculator', d:'HRA tax exemption and gratuity payout for India.', c:'career', u:'tools/hra-exemption-gratuity-calculator/', k:'hra rent metro gratuity years of service basic da', added:'2026-12-11', r:'tools/salary-calculator/'},
  {n:'Typing Speed Test', d:'WPM and accuracy in 1, 3 or 5 minutes, with SSC exam mode.', c:'career', u:'tools/typing-speed-test/', k:'wpm typing test ssc govt exam accuracy keyboard', added:'2026-12-11', r:'resume-builder.html'},
  {n:'TDEE, Calorie & Macro Calculator', d:'BMR, TDEE, calorie targets and macro grams.', c:'health', u:'tools/tdee-calorie-macro-calculator/', k:'bmr tdee calories protein carbs fat diet weight loss muscle gain', added:'2026-12-11', r:'bmi-calculator.html'},
  {n:'Water Intake & Ideal Weight Calculator', d:'Daily water target and ideal weight (Devine, Robinson).', c:'health', u:'tools/water-intake-ideal-weight-calculator/', k:'hydration litres glasses ideal body weight height', added:'2026-12-11', r:'bmi-calculator.html'},
  {n:'Electricity Bill & Appliance Cost Calculator', d:'Units and rupee cost per appliance for India.', c:'health', u:'tools/electricity-bill-appliance-cost-calculator/', k:'kwh units ac cooler geyser fan power bill watts', added:'2026-12-11', r:'tools/fuel-cost-trip-calculator/'},
  {n:'Fuel Cost & Mileage Trip Calculator', d:'Fuel needed, trip cost and per-person split.', c:'health', u:'tools/fuel-cost-trip-calculator/', k:'petrol diesel km per litre road trip mileage', added:'2026-12-11'},
  {n:'Case Converter & Text Cleaner', d:'Title, UPPER, camelCase, snake_case and text clean-up.', c:'text', u:'tools/case-converter-text-cleaner/', k:'uppercase lowercase title case sentence remove duplicate lines extra spaces html', added:'2026-12-11', r:'tools/url-encoder-decoder/'},
  {n:'Instagram & LinkedIn Formatter', d:'Instagram line breaks and bold or stylish text.', c:'text', u:'tools/instagram-linkedin-text-formatter/', k:'caption spacer bold italic unicode fonts bio linkedin', added:'2026-12-11', r:'tools/qr-code-generator/'},
  {n:'Number to Words Converter', d:'Lakhs and crores, millions and billions, cheque format.', c:'converters', u:'tools/number-to-words-converter/', k:'amount in words cheque rupees lakh crore indian', added:'2026-12-11', r:'tools/invoice-generator/'},
  {n:'CGPA to Percentage Converter', d:'CBSE, VTU, Mumbai University, Anna, SPPU and custom.', c:'converters', u:'tools/cgpa-to-percentage-converter/', k:'gpa marks grade college university percentage', added:'2026-12-11', r:'resume-builder.html'},
  {n:'Time Zone Converter', d:'IST to EST, PST, UTC and Dubai with a meeting slider.', c:'converters', u:'tools/time-zone-converter/', k:'ist est pst gmt utc dubai gst meeting planner clock', added:'2026-12-11', r:'tools/timestamp-converter/'},
  {n:'Audio Trimmer & Ringtone Cutter', d:'Cut MP3 or WAV audio with a waveform and save the clip.', c:'media', u:'tools/audio-trimmer-ringtone-cutter/', k:'mp3 wav ringtone cut trim audio clip waveform fade', added:'2026-12-11', r:'tools/voice-recorder-mic-tester/'},
  {n:'Video to GIF & Frame Extractor', d:'Make a GIF from a video clip or save any frame as PNG.', c:'media', u:'tools/video-to-gif-frame-extractor/', k:'mp4 webm gif convert screenshot frame png', added:'2026-12-11', r:'tools/screen-webcam-recorder/'},
  {n:'Screen & Webcam Recorder', d:'Record your screen or webcam with microphone in the browser.', c:'media', u:'tools/screen-webcam-recorder/', k:'screen record capture video webcam mic tutorial', added:'2026-12-11', r:'tools/video-to-gif-frame-extractor/'},
  {n:'Voice Recorder & Mic Tester', d:'Test your microphone and record your voice.', c:'media', u:'tools/voice-recorder-mic-tester/', k:'microphone test audio record voice level meter', added:'2026-12-11'},
  {n:'Mock Interview', d:'Practice answering interview questions.', c:'career', u:'career-tools.html?tool=mock-interview', k:'interview prep'},
  {n:'QA Interview Questions', d:'Generate QA interview questions.', c:'career', u:'career-tools.html?tool=qa-interview-question-generator', k:'testing interview'},

  // Islamic
  {n:'Zakat Calculator', d:'Estimate your zakat.', c:'islamic', u:'tools/zakat-calculator/', k:'charity nisab'},
  {n:'Prayer Times Helper', d:'Prayer time helper.', c:'islamic', u:'islamic-tools.html?tool=prayer', k:'salah namaz'},
  {n:'Qibla Helper', d:'Find the direction of the Qibla.', c:'islamic', u:'islamic-tools.html?tool=qibla', k:'direction mecca'},
  {n:'Hijri Date Converter', d:'Convert a Gregorian date to the Hijri date.', c:'islamic', u:'tools/hijri-date-converter/', k:'calendar islamic date'},
  {n:'Ramadan Countdown', d:'Days until Ramadan.', c:'islamic', u:'islamic-tools.html?tool=ramadan', k:'fasting'},
  {n:'Tasbeeh Counter', d:'A simple digital tasbeeh.', c:'islamic', u:'tools/tasbeeh-counter/', k:'dhikr counter'},
  {n:'Daily Dua', d:'A dua for everyday moments.', c:'islamic', u:'islamic-tools.html?tool=dua', k:'supplication'},
  {n:'Quran Resources', d:'Read and explore the Quran.', c:'islamic', u:'islamic-tools.html?tool=quran', k:'quran recitation'},
  {n:'Hadith Resources', d:'Explore Hadith collections.', c:'islamic', u:'islamic-tools.html?tool=hadith', k:'sunnah'},
  {n:'Islamic Quiz', d:'Test your Islamic knowledge.', c:'islamic', u:'islamic-tools.html?tool=quiz', k:'trivia'},

  // Teacher Toolkit
  {n:'Report Card Maker', d:'Report cards for the whole class from one spreadsheet.', c:'teacher', u:'tools/report-card-maker/', k:'marks school student progress pdf', added:'2026-12-05', pop:1},
  {n:'Student ID Card Maker', d:'ID cards with photos and QR codes for the whole class.', c:'teacher', u:'tools/student-id-card-maker/', k:'id card badge photo student school print', added:'2026-12-05', pop:1},
  {n:'Learning Games', d:'500 free games for Class 1 to 10. Play now, no login.', c:'teacher', u:'tools/learning-games/', k:'games quiz kids students class maths english science icse play', added:'2026-12-05', pop:1},
  {n:'Attendance Register', d:'Daily attendance with monthly totals and percentages.', c:'teacher', u:'tools/attendance-register/', k:'attendance present absent register monthly class', added:'2026-12-05'},
  {n:'Marks and Grade Calculator', d:'Totals, percentage, grade, result and rank for the class.', c:'teacher', u:'tools/marks-grade-calculator/', k:'marks grade percentage rank pass fail result', added:'2026-12-05'},
  {n:'Timetable Maker', d:'Class or teacher timetable with breaks, ready to print.', c:'teacher', u:'tools/timetable-maker/', k:'timetable schedule periods class routine', added:'2026-12-05'},
  {n:'Seating Chart Maker', d:'Classroom seating plans with shuffle and locked seats.', c:'teacher', u:'tools/seating-chart-maker/', k:'seating plan bench classroom shuffle', added:'2026-12-05'},
  {n:'Random Student Picker', d:'Pick students fairly or split the class into teams.', c:'teacher', u:'tools/random-student-picker/', k:'random picker teams groups names wheel', added:'2026-12-05'},
  {n:'Classroom Timer', d:'Big countdown timer and stopwatch for class activities.', c:'teacher', u:'tools/classroom-timer/', k:'timer countdown stopwatch alarm class activity', added:'2026-12-05'},
  {n:'Certificate Maker', d:'Certificates for the whole class with your logo.', c:'teacher', u:'tools/certificate-maker/', k:'certificate award achievement merit participation pdf', added:'2026-12-05'},
  {n:'Fee Receipt Maker', d:'School fee receipts with amount in words.', c:'teacher', u:'tools/fee-receipt-maker/', k:'fee receipt school payment invoice', added:'2026-12-05'},
  {n:'Rubric Maker', d:'Grading rubrics with scoring and totals.', c:'teacher', u:'tools/rubric-maker/', k:'rubric grading criteria assessment marking', added:'2026-12-05'},
  {n:'Word Search and Crossword Maker', d:'Printable word search and crossword puzzles with answer keys.', c:'teacher', u:'tools/word-search-maker/', k:'word search crossword puzzle vocabulary spelling', added:'2026-12-05'},
  {n:'Student Progress Tracker', d:'Track marks across tests and spot who needs help.', c:'teacher', u:'tools/student-progress-tracker/', k:'progress tracker marks tests improvement student', added:'2026-12-05'},
  {n:'Lesson Plan Template', d:'Lesson plans to print or download as a Word file.', c:'teacher', u:'tools/lesson-plan-template/', k:'lesson plan template teacher objectives docx', added:'2026-12-05'},
  {n:'Parent Message Templates', d:'Ready messages for parents in English and Hindi.', c:'teacher', u:'tools/parent-message-templates/', k:'parent message whatsapp sms template notice', added:'2026-12-05'},
  {n:'Worksheet and Quiz Maker', d:'Worksheets with an answer key from your own questions.', c:'teacher', u:'tools/worksheet-quiz-maker/', k:'worksheet quiz question paper test mcq answer key', added:'2026-12-05'},

  // Gaming
  {n:'FPS Sensitivity Converter', d:'Convert sensitivity between Valorant, CS2, Apex, Fortnite and more. Shows eDPI and cm/360.', c:'gaming', u:'gaming/sensitivity-converter/', k:'edpi dpi mouse aim valorant cs2 apex fortnite warzone marvel rivals sens', added:'2026-12-11', pop:1},
  {n:'Valorant & CS2 Crosshair Generator', d:'Design a crosshair with a live preview and copy the settings.', c:'gaming', u:'gaming/crosshair-generator/', k:'crosshair valorant cs2 console commands reticle aim', added:'2026-12-11', pop:1},

  {n:'CPS Test (Click Speed Test)', d:'Clicks per second in 1, 5, 10 or 60 second tests.', c:'gaming', u:'gaming/cps-test/', k:'cps click speed clicks per second jitter test', added:'2026-12-11', pop:1},
  {n:'Reaction Time Test', d:'Click when it turns green. Five rounds, average in milliseconds.', c:'gaming', u:'gaming/reaction-time-test/', k:'reaction time reflex speed ms test', added:'2026-12-11', pop:1},
  {n:'Mouse Polling Rate & Double-Click Tester', d:'Estimate polling rate in Hz and detect accidental double-clicks.', c:'gaming', u:'gaming/mouse-tester/', k:'mouse polling rate hz double click test hardware', added:'2026-12-11'},
  {n:'Keyboard Ghosting & Rollover Test', d:'See every key you press and the most keys that register at once.', c:'gaming', u:'gaming/keyboard-test/', k:'keyboard test ghosting rollover key tester nkro', added:'2026-12-11'},

  {n:'BGMI & Free Fire Sensitivity Generator', d:'Starting camera, ADS and gyroscope values for your phone and play style.', c:'gaming', u:'gaming/bgmi-freefire-sensitivity/', k:'bgmi free fire sensitivity gyroscope gyro settings mobile pubg battlegrounds', added:'2026-12-11', pop:1},
  {n:'Stylish Gaming Name Generator', d:'25+ fancy nicknames and clan tags with character count and one-click copy.', c:'gaming', u:'gaming/gaming-name-generator/', k:'gaming name nickname generator clan tag stylish font unicode bgmi free fire discord', added:'2026-12-11', pop:1},
  {n:'Browser Aim Trainer', d:'Gridshot and Tracking modes with accuracy, score and a saved high score.', c:'gaming', u:'gaming/aim-trainer/', k:'aim trainer gridshot tracking flick practice mouse', added:'2026-12-11'},
  {n:'Chess', d:'Play four bots, Amateur to Master, or two players on one screen.', c:'gaming', u:'gaming/chess/', k:'chess game online play computer two player board', added:'2026-12-27'},
  {n:'Tier List Maker', d:'Drag and drop your own images or text into S to F rows and export a PNG.', c:'gaming', u:'gaming/tier-list-maker/', k:'tier list maker ranking drag drop png export', added:'2026-12-11'},

  {n:'Classic Snake', d:'Snake with Slow, Normal and Fast speeds and a wrap-around mode.', c:'gaming', u:'gaming/snake/', k:'snake game play online free classic arcade', added:'2026-12-12', pop:1},
  {n:'2048', d:'Slide and merge tiles to reach 2048. Smooth animations and one-step undo.', c:'gaming', u:'gaming/2048/', k:'2048 game puzzle tiles merge numbers play', added:'2026-12-12', pop:1},
  {n:'Endless Runner', d:'Jump and duck through an endless run that speeds up and turns to night.', c:'gaming', u:'gaming/endless-runner/', k:'endless runner game jump duck dino arcade play', added:'2026-12-12'},

  {n:'Block Stacker', d:'Falling-blocks puzzle with ghost piece, hold, next piece and combos.', c:'gaming', u:'gaming/block-stacker/', k:'block stacker tetris falling blocks puzzle game play', added:'2026-12-12', pop:1},
  {n:'Brick Breaker', d:'Paddle and ball arcade with power-ups and five levels.', c:'gaming', u:'gaming/brick-breaker/', k:'brick breaker breakout arkanoid paddle ball game play', added:'2026-12-12'},

  {n:'Retro Pixel Platformer', d:'Run, jump, collect coins and stomp enemies across four pixel levels.', c:'gaming', u:'gaming/pixel-platformer/', k:'pixel platformer mario style jump run coins retro game play', added:'2026-12-12', pop:1},
  {n:'Run & Gun Arcade Shooter', d:'Side-scrolling shooter with waves, crates, power-ups and a boss each stage.', c:'gaming', u:'gaming/run-and-gun/', k:'run and gun shooter contra style arcade side scrolling game play', added:'2026-12-12', pop:1},

  // Create & Learn
  {n:'Website Builder', d:'Start a site from a ready-made template.', c:'create', u:'website-builder.html', k:'template html', added:'2026-09-27'},
  {n:'Website Templates', d:'Free multi-page templates to download.', c:'create', u:'templates.html', k:'download zip', added:'2026-09-27'},
  {n:'Education Hub', d:'Learning resources and study help.', c:'create', u:'education.html', k:'study learn', added:'2026-09-28'},
  {n:'AI Tools Guide', d:'Honest picks of AI tools for work and content.', c:'create', u:'ai-tools-advice.html', k:'chatgpt claude canva writing'},
  {n:'Videos', d:'Watch the latest videos.', c:'create', u:'videos.html', k:'youtube'}
];

/* Site-wide configuration. Leave blank until real values exist. */
window.AOP_CONFIG = {
  adsenseClient: '',  // intentionally empty: Google's snippet is placed directly in each page <head>; consent for EU/UK/CH is handled by Google's own Privacy & messaging. (Non-empty would load the old consent-gated loader, ads.js.)
  adSlots: {},            // ad unit IDs from AdSense, e.g. {middle:'1234567890', incontent:'...', bottom:'...'}
  newsletterAction: '',   // POST endpoint of your email provider; section stays hidden while empty
  youtube: 'https://www.youtube.com/@NoorHadithUrdu?sub_confirmation=1'
};
