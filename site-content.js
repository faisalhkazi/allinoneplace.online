/* Editable business content and contact settings. Everything the freelance sections show comes from here.
   Edit this file (or, later, the admin dashboard) rather than the HTML. Leave a value empty to hide it. */
window.AOP_CONTENT = {
  contact: {
    email: 'faisaltech.kazi@gmail.com',            // business email shown on the site and used for the "email me" fallback
    whatsapp: '',         // international digits only, e.g. '15551234567'; shows a WhatsApp link when set
    formEndpoint: '',     // URL that receives enquiries (your backend, or a form service). Form submit stays disabled while empty and email is empty
    turnstileSiteKey: '', // optional Cloudflare Turnstile site key for extra spam protection
    responseTime: ''      // e.g. 'within 2 working days'. Only shown if you fill it in
  },
  founder: {
    name: '',             // shown under the message when set
    role: '',             // e.g. 'Software developer and QA engineer' (only if true)
    photo: ''             // path such as 'assets/founder.jpg'. Leave empty to show a simple monogram
  },
  services: [
    {id:'web-apps', t:'Custom Web Application Development', d:'Browser-based applications built around how your team actually works.'},
    {id:'business-tools', t:'Business Tools and Calculators', d:'Pricing, GST, invoicing, estimation and reporting tools tailored to your numbers.'},
    {id:'websites', t:'Website Design and Development', d:'Clear, fast, accessible websites for businesses and individuals.'},
    {id:'automation', t:'Workflow Automation', d:'Remove repetitive manual steps between the tools you already use.'},
    {id:'ai', t:'AI-Powered Tools and Integrations', d:'Add AI features to a workflow or product where they genuinely help.'},
    {id:'qa', t:'QA Automation and Testing Solutions', d:'Automated checks and testing utilities that catch problems before users do.'},
    {id:'api', t:'API Integration and Development', d:'Connect systems together, or build the API your product needs.'},
    {id:'productivity', t:'Custom Productivity Tools', d:'Small, focused utilities that save you or your team time every week.'}
  ],
  problems: [
    {t:'A free tool is almost right', d:'You use a calculator or utility online but need it to match your own rules, branding or data.'},
    {t:'Work that should be automatic', d:'Copying data between spreadsheets, emails and systems by hand, over and over.'},
    {t:'No easy way to test', d:'Releases depend on manual checking, or APIs change without anyone noticing.'},
    {t:'Needing a proper web presence', d:'A business website or small web app that is clear, quick and easy to maintain.'}
  ],
  skills: ['HTML & CSS','JavaScript','Web accessibility','Technical SEO','APIs & JSON','Test automation','Workflow automation'],
  projects: [
    {t:'All in One Place', d:'This platform: a large collection of free, browser-based tools with search, favorites and a personal dashboard.', u:'/', tag:'Web platform'},
    {t:'Website templates', d:'Five complete, downloadable website templates for different kinds of business.', u:'/templates.html', tag:'Websites'},
    {t:'Resume Builder', d:'A resume editor with live preview, strength score and print-ready output, running entirely in the browser.', u:'/resume-builder.html', tag:'Web app'},
    {t:'Developer and QA toolkit', d:'JSON, JWT, regex, SQL, test-data and test-case tools used by developers and testers.', u:'/?c=developer#browse', tag:'Developer tools'}
  ],
  process: [
    {t:'Talk', d:'You tell me what you are trying to achieve. I ask questions until the goal is clear.'},
    {t:'Plan', d:'I suggest a practical approach, what it would include and a realistic estimate.'},
    {t:'Build', d:'I build in small steps and show progress so you can steer along the way.'},
    {t:'Launch and support', d:'We test it together, launch it, and I help with changes afterward.'}
  ],
  faq: [
    ['What kind of projects do you take on?','Custom tools, calculators, websites, automations, integrations and testing solutions. If you are unsure whether your idea fits, send it anyway.'],
    ['How much does a project cost?','It depends on the scope. Share what you need and, if you like, a rough budget. I will reply with an honest estimate rather than a generic price list.'],
    ['How long will it take?','Small tools can be quick; larger applications take longer. Tell me your ideal timeline and I will say what is realistic.'],
    ['What happens to the details I send?','They are used only to reply to your enquiry, are not sold or shared, and you can ask me to delete them. See the Privacy Policy.'],
    ['Will the free tools stay free?','Yes. The tools on this site are meant to stay free and usable without an account. Custom work is a separate, optional service.']
  ],
  hints: {
    calculators:'Need a calculator that follows your own rules or branding?',
    business:'Need invoicing or reporting built around your business?',
    developer:'Need an automated test or API workflow instead of a one-off tool?',
    website:'Need a complete website rather than a single utility?',
    qa:'Need automated testing built for your product?',
    career:'', islamic:'', finance:'', create:'Need a custom website or tool built for you?'
  }
};
