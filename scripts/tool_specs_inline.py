# Dedicated landing pages for tools implemented in site.js. They render inline via #tool-host.
from tool_specs import SPECS

def add(slug, key, cat, name, title, desc, lede, about, faq, h1=None):
    SPECS.append(dict(
        slug=slug, cat=cat, name=name, title=title, h1=h1 or name, desc=desc, lede=lede, inline=True,
        ui='<div id="tool-host"><noscript><p>This tool needs JavaScript.</p></noscript></div>',
        js="window.addEventListener('DOMContentLoaded',function(){openTool('%s')});" % key,
        about=about, faq=faq))

add('password-generator','password','website','Password Generator','Password Generator: Strong Random Passwords',
    'Generate strong random passwords from 8 to 128 characters. Created in your browser with secure randomness and never sent anywhere.',
    'Create a strong random password of any length and copy it in one click.',
    '<p>Choose a length from 8 to 128 characters and press Generate. Passwords are built from upper and lower case letters, digits and symbols, using your browser’s cryptographically secure random number generator. Characters that are easy to confuse, such as O and 0 or l and 1, are left out so a password is easier to read if you ever need to type it.</p><p>Nothing is sent to a server or stored. For important accounts, use at least 16 characters and keep each password in a password manager rather than reusing it.</p>',
    [('Is the password stored or sent anywhere?','No. It is generated in your browser and disappears when you leave the page.'),
     ('How long should a password be?','Sixteen characters or more is a good baseline for accounts that matter. Longer is stronger, and a password manager removes the need to remember it.'),
     ('Why are some characters missing?','Look-alike characters (O, 0, I, l, 1) are removed to avoid typing mistakes. It slightly reduces the character set but not meaningfully at normal lengths.')])

add('uuid-generator','uuid','developer','UUID Generator','UUID Generator: Random UUID v4 Online',
    'Generate random version 4 UUIDs (GUIDs) instantly and copy them. Works in your browser using secure randomness.',
    'Generate a random UUID v4 and copy it with one click.',
    '<p>A UUID is a 128-bit identifier written as 32 hex digits in five groups, such as <code>3f2b8c1e-5d4a-4e7b-9c1a-2b6d8f0a1c3e</code>. Version 4 UUIDs are generated from random numbers, so the chance of two matching is negligible for everyday use.</p><p>Each press of Generate creates a new value using your browser’s secure random generator. Use them as database keys, request IDs, test fixtures or file names.</p>',
    [('Are UUIDs and GUIDs the same?','Yes. GUID is the name Microsoft uses for the same 128-bit identifier format.'),
     ('Can two generated UUIDs collide?','In practice no. With 122 random bits, you would need to generate billions per second for years to see a likely collision.'),
     ('Are UUIDs secret?','No. They are unique, not unguessable by design. Do not use a UUID alone as a security token.')])

add('json-formatter','jsonfmt','developer','JSON Formatter','JSON Formatter: Beautify and Minify JSON',
    'Format JSON with clean indentation or minify it to one line. Paste, click and copy. Runs in your browser; your data is never uploaded.',
    'Paste JSON to pretty-print it with indentation, or minify it into a single line.',
    '<p>Paste JSON into the box and choose Format to indent it with two spaces, or Minify to strip all extra whitespace. If the JSON is not valid, the tool shows the parser’s error message so you can find the problem.</p><p>Formatting happens entirely in your browser, which makes it safe for API responses and config files that you would not want to paste into an unknown website.</p>',
    [('Is my JSON uploaded?','No. It is parsed and printed locally in your browser.'),
     ('Why does it say my JSON is invalid?','Common causes are trailing commas, single quotes instead of double quotes, unquoted keys and comments. JSON is stricter than JavaScript object syntax.'),
     ('What is the difference between format and minify?','Format adds line breaks and indentation for reading. Minify removes them to make the text as short as possible for sending or storing.')])

add('json-validator','jsonvalid','developer','JSON Validator','JSON Validator: Check JSON Syntax Online',
    'Check whether JSON is valid and see the exact parser error if it is not. Fast, private and runs in your browser.',
    'Paste JSON to check it is valid, and see the exact error if it is not.',
    '<p>Paste your JSON and press Validate. A valid document shows a tick. An invalid one shows the message from the JSON parser, which usually names the unexpected character and its position, so you can jump straight to the mistake.</p><p>Validation here means syntax only. It confirms that the text is well-formed JSON, not that it matches a particular schema.</p>',
    [('Does it validate against a schema?','No. It checks syntax only. A document can be valid JSON and still be wrong for your API.'),
     ('Where is my data processed?','Only in your browser. Nothing is sent to a server.'),
     ('Why are comments not allowed?','The JSON standard has no comment syntax. Remove comments, or use a format such as JSONC or YAML if you need them.')])

add('base64-encoder-decoder','base64','developer','Base64 Encoder / Decoder','Base64 Encoder and Decoder Online',
    'Encode text to Base64 or decode Base64 back to text, with full Unicode support. Runs entirely in your browser.',
    'Encode text to Base64 or decode a Base64 string back to readable text.',
    '<p>Base64 represents binary data using 64 printable characters, which makes it safe to embed in JSON, URLs and email. Paste text and choose Encode to get its Base64 form, or paste Base64 and choose Decode to read it.</p><p>Text is converted using UTF-8 first, so accented letters, emoji and non-Latin scripts round-trip correctly. Base64 is an encoding, not encryption: anyone can decode it.</p>',
    [('Is Base64 a form of encryption?','No. It only changes how data is written. Never use it to hide secrets.'),
     ('Why does decoding say invalid?','The input contains characters outside the Base64 alphabet, is missing padding, or decodes to bytes that are not valid text.'),
     ('Does it support Unicode?','Yes. Text is encoded as UTF-8 before Base64, so non-English characters work.')])

add('timestamp-converter','timestamp','developer','Timestamp Converter','Unix Timestamp Converter: Epoch to Date',
    'Convert a Unix timestamp in seconds to a readable date, or get the current timestamp. Runs in your browser.',
    'Turn a Unix timestamp into a readable date, or grab the current timestamp.',
    '<p>A Unix timestamp counts the seconds since 1 January 1970 UTC. Enter a value in seconds and choose Timestamp to Date to see it as a full date and time in your local time zone. Choose Now to Timestamp to fill in the current time.</p><p>If your number has 13 digits it is in milliseconds. Divide it by 1000 before converting.</p>',
    [('Seconds or milliseconds?','This tool expects seconds (10 digits for current dates). JavaScript and many APIs use milliseconds (13 digits), so divide those by 1000.'),
     ('Which time zone is shown?','Your browser’s local time zone. The timestamp itself is always UTC based.'),
     ('What happens at 2038?','Systems that store seconds in a signed 32-bit integer overflow in January 2038. This tool uses 64-bit numbers and is not affected.')])

add('color-converter','color','developer','Color Converter','Color Converter: HEX to RGB and HSL',
    'Convert a six-digit HEX color to RGB and HSL values for CSS. Fast and runs in your browser.',
    'Convert a HEX color code to its RGB and HSL values.',
    '<p>Enter a six-digit HEX color, with or without the leading #, and press Convert. You get the matching <code>rgb()</code> values and the HSL (hue, saturation, lightness) form, both of which can be pasted straight into CSS.</p><p>Only six-digit HEX is supported. Expand three-digit shorthand first, for example #1af becomes #11aaff.</p>',
    [('Does it accept three-digit HEX codes?','Not directly. Expand each digit by repeating it: #1af is the same as #11aaff.'),
     ('What is HSL useful for?','HSL makes it easy to build lighter or darker shades by changing only the lightness value.'),
     ('Is alpha transparency supported?','No. This tool handles opaque colors only.')])

add('html-formatter','htmlfmt','developer','HTML Formatter','HTML Formatter: Indent and Clean HTML',
    'Indent minified or messy HTML so it is readable. Simple, fast and runs in your browser.',
    'Paste messy or minified HTML and get it back neatly indented.',
    '<p>Paste your HTML and press Format. The tool puts each tag on its own line and indents child elements, so the structure of the page is easy to see.</p><p>It is a lightweight formatter. It handles ordinary markup well, but it does not understand every edge case, such as whitespace-sensitive <code>pre</code> blocks or inline scripts. Check the result before using it in production.</p>',
    [('Will it change how my page renders?','It only adds line breaks and indentation. Whitespace between inline elements can matter in rare cases, so review the output.'),
     ('Does it fix invalid HTML?','No. It reformats what you give it and does not repair missing or mismatched tags.'),
     ('Is my code uploaded?','No. Formatting runs in your browser.')])

add('meta-tag-generator','meta','website','Meta Tag Generator','Meta Tag Generator: Title, Description, Canonical',
    'Generate the title, meta description and canonical link tags for a web page. Copy and paste into your HTML head.',
    'Fill in a title, description and canonical URL to get the HTML tags for your page head.',
    '<p>Enter the page title, a short description and the canonical URL, then press Generate. You get a <code>title</code> tag, a <code>meta name="description"</code> tag and a <code>link rel="canonical"</code> tag, with special characters escaped.</p><p>Aim for titles under about 60 characters and descriptions under about 155 so search results do not cut them off. Each page should have its own title and description.</p>',
    [('How long should a title and description be?','Roughly 60 characters for the title and 150 to 160 for the description, so they display fully in search results.'),
     ('What is a canonical URL?','It tells search engines which address is the main version of a page when similar content is reachable at several URLs.'),
     ('Does it create Open Graph tags?','No. It generates the title, description and canonical tags only.')])

add('robots-txt-generator','robots','website','Robots.txt Generator','Robots.txt Generator: Create a robots.txt File',
    'Create a robots.txt file with a user-agent rule, a disallowed path and a sitemap link, and download it. Runs in your browser.',
    'Create a simple robots.txt file and download it.',
    '<p>Set the user-agent (use <code>*</code> for all crawlers), the path you want to block and your sitemap URL. The tool writes the file and downloads it as <code>robots.txt</code>, ready to upload to the root of your site.</p><p>Leave the disallow path empty to allow everything. Remember that robots.txt is a request to well-behaved crawlers, not a security measure, so never rely on it to hide private pages.</p>',
    [('Where does robots.txt go?','At the root of your domain, for example https://example.com/robots.txt.'),
     ('Does robots.txt keep pages private?','No. It only asks crawlers not to fetch pages. Use authentication to protect private content.'),
     ('Can I add several rules?','This generator writes one rule. Add more lines by hand in the downloaded file if you need them.')])

add('sitemap-generator','sitemap','website','Sitemap Generator','Sitemap Generator: Build sitemap.xml From URLs',
    'Paste a list of URLs and generate a valid sitemap.xml file to download. Runs in your browser.',
    'Paste your page URLs, one per line, and get a sitemap.xml file.',
    '<p>Enter one full URL per line and press Generate. The tool builds a standard XML sitemap using the sitemaps.org format and downloads it as <code>sitemap.xml</code>. Upload it to your site root and submit it in Google Search Console.</p><p>It lists URLs only. It does not crawl your site, so include every page you want indexed.</p>',
    [('Does it crawl my website?','No. It only turns the list you paste into a sitemap file.'),
     ('Where do I upload the file?','To the root of your site, then reference it in robots.txt and submit it in Search Console.'),
     ('Is there a limit on URLs?','A single sitemap can hold up to 50,000 URLs. Split larger sites into several files.')])

add('favicon-generator','favicon','website','Favicon Generator','Favicon Generator: Create an SVG Favicon',
    'Create a simple SVG favicon from one to three initials and download it. Runs in your browser.',
    'Type up to three initials to create a clean SVG favicon you can download.',
    '<p>Enter one to three letters and press Create. You get a rounded blue square with your initials in white, previewed on the page and available as <code>favicon.svg</code>.</p><p>Link it from your page with <code>&lt;link rel="icon" type="image/svg+xml" href="/favicon.svg"&gt;</code>. SVG favicons are supported by modern browsers; add a PNG as well if you need older ones.</p>',
    [('Which browsers support SVG favicons?','All current major browsers. Add a PNG or ICO fallback if you need very old browsers.'),
     ('Can I change the colors?','Not in the tool. Open the downloaded SVG in a text editor and change the fill values.'),
     ('Is the file uploaded?','No. It is generated in your browser.')])

add('regex-tester','regex-tester','developer','Regex Tester','Regex Tester: Test JavaScript Regular Expressions',
    'Test a JavaScript regular expression against sample text and see every match. Runs in your browser.',
    'Enter a regular expression and some text to see exactly what matches.',
    '<p>Type a pattern, optional flags such as <code>i</code> for case-insensitive, and the text to test. Press Test to list every match. The tool uses your browser’s JavaScript regex engine, so results match what <code>RegExp</code> does in JavaScript and Node.</p><p>Syntax errors are reported with the engine’s message. Other languages such as Python, PCRE and Java differ in some features, so check lookbehind and named group syntax if you move a pattern.</p>',
    [('Which regex flavor is used?','JavaScript (ECMAScript). Patterns for other languages may behave differently.'),
     ('Why do I only see whole matches?','The output lists the full text of each match. Capture groups are not shown separately.'),
     ('Do I need the g and m flags?','Matches are always listed globally, so g is not needed. The m flag is pre-filled so ^ and $ match at the start and end of each line; clear it to match the whole text only.')])

add('jwt-decoder','jwt-decoder','developer','JWT Decoder','JWT Decoder: Read JSON Web Token Header and Payload',
    'Decode a JWT to read its header and payload as JSON. Decoding happens in your browser and the signature is not verified.',
    'Paste a JSON Web Token to read its header and payload.',
    '<p>A JWT has three Base64URL parts separated by dots: header, payload and signature. Paste the token and press Decode to see the header and payload as formatted JSON, including claims such as <code>exp</code>, <code>iat</code> and <code>sub</code>.</p><p>Decoding does not prove a token is genuine. This tool does not check the signature, so never trust a token’s contents just because it decodes. Tokens are processed in your browser only.</p>',
    [('Does it verify the signature?','No. It only decodes. Verification needs the secret or public key and should happen on your server.'),
     ('Is it safe to paste a real token?','It never leaves your browser, but tokens grant access, so prefer test or expired tokens when you can.'),
     ('What are exp and iat?','exp is the expiry time and iat is when the token was issued, both as Unix timestamps in seconds.')])

add('api-response-formatter','api-response-formatter','developer','API Response Formatter','API Response Formatter: Pretty-Print JSON Responses',
    'Paste a raw JSON API response and get it pretty-printed for reading. Runs in your browser.',
    'Paste a raw API response to read it with clean indentation.',
    '<p>Copy a response from your network inspector, cURL or Postman, paste it in and press Format. Valid JSON is shown indented with two spaces. If the text is not valid JSON, the tool shows it back unchanged so you do not lose it.</p><p>Everything happens in your browser, so authentication tokens and customer data inside a response are not uploaded.</p>',
    [('What if the response is not JSON?','The tool says it is not valid JSON and shows the raw text.'),
     ('Is this different from the JSON Formatter?','It does the same job with wording aimed at API responses. Use the JSON Formatter if you also want to minify.'),
     ('Is the response uploaded?','No. It is formatted locally.')])

add('invoice-generator','invoice','business','Invoice Generator','Invoice Generator: Quick Invoice with GST',
    'Create a simple one-line invoice with quantity, unit price and GST, preview it and print or save it as PDF. Runs in your browser.',
    'Fill in a few details to preview an invoice and print it or save it as a PDF.',
    '<p>Enter your business name, the customer, one item, quantity, unit price in rupees and the GST percentage. Press Preview to see the subtotal, GST and total, then use Print / Save PDF to produce a copy from your browser’s print dialog.</p><p>This is a quick single-item invoice, not accounting software. It does not store anything, number invoices or handle several items, so keep your own records for tax purposes.</p>',
    [('Can I add more than one item?','Not in this version. It creates a single-line invoice.'),
     ('Is the data saved?','No. Close the page and it is gone, so save the PDF if you need it.'),
     ('Can I use another currency?','Amounts are labelled in rupees. For another currency, use the tool for the numbers and edit the symbol in your saved copy.')])

add('zakat-calculator','zakat','islamic','Zakat Calculator','Zakat Calculator: Estimate 2.5% Zakat',
    'Estimate zakat at 2.5% on cash, gold and silver, business assets and eligible debts. A simple guide; consult a scholar for your case.',
    'Add your cash, assets and eligible debts to estimate zakat at 2.5%.',
    '<p>Enter the value of your cash and bank balances, gold, silver and other eligible assets, and business or investment assets, then subtract eligible short-term debts. The tool shows the zakatable amount and 2.5% of it.</p><p>This is a simple estimate. It does not check the nisab threshold, which depends on current gold or silver prices, and scholars differ on how some assets and debts are treated. Please confirm your own situation with a qualified scholar.</p>',
    [('Does it check the nisab?','No. Check that your wealth has been above the nisab for a lunar year before paying.'),
     ('Which currency does it use?','The fields are labelled in rupees, but the 2.5% calculation works for any currency.'),
     ('Is my financial information stored?','No. The numbers stay in your browser.')])

add('tasbeeh-counter','tasbeeh','islamic','Tasbeeh Counter','Tasbeeh Counter: Digital Dhikr Counter',
    'A simple digital tasbeeh counter with a target, add, subtract and reset. Works on phone and desktop.',
    'Count your dhikr with a large counter, a target and a reset button.',
    '<p>Tap +1 each time you recite, −1 to correct a mistake, and Reset to start again. Set a target, such as 33, and the counter tells you when you have reached it.</p><p>The count lives on the page only, so it resets if you refresh or close the tab.</p>',
    [('Does it remember my count?','No. The count is not saved, so keep the tab open until you finish.'),
     ('Can I change the target?','Yes. Type any number in the Target box.'),
     ('Does it work on my phone?','Yes. The buttons are large and the page is built for mobile screens.')])

add('hijri-date-converter','hijri','islamic','Hijri Date Converter','Hijri Date Converter: Gregorian to Islamic Date',
    'Convert a Gregorian date to the Hijri (Islamic) date using the Umm al-Qura calendar built into your browser.',
    'Pick a Gregorian date to see the matching Hijri date.',
    '<p>Choose a date and press Convert. The result shows the Gregorian date and the Hijri date according to the Umm al-Qura calendar, which your browser provides.</p><p>Umm al-Qura is a calculated calendar. The start of a month for religious purposes, such as Ramadan and Eid, depends on moon sighting and your local authority, so it can differ by a day.</p>',
    [('Why can the date differ from my local announcement?','Umm al-Qura is calculated in advance. Many communities start months by local moon sighting, which can differ by a day.'),
     ('Can I convert from Hijri to Gregorian?','Not yet. This tool converts Gregorian dates to Hijri.'),
     ('Does it work in every browser?','It needs a browser that supports the Islamic calendars in Intl, which all current major browsers do.')])
