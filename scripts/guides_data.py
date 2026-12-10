# Original long-form guides. Each entry becomes /guides/<slug>/index.html via scripts/build_guides.py.
# Keep these accurate and practical. No invented statistics, no fake testimonials.

GUIDES = []

def g(slug, title, desc, cat, tools, body):
    GUIDES.append(dict(slug=slug, title=title, desc=desc, cat=cat, tools=tools, body=body))

g('how-emi-is-calculated',
  'How EMI Is Calculated: The Formula, a Worked Example and Ways to Pay Less Interest',
  'Understand how a loan EMI is worked out, why the first instalments are mostly interest, and what you can do to lower the total you repay.',
  'Money',
  [('EMI Calculator', '/emi-calculator.html'), ('Home Loan', '/home-loan.html'), ('Personal Loan', '/personal-loan.html')],
  '''
<p>When you take a loan, the lender usually asks you to repay it in equal monthly instalments, called EMIs (Equated Monthly Instalments). The amount looks simple on the sanction letter, but it hides a lot of arithmetic. Knowing how it is calculated helps you compare offers, decide on a tenure, and see exactly what a loan will cost you.</p>

<h2>What goes into an EMI</h2>
<p>Three numbers decide your EMI:</p>
<ul>
<li><strong>Principal (P):</strong> the amount you borrow.</li>
<li><strong>Interest rate (r):</strong> the yearly rate, converted to a monthly rate by dividing by 12 and by 100. A 10 percent yearly rate becomes 0.10 / 12 = 0.008333 per month.</li>
<li><strong>Tenure (n):</strong> the number of monthly payments. A 5-year loan has n = 60.</li>
</ul>

<h2>The EMI formula</h2>
<p>Most banks in India calculate EMIs on a reducing balance, which means interest is charged only on the part of the loan you still owe. The formula is:</p>
<p><strong>EMI = P x r x (1 + r)<sup>n</sup> / ((1 + r)<sup>n</sup> &minus; 1)</strong></p>
<p>You do not need to do this by hand, because the <a href="/emi-calculator.html">EMI Calculator</a> applies it instantly, but walking through one example makes the idea clear.</p>

<h2>A worked example</h2>
<p>Suppose you borrow 5,00,000 at 10 percent a year for 5 years.</p>
<ul>
<li>P = 5,00,000</li>
<li>r = 0.10 / 12 = 0.008333</li>
<li>n = 5 x 12 = 60</li>
</ul>
<p>Putting these into the formula gives an EMI of about 10,624 a month. Over 60 months you repay about 6,37,400 in total, which means roughly 1,37,400 of that is interest.</p>

<h2>Why the early instalments are mostly interest</h2>
<p>Every EMI is the same amount, but its two parts change over time. In the first month, interest is charged on the full 5,00,000, which is about 4,167. The rest of the EMI, about 6,457, reduces the principal. Next month the interest is calculated on the smaller balance, so a little more of the EMI goes to principal. By the last instalments, almost the whole EMI is principal.</p>
<p>This is why paying a loan off early saves so much. Money you prepay in the first years removes principal that would otherwise keep attracting interest for a long time.</p>

<h2>Flat rate versus reducing balance</h2>
<p>Some lenders, especially for small consumer loans, quote a flat rate. A flat rate charges interest on the original principal for the whole tenure, even though you keep repaying it. A 10 percent flat rate is much more expensive than a 10 percent reducing-balance rate. For the example above, a flat rate would charge 50,000 of interest every year, or 2,50,000 over five years, against about 1,37,400 on a reducing balance. Always ask which method the quoted rate uses, and compare loans using the effective yearly rate.</p>

<h2>How tenure changes what you pay</h2>
<p>A longer tenure lowers each EMI but raises the total interest. A shorter tenure does the opposite. Use the calculator to try the same loan over different tenures and look at both numbers: the monthly EMI that must fit your budget, and the total interest you can accept. A common approach is to pick the shortest tenure whose EMI you can pay comfortably, with room left for emergencies.</p>

<h2>Ways to reduce the interest you pay</h2>
<ul>
<li><strong>Make a larger down payment</strong> so you borrow less.</li>
<li><strong>Compare rates</strong> from several lenders. Even a small difference in rate adds up over many years.</li>
<li><strong>Prepay when you can.</strong> Part-prepayments reduce the principal, and you can usually choose to shorten the tenure or lower the EMI. Check whether your loan carries a prepayment charge.</li>
<li><strong>Avoid unnecessary add-ons</strong> such as bundled insurance you do not need.</li>
<li><strong>Read the fee schedule.</strong> Processing fees, late-payment charges and other costs are not part of the EMI formula but do raise what you actually pay.</li>
</ul>

<h2>What the calculator does not include</h2>
<p>The EMI formula covers interest and principal only. It leaves out processing fees, insurance premiums, GST on fees and any change in a floating interest rate. If your rate floats with a benchmark, your EMI or tenure may change over time. Treat the calculator as an accurate estimate for planning, and use the lender's official repayment schedule before you sign.</p>

<h2>Key points to remember</h2>
<ul>
<li>EMI depends on principal, interest rate and tenure.</li>
<li>Reducing-balance interest is charged only on what you still owe.</li>
<li>Early EMIs are mostly interest, so early prepayment saves the most.</li>
<li>Compare loans on the effective rate and total cost, not just the EMI.</li>
</ul>
<p>This guide is general information, not financial advice. For a major borrowing decision, talk to your lender or a qualified adviser.</p>
''')

g('gst-explained-for-small-businesses',
  'GST Explained for Small Businesses: CGST, SGST, IGST and How to Calculate It',
  'A plain-English guide to how GST works on an invoice, the difference between CGST, SGST and IGST, and how to add or remove GST from a price.',
  'Business',
  [('GST Calculator', '/gst-calculator.html'), ('Invoice Generator', '/tools/invoice-generator/'), ('Invoice Calculator', '/invoice-calculator.html')],
  '''
<p>Goods and Services Tax (GST) is the indirect tax charged on most goods and services in India. If you run a shop, offer a service or sell online, you will meet it on almost every invoice. This guide explains the parts you need to understand and shows how to do the calculations correctly.</p>

<h2>What GST is</h2>
<p>GST replaced a number of older taxes with a single tax charged at each step of the supply chain. Each seller collects GST from the customer and passes it to the government, but a registered business can subtract the GST it paid on its own purchases. This credit means tax is effectively charged only on the value you add.</p>

<h2>CGST, SGST and IGST</h2>
<p>The kind of GST on an invoice depends on where the supply happens:</p>
<ul>
<li><strong>CGST and SGST:</strong> when you sell to a customer in the same state, the tax is split into two equal halves. CGST goes to the central government and SGST goes to the state government. An 18 percent GST rate is shown as 9 percent CGST plus 9 percent SGST.</li>
<li><strong>IGST:</strong> when you sell to a customer in another state, the full rate is charged as IGST, a single tax collected by the central government and shared with the destination state.</li>
</ul>
<p>The total tax is the same either way. Only the way it is labelled and shared differs.</p>

<h2>GST rates</h2>
<p>GST is charged at different rates depending on what you sell, with a small number of main slabs and higher rates for certain items. The GST Council revises rates and classifications from time to time, so never rely on an old table. Check the current rate for your product or service on the official GST portal or with your accountant, then enter that rate into the calculator.</p>

<h2>Adding GST to a price</h2>
<p>If a price is GST-exclusive, add the tax on top:</p>
<p><strong>GST amount = price x rate / 100</strong><br><strong>Invoice total = price + GST amount</strong></p>
<p>For a price of 10,000 at 18 percent, GST is 1,800 and the total is 11,800. Within a state, that 1,800 splits into 900 CGST and 900 SGST.</p>

<h2>Removing GST from a price</h2>
<p>If a price already includes GST, you often need to work backwards to find the base price:</p>
<p><strong>Base price = total / (1 + rate / 100)</strong></p>
<p>For a GST-inclusive total of 11,800 at 18 percent, the base price is 11,800 / 1.18 = 10,000, and the GST contained in it is 1,800. A common mistake is to subtract 18 percent of the total, which gives 9,676 and is wrong, because the 18 percent applies to the base price, not to the total.</p>

<h2>How discounts affect GST</h2>
<p>GST is normally calculated on the value after a discount, provided the discount is shown on the invoice. If you sell an item for 2,000 with a 10 percent discount, the taxable value is 1,800, and GST at 18 percent is 324. The order matters, so apply the discount first and the tax second, as the <a href="/invoice-calculator.html">Invoice Calculator</a> does.</p>

<h2>What a GST invoice usually shows</h2>
<ul>
<li>Your business name, address and GSTIN (if registered).</li>
<li>A unique invoice number and the invoice date.</li>
<li>The customer's name and, for business customers, their GSTIN.</li>
<li>A description of the goods or services and their quantity.</li>
<li>The taxable value, the tax rate and the tax split into CGST and SGST, or IGST.</li>
<li>The total amount payable.</li>
</ul>
<p>The exact requirements depend on your registration and the type of supply, so confirm them with a tax professional. You can prepare a clean draft with the <a href="/tools/invoice-generator/">Invoice Generator</a> and print or save it as a PDF.</p>

<h2>Common mistakes to avoid</h2>
<ul>
<li>Using the wrong rate for a product. Rates depend on classification, not on what you think the item is.</li>
<li>Treating a GST-inclusive price as exclusive, or the reverse.</li>
<li>Charging CGST and SGST on an interstate sale, or IGST on a local one.</li>
<li>Forgetting that rounding differences can appear when you total many lines.</li>
</ul>

<h2>Where this guide stops</h2>
<p>This guide explains the arithmetic and the vocabulary. It does not cover registration thresholds, returns, input credit rules or exemptions, which depend on your business. Our calculators are for estimating and checking. For filing and compliance, rely on the official GST portal and a qualified tax professional.</p>
''')

g('markup-vs-margin',
  'Markup vs Margin: What the Difference Is and How to Price Products Correctly',
  'Markup and margin are often confused and the mistake can cost you money. Learn how each is calculated, how to convert between them and how to set a selling price.',
  'Business',
  [('Markup Calculator', '/markup-calculator.html'), ('Profit Margin Calculator', '/profit-margin-calculator.html'), ('Break-even Calculator', '/break-even-calculator.html')],
  '''
<p>If you sell anything, you need to know how much profit each sale makes. Two numbers describe it: markup and margin. People use the words as if they meant the same thing, but they do not, and mixing them up is one of the most common pricing mistakes in small businesses.</p>

<h2>The two definitions</h2>
<ul>
<li><strong>Markup</strong> is profit as a percentage of <em>cost</em>: markup = (price &minus; cost) / cost x 100.</li>
<li><strong>Margin</strong> is profit as a percentage of the <em>selling price</em>: margin = (price &minus; cost) / price x 100.</li>
</ul>
<p>The profit in rupees is the same in both cases. Only the number you divide by changes, and because the selling price is higher than the cost, margin is always lower than markup.</p>

<h2>A simple example</h2>
<p>You buy an item for 700 and sell it for 1,000. Your profit is 300.</p>
<ul>
<li>Markup = 300 / 700 = 42.9 percent</li>
<li>Margin = 300 / 1,000 = 30 percent</li>
</ul>
<p>Same sale, two numbers. Neither is wrong. The question is which one you are using when you set prices or read a report.</p>

<h2>Why the confusion costs money</h2>
<p>Suppose you want a 30 percent margin and you add a 30 percent markup to your cost of 700. The price becomes 910, and the profit is 210. Your margin is 210 / 910 = 23.1 percent, not 30. You have given away profit without noticing. To really get a 30 percent margin on a cost of 700, the price must be 700 / (1 &minus; 0.30) = 1,000.</p>

<h2>Converting between the two</h2>
<p>You can convert in either direction:</p>
<ul>
<li>Margin = markup / (1 + markup)</li>
<li>Markup = margin / (1 &minus; margin)</li>
</ul>
<p>Here, markup and margin are used as decimals, so 30 percent is 0.30. A few common pairs:</p>
<table>
<thead><tr><th>Markup on cost</th><th>Equivalent margin on price</th></tr></thead>
<tbody>
<tr><td>25%</td><td>20%</td></tr>
<tr><td>30%</td><td>23.1%</td></tr>
<tr><td>50%</td><td>33.3%</td></tr>
<tr><td>100%</td><td>50%</td></tr>
<tr><td>150%</td><td>60%</td></tr>
</tbody>
</table>
<p>Notice that margin can never reach 100 percent, but markup can go as high as you like.</p>

<h2>Which should you use?</h2>
<p>Markup is handy when you start from your cost and want to decide a price, which is common in retail and trading. Margin is better for judging how healthy the business is, because it tells you what share of each rupee of sales you keep. Many owners track both. What matters is to say which one you mean whenever you talk about profit.</p>

<h2>Setting a price step by step</h2>
<ol>
<li><strong>Work out your true cost.</strong> Include the purchase price plus anything you spend to deliver the item, such as packaging, shipping and payment fees.</li>
<li><strong>Decide your target.</strong> Choose the margin or markup you need after paying your fixed costs like rent and salaries.</li>
<li><strong>Calculate the price.</strong> With a markup, price = cost x (1 + markup). With a margin, price = cost / (1 &minus; margin).</li>
<li><strong>Add tax last.</strong> GST is added to the selling price afterwards, and it is not part of your profit.</li>
<li><strong>Check the market.</strong> If competitors sell for much less, review your cost rather than just cutting your profit.</li>
</ol>

<h2>Do not forget fixed costs</h2>
<p>A healthy margin on each sale is only useful if you sell enough units to cover rent, salaries and other fixed costs. The <a href="/break-even-calculator.html">Break-even Calculator</a> shows how many units you must sell before you make any profit at all, using your price and variable cost per unit.</p>

<h2>Quick checklist</h2>
<ul>
<li>Markup divides profit by cost. Margin divides profit by price.</li>
<li>A given markup always gives a smaller margin.</li>
<li>Use the conversion formulas rather than adding percentages.</li>
<li>Include all costs in the cost figure.</li>
</ul>
<p>Use the <a href="/markup-calculator.html">Markup Calculator</a> and the <a href="/profit-margin-calculator.html">Profit Margin Calculator</a> to check any price in seconds.</p>
''')

g('understanding-your-bmi',
  'Understanding Your BMI: What the Number Means, and What It Cannot Tell You',
  'How BMI is calculated, the standard categories, why it is only a screening tool, and how to use the result sensibly.',
  'Health',
  [('BMI Calculator', '/bmi-calculator.html'), ('Age Calculator', '/age-calculator.html')],
  '''
<p>Body Mass Index, or BMI, is a quick number that compares your weight with your height. Doctors and health organisations use it as a first screening step because it is simple and needs no equipment. It is also easy to misread, so this guide explains what it measures and, just as importantly, what it does not.</p>

<h2>How BMI is calculated</h2>
<p>BMI = weight in kilograms / (height in metres x height in metres).</p>
<p>For someone who weighs 70 kg and is 1.75 m tall: 1.75 x 1.75 = 3.0625, and 70 / 3.0625 = 22.9. If you use pounds and inches, the formula is BMI = 703 x weight in pounds / (height in inches squared). The <a href="/bmi-calculator.html">BMI Calculator</a> accepts either set of units and does the conversion for you.</p>

<h2>The standard categories</h2>
<p>For adults, the World Health Organization groups BMI like this:</p>
<table>
<thead><tr><th>BMI</th><th>Category</th></tr></thead>
<tbody>
<tr><td>Below 18.5</td><td>Underweight</td></tr>
<tr><td>18.5 to 24.9</td><td>Normal weight</td></tr>
<tr><td>25 to 29.9</td><td>Overweight</td></tr>
<tr><td>30 and above</td><td>Obese</td></tr>
</tbody>
</table>
<p>Some health guidelines for South Asian populations use lower cut-offs, for example treating a BMI of 23 or higher as overweight, because health risks can begin at a lower BMI in these groups. Ask your doctor which scale applies to you.</p>

<h2>What BMI is good for</h2>
<p>BMI is useful for looking at groups of people and for flagging when a conversation with a doctor might be worthwhile. If your BMI is far outside the normal range, it can be a prompt to look at your diet, activity and overall health. It is quick, free and repeatable, so you can track your own number over months.</p>

<h2>What BMI cannot tell you</h2>
<ul>
<li><strong>It does not measure body fat.</strong> Muscle weighs more than fat, so a muscular person can have a high BMI without carrying excess fat.</li>
<li><strong>It ignores where fat sits.</strong> Fat around the waist carries more health risk than fat elsewhere, but BMI treats them the same.</li>
<li><strong>It does not fit everyone.</strong> It is not designed for children and teenagers, who are assessed with age and sex percentile charts. It is also unreliable in pregnancy, for older adults who have lost muscle, and for competitive athletes.</li>
<li><strong>It says nothing about fitness or diet.</strong> Two people with the same BMI can have very different health.</li>
</ul>

<h2>Other measures worth knowing</h2>
<p>Doctors often look at BMI together with other measures such as waist circumference, waist-to-hip ratio, blood pressure, blood sugar and cholesterol. A tape measure at the waist is a simple extra check that adds useful information to your BMI.</p>

<h2>Using your result sensibly</h2>
<ol>
<li>Measure your height without shoes and your weight at a consistent time of day.</li>
<li>Enter them into the calculator and note the category.</li>
<li>Treat the number as a starting point, not a diagnosis.</li>
<li>If your result is outside the normal range, or you are concerned, speak to a doctor or a registered dietitian.</li>
<li>Focus on habits you can sustain, such as regular movement, balanced meals and enough sleep, rather than on chasing a number.</li>
</ol>

<h2>A note on health and wellbeing</h2>
<p>A single number should never decide how you feel about yourself. BMI is one screening tool among many, and this page is general information, not medical advice. Anyone with questions about weight, eating or health should speak to a qualified healthcare professional.</p>
''')

g('how-to-write-a-resume-for-freshers',
  'How to Write a Fresher Resume That Recruiters (and Software) Can Read',
  'A practical guide to structuring a one-page resume with no work experience, choosing keywords honestly and avoiding formatting that breaks applicant tracking systems.',
  'Career',
  [('Resume Builder', '/resume-builder.html'), ('Resume Job Match Analyzer', '/tools/resume-job-match-analyzer/')],
  '''
<p>Writing a resume when you have little or no work experience can feel impossible. The good news is that recruiters reading a fresher resume do not expect a long career history. They look for clear evidence that you can learn, finish things and communicate. This guide shows how to present that evidence on one clean page.</p>

<h2>Keep it to one page</h2>
<p>For a fresher, one page is enough and is often better. A recruiter may spend only a short time on your resume, so the most relevant points should be easy to find. If you are tempted to fill space, cut the weakest lines rather than shrinking the font.</p>

<h2>A simple structure that works</h2>
<ol>
<li><strong>Header:</strong> your name, phone number, a professional email address, your city and, if you have them, links to a LinkedIn profile or portfolio.</li>
<li><strong>Summary:</strong> two or three lines that say who you are and what you are looking for.</li>
<li><strong>Education:</strong> degree, college, year of completion and your result. Freshers list this first.</li>
<li><strong>Projects:</strong> the most important section when you have no job history.</li>
<li><strong>Skills:</strong> grouped tools, languages or software you can genuinely use.</li>
<li><strong>Internships, training and certifications:</strong> only what is relevant.</li>
<li><strong>Achievements and activities:</strong> competitions, leadership roles, volunteering.</li>
</ol>

<h2>Write a short, honest summary</h2>
<p>Skip generic lines such as "hard-working team player seeking a challenging role". Say something specific instead: "Final-year B.Com student with coursework in accounting and Tally, looking for an entry-level accounts role." A good summary names your field and the type of work you want.</p>

<h2>Make projects do the work of experience</h2>
<p>Describe each project in two or three bullets: what you built or did, the tools you used, and what happened as a result. Use action verbs such as built, analysed, designed, organised or presented. Add numbers only when they are real, for example "organised a college event for about 200 participants". Never invent figures, because interviewers often ask follow-up questions.</p>

<h2>Use keywords from the job, honestly</h2>
<p>Many companies use applicant tracking systems (ATS) that scan resumes for words from the job description. Read the posting and note the skills and terms it repeats. If you genuinely have those skills, use the same wording in your resume. Do not add skills you do not have just to match, because that will be exposed at the interview. The <a href="/tools/resume-job-match-analyzer/">Resume Job Match Analyzer</a> compares your text with a job description and lists the terms it finds and the ones missing, so you can see where your wording could be clearer.</p>

<h2>Formatting that survives software</h2>
<ul>
<li>Use a plain, single-column layout with standard headings such as Education, Skills and Projects.</li>
<li>Avoid text inside images, heavy graphics, multiple columns and complicated tables, which some systems read in the wrong order.</li>
<li>Choose a clear font at a readable size, around 10 to 12 points for body text.</li>
<li>Save and send the file in the format the employer asks for. A PDF keeps the layout fixed, but if the posting asks for Word, follow that.</li>
<li>Name the file sensibly, such as "Priya-Sharma-Resume.pdf".</li>
</ul>

<h2>Common mistakes</h2>
<ul>
<li>Spelling and grammar errors. Read it aloud and ask someone else to check it.</li>
<li>A casual email address. Use one based on your name.</li>
<li>Including personal details that are not needed, such as photographs, religion or marital status, unless an employer explicitly asks.</li>
<li>Sending the same resume to every job without adjusting the summary and skills.</li>
<li>Long paragraphs. Short bullet points are much easier to scan.</li>
</ul>

<h2>Before you send it</h2>
<p>Read the resume as if you were the recruiter. Can you tell in a few seconds what this person does and what they want? Is every line something you could talk about confidently for two minutes? You can build and download a clean one-page layout with the <a href="/resume-builder.html">Resume Builder</a>, which works in your browser so your details stay on your device.</p>
<p>No resume guarantees an interview or a job. A clear, honest and well-organised one simply gives you the best chance of being read properly.</p>
''')

g('how-to-make-report-cards-for-a-whole-class',
  'How to Make Report Cards for a Whole Class from a Spreadsheet',
  'A step-by-step guide for teachers: organising marks in a spreadsheet, designing a fair grade scale, writing useful remarks and producing every report card at once.',
  'Teachers',
  [('Report Card Maker', '/tools/report-card-maker/'), ('Marks and Grade Calculator', '/tools/marks-grade-calculator/'), ('Student Progress Tracker', '/tools/student-progress-tracker/')],
  '''
<p>Report cards take a lot of a teacher's time, and most of that time goes on copying marks from one place to another. If your marks are already in a spreadsheet, you can produce a card for every student at once. This guide covers how to prepare the data, set up a fair grading scheme, write remarks that help and avoid the mistakes that cause rework.</p>

<h2>Step 1: Organise marks in a clean spreadsheet</h2>
<p>A tidy spreadsheet saves more time than any tool. Use one row per student and one column per piece of information:</p>
<ul>
<li>Roll number, student name, class and section.</li>
<li>One column per subject for each exam, for example "Maths Term 1" and "Maths Term 2".</li>
<li>Optional columns for attendance, parent name or house.</li>
</ul>
<p>Keep the first row as headings and leave no blank rows in the middle. Use the same spelling for every student's name everywhere, and enter marks as plain numbers, without units or text such as "AB" in a numeric column. If a student was absent, leave the cell empty or follow one agreed convention.</p>

<h2>Step 2: Decide your grading scheme</h2>
<p>Follow the scheme your school or board requires. If you design your own, keep it simple and publish it on the report card so parents can interpret each grade. A common example looks like this, but replace it with your own:</p>
<table>
<thead><tr><th>Percentage</th><th>Grade</th></tr></thead>
<tbody>
<tr><td>90 and above</td><td>A+</td></tr>
<tr><td>80 to 89</td><td>A</td></tr>
<tr><td>70 to 79</td><td>B</td></tr>
<tr><td>60 to 69</td><td>C</td></tr>
<tr><td>50 to 59</td><td>D</td></tr>
<tr><td>Below 50</td><td>Needs improvement</td></tr>
</tbody>
</table>
<p>The <a href="/tools/marks-grade-calculator/">Marks and Grade Calculator</a> lets you try boundaries and see the resulting totals, percentages and grades before you commit to them.</p>

<h2>Step 3: Check the numbers before you print</h2>
<ul>
<li>Scan each column for impossible values, such as a mark higher than the maximum.</li>
<li>Check that totals and percentages match a few cards you calculate by hand.</li>
<li>Make sure the maximum marks are correct for each subject.</li>
<li>Sort by name or roll number so that a mistake is easy to find.</li>
</ul>

<h2>Step 4: Write remarks that help</h2>
<p>A remark is where a report card becomes useful to parents. Compare these two:</p>
<ul>
<li>Weak: "Needs to work harder."</li>
<li>Better: "Understands fractions well. Practise word problems for ten minutes each evening to improve accuracy in Term 2."</li>
</ul>
<p>Good remarks name one strength, one thing to improve and one practical step. Keep the tone encouraging and factual, and avoid comparing a child with classmates. If you write the same remark for many students, personalise at least the strength.</p>

<h2>Step 5: Generate the cards</h2>
<p>With the spreadsheet ready, open the <a href="/tools/report-card-maker/">Report Card Maker</a>, upload your CSV or Excel file, add your school name and logo, choose the headings and a template, and download all the cards together. Because everything runs in your browser, student marks and names are not uploaded to a server, which matters when you handle children's data.</p>

<h2>Step 6: Keep student data safe</h2>
<ul>
<li>Share report cards only with the child's parents or guardians.</li>
<li>Avoid sending spreadsheets that list the whole class through public chat groups.</li>
<li>Delete working copies you no longer need, and keep the final records where your school stores them.</li>
</ul>

<h2>A checklist you can reuse</h2>
<ol>
<li>Spreadsheet cleaned: one row per student, consistent headings.</li>
<li>Grading scheme confirmed with your school.</li>
<li>Totals and a few percentages checked by hand.</li>
<li>Remarks written and proofread.</li>
<li>Cards generated and spot-checked, including the first, the last and one student with an unusual case.</li>
<li>Cards distributed privately.</li>
</ol>
<p>Over the year, the <a href="/tools/student-progress-tracker/">Student Progress Tracker</a> can help you record scores as you go, so that the report card at the end is a summary of notes you already have. Always follow your school's and board's own rules for official reporting.</p>
''')

g('json-for-beginners',
  'JSON for Beginners: Syntax, Common Errors and How to Format and Validate It',
  'A clear introduction to JSON: what it looks like, the rules it follows, the mistakes that break it and how to fix them with a formatter and validator.',
  'Developer',
  [('JSON Formatter', '/tools/json-formatter/'), ('JSON Validator', '/tools/json-validator/'), ('JSON Compare', '/tools/json-compare/')],
  '''
<p>JSON (JavaScript Object Notation) is the most common way for programs to exchange data over the web. When an app loads your profile, when a website shows live prices or when you call an API, the information very often travels as JSON. It is simple enough to read by eye, but strict enough that one misplaced character breaks it. This guide explains the rules and how to fix problems quickly.</p>

<h2>What JSON looks like</h2>
<p>Here is a small JSON document describing a person:</p>
<pre><code>{
  "name": "Asha",
  "age": 28,
  "isStudent": false,
  "skills": ["Excel", "SQL"],
  "address": {
    "city": "Pune",
    "pin": "411001"
  },
  "manager": null
}</code></pre>
<p>It is built from just two structures: objects, written in curly braces with named values, and arrays, written in square brackets as ordered lists.</p>

<h2>The data types</h2>
<ul>
<li><strong>String:</strong> text in double quotes, such as "Pune".</li>
<li><strong>Number:</strong> 28 or 3.14, with no quotes. Leading zeros are not allowed.</li>
<li><strong>Boolean:</strong> true or false, in lower case.</li>
<li><strong>Null:</strong> null, meaning no value.</li>
<li><strong>Object:</strong> a set of "key": value pairs inside { }.</li>
<li><strong>Array:</strong> a list of values inside [ ].</li>
</ul>

<h2>The rules that matter</h2>
<ol>
<li>Keys must be strings in <em>double</em> quotes.</li>
<li>Strings use double quotes only. Single quotes are not valid JSON.</li>
<li>Items are separated by commas, but there is no comma after the last item.</li>
<li>Keys and values are separated by a colon.</li>
<li>Comments are not allowed.</li>
<li>Every opening bracket needs a matching closing bracket.</li>
</ol>

<h2>The mistakes that cause most errors</h2>
<table>
<thead><tr><th>Mistake</th><th>Example</th><th>Fix</th></tr></thead>
<tbody>
<tr><td>Trailing comma</td><td><code>{"a": 1,}</code></td><td>Remove the last comma</td></tr>
<tr><td>Single quotes</td><td><code>{'a': 1}</code></td><td>Use double quotes</td></tr>
<tr><td>Unquoted key</td><td><code>{a: 1}</code></td><td>Write <code>"a"</code></td></tr>
<tr><td>Comment inside</td><td><code>// note</code></td><td>Remove it</td></tr>
<tr><td>Missing bracket</td><td><code>{"a": [1, 2}</code></td><td>Close the array with <code>]</code></td></tr>
<tr><td>Unescaped quote</td><td><code>"He said "hi""</code></td><td>Escape as <code>\\"</code></td></tr>
</tbody>
</table>

<h2>Formatting versus minifying</h2>
<p>JSON that is all on one line is hard for people to read, but it is smaller to send. Formatting (also called pretty-printing) adds line breaks and indentation so the structure is visible. Minifying removes all unnecessary whitespace to save space. The two forms hold exactly the same data. Paste your text into the <a href="/tools/json-formatter/">JSON Formatter</a> to switch between them.</p>

<h2>Validating JSON</h2>
<p>A validator checks whether the text follows the rules and points to where it breaks. If your program says "Unexpected token" or "Unexpected end of JSON input", paste the text into the <a href="/tools/json-validator/">JSON Validator</a>. The error usually points to the exact place, and the cause is nearly always one of the mistakes in the table above. Start by looking just before the reported position, because the real problem is often a missing comma or quote a few characters earlier.</p>

<h2>Comparing two JSON documents</h2>
<p>When an API response changes, or two configuration files should match, comparing them by eye is slow and error-prone. The <a href="/tools/json-compare/">JSON Compare</a> tool shows which keys were added, removed or changed. Key order does not matter in JSON objects, but the order of items in an array does.</p>

<h2>A few practical tips</h2>
<ul>
<li>Never paste secrets such as live API keys or passwords into any online tool. Our tools run in your browser and do not send your text to a server, but treat sensitive data carefully as a habit.</li>
<li>Use consistent naming for keys, such as camelCase, across a project.</li>
<li>Write numbers as numbers and not as strings unless the value is an identifier such as a pin code, where leading zeros matter.</li>
<li>Dates have no special type in JSON. Use a clear text format, such as 2026-12-31.</li>
</ul>

<h2>Where to go next</h2>
<p>Once you can read and write JSON confidently, learn how your language parses it, such as JSON.parse in JavaScript or the json module in Python, and how APIs use it in requests and responses. Validating early saves a surprising amount of debugging time.</p>
''')

g('how-to-create-strong-passwords',
  'How to Create Strong Passwords: Length, Passphrases and Why Reuse Is the Real Danger',
  'What actually makes a password hard to guess, how password length and randomness are measured, and a simple system for keeping all your accounts safe.',
  'Security',
  [('Password Generator', '/tools/password-generator/'), ('Hash Generator', '/tools/hash-generator/')],
  '''
<p>Passwords protect your email, your bank, your social media and nearly everything else you do online. Most advice about them is confusing, so this guide sticks to what really matters: how attackers guess passwords, what makes one strong, and an easy routine you can follow for every account.</p>

<h2>How passwords get compromised</h2>
<p>Passwords are rarely broken by someone sitting and guessing. The common routes are:</p>
<ul>
<li><strong>Reuse:</strong> a site you used years ago is breached, and attackers try the same email and password on other services. This is called credential stuffing, and it is the biggest everyday risk.</li>
<li><strong>Guessing common passwords:</strong> attackers try lists of the most popular passwords and simple variations first.</li>
<li><strong>Phishing:</strong> a fake page tricks you into typing your real password.</li>
<li><strong>Cracking stolen hashes:</strong> if a site stores passwords poorly and its data leaks, short or predictable passwords can be recovered quickly.</li>
</ul>

<h2>What makes a password strong</h2>
<p>Two things: length and unpredictability. A long password made of random choices is far harder to crack than a short one with clever substitutions. Swapping letters for look-alike symbols, such as "P@ssw0rd", does not help because attackers know those tricks.</p>

<h2>Measuring strength in bits</h2>
<p>Security people measure password strength in bits of entropy. Each extra bit doubles the number of guesses needed. For a password made of truly random characters, the entropy is the length times the bits per character:</p>
<ul>
<li>Choosing randomly from 94 typeable characters gives about 6.55 bits per character, so a 12-character random password is about 79 bits and a 16-character one is about 105 bits.</li>
<li>Choosing randomly from lower-case letters only gives about 4.7 bits per character, so 16 letters is about 75 bits.</li>
</ul>
<p>The key word is random. A password you invented, such as a pet's name plus a year, has far fewer effective bits than its length suggests, because humans pick predictable patterns.</p>

<h2>Passphrases: easy to remember, still strong</h2>
<p>A passphrase is several unrelated words chosen at random. If each word is picked randomly from a list of 7,776 words (the Diceware method), every word adds about 12.9 bits. Four words give about 51 bits and six words about 77 bits. A phrase such as "copper violin mango harbour tide lamp" is much easier to remember than "x7#Kq!9v", and it is still strong when the words are truly random. Do not use a famous quote or lyric, because those are not random.</p>

<h2>Use a different password for every account</h2>
<p>This is the single most useful habit. If every account has its own password, a breach at one site cannot unlock the others. Nobody can remember dozens of long random passwords, so use a password manager. It creates, stores and fills passwords for you, and you remember only one strong master passphrase. Browsers and phones now include built-in managers, and standalone ones are also available. Choose one from a trusted provider.</p>

<h2>Generating passwords safely</h2>
<p>The <a href="/tools/password-generator/">Password Generator</a> creates random passwords using your browser's secure random number generator. Choose a length of at least 16 characters for important accounts, then save the result in your password manager rather than in a note or a message. The password is created on your device and is not sent anywhere.</p>

<h2>Turn on two-factor authentication</h2>
<p>Two-factor authentication (2FA) asks for a second proof, such as a code from an authenticator app, in addition to your password. Even if someone gets your password, they still cannot sign in. Enable it first on your email, banking and any account that can reset others. An authenticator app or a hardware key is safer than codes sent by SMS.</p>

<h2>Protect the accounts that matter most</h2>
<ol>
<li><strong>Email:</strong> anyone who controls your email can reset your other passwords, so it needs the strongest password and 2FA.</li>
<li><strong>Banking and payments.</strong></li>
<li><strong>Your password manager.</strong></li>
<li><strong>Social media and shopping accounts.</strong></li>
</ol>

<h2>Habits to avoid</h2>
<ul>
<li>Reusing a password, even a strong one, on more than one site.</li>
<li>Sharing passwords over chat or email.</li>
<li>Entering your password after clicking a link in a message. Go to the site directly instead.</li>
<li>Using personal details such as birthdays, phone numbers or names.</li>
<li>Changing a password by only adding a number at the end. Change passwords when there is a reason, such as a breach, and make the new one completely different.</li>
</ol>

<h2>If you think an account is compromised</h2>
<p>Change the password at once, sign out of all other sessions, enable 2FA and check recovery email and phone settings for changes you did not make. Then change the password of any other account where you used the same one.</p>
<p>No system is perfect, but long random passwords, one per account, and two-factor authentication stop the large majority of common attacks.</p>
''')
