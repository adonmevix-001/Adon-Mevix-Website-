"""The site copy: every heading, service, package, blog post and contact detail.

Edit a value, save, refresh. Use plain hyphens (-) in the copy, never em dashes:
a test fails if one slips in.
"""

SITE = {
    "name": "Adon Mevix",
    "title": "Adon Mevix | Impossible to Miss",
    "tagline": "Impossible to Miss, Built by Adon Mevix",
    "description": (
        "Complete digital, branding and social media solutions built to transform your ideas "
        "into industry-leading brands that people trust, engage with and remember."
    ),
    "year": 2026,
}

CONTACT_DETAILS = {
    "phone": "+91 92341 93677",
    "phone_link": "+919234193677",
    "email": "adonmevix@gmail.com",
    "instagram": "adon_mevix",
    "instagram_url": "https://www.instagram.com/adon_mevix/",
    "facebook": "Adon Mevix",
    # Paste the Facebook page link here to make it clickable, e.g. "https://www.facebook.com/..."
    "facebook_url": "",
}

# Top menu: each item opens its own page. "Get in touch" opens the contact page.
NAV = [
    ("About", "about"),
    ("Services", "services"),
    ("Explore our Work", "work"),
    ("Pricing", "pricing"),
    ("Blog", "blog"),
]

ABOUT = {
    "label": "About us",
    "title": "Adon Mevix",
    "subtitle": "Strategy built for growth",
    "body": [
        "In today's competitive digital landscape, brands need more than visibility. They need a "
        "strategy that drives growth.",
        "At Adon Mevix, we combine modern design, compelling content and performance-driven "
        "marketing to help brands stand out. Complete digital, branding and social media "
        "solutions, all under one roof.",
    ],
    "quote": "Our goal is simple: transform ideas into brands that people trust, engage with and remember.",
}

WHY = {
    "title": "Why choose Adon Mevix?",
    "intro": "We don't just provide services, we build partnerships that drive growth, engagement and long-term success.",
    "items": [
        ("Result-driven strategies", "We focus on data-backed strategies that drive real results and measurable growth."),
        ("Creative content", "Engaging, eye-catching and brand-focused content that connects and converts."),
        ("Dedicated team", "A passionate team of experts committed to your brand's success like it's our own."),
        ("Performance marketing", "Targeted campaigns that bring qualified leads, boost conversions and maximise ROI."),
        ("Fast turnaround", "We value your time. Expect quick execution without compromising on quality."),
        ("Transparent reporting", "Clear, detailed and easy-to-understand reports that keep you informed at every step."),
    ],
    "promise": ("Your growth is our mission.", "Your success is our promise."),
}

PILLARS = {
    "title": "Three operational pillars",
    "items": [
        ("Creativity", "Designs that command attention. We merge visual artistry with brand storytelling to make sure your business is completely unforgettable across every medium."),
        ("Strategy", "Marketing that drives quantifiable results. We build structured digital funnels and campaigns tailored to deliver top-tier market positioning and high conversions."),
        ("Growth", "Scalable, robust digital solutions. We establish the complete infrastructure and platform ecosystems that let your business grow smoothly and sustainably."),
    ],
}

SERVICES_HEADING = "What we can help you with"

# Jump buttons in the services scene. Each one points at the first service in its group.
GROUPS = [
    ("design", "Brand & design"),
    ("marketing", "Marketing"),
    ("content", "Video & content"),
    ("tech", "Tech & AI"),
]

# The 16 glass cards that revolve around the DNA helix. "solves" is the small problem line.
SERVICES = [
    {"group": "design", "slug": "logo-designing-brand-identity", "name": "Logo Designing & Brand Identity", "solves": "When nobody remembers you",
     "body": "Unique, memorable logos and complete identity systems: colours, typography, guidelines and visual elements.",
     "tags": ["Logo design", "Brand manuals", "Style guides"],
     "detail": 'Your logo is the first thing people remember, and your identity is how they recognise you everywhere after that. We design a distinctive logo, then build the full system around it so every post, page and package looks unmistakably yours.',
     "includes": ['Logo concepts and refinements', 'Colour palette and typography', 'Brand guidelines and style guide', 'Logo files for print and digital', 'Social media profile kit'],
     "ideal": 'New businesses, rebrands and brands that look different on every channel.'},
    {"group": "design", "slug": "graphic-designing", "name": "Graphic Designing", "solves": "When every post looks different",
     "body": "High-quality, eye-catching graphics and custom assets that keep your brand consistent everywhere.",
     "tags": ["Social creatives", "Ad banners", "Custom assets"],
     "detail": 'Good graphics stop the scroll and say the right thing at a glance. We create on-brand visuals for social media, ads, print and the web, all from one consistent style, so your brand looks the same wherever people see it.',
     "includes": ['Social media posts and stories', 'Ad creatives and banners', 'Posters and flyers', 'Infographics', 'Custom brand assets'],
     "ideal": 'Brands that post often and need a steady supply of quality creatives.'},
    {"group": "design", "slug": "brochure-designing", "name": "Brochure Designing", "solves": "When your offer is hard to explain",
     "body": "Brochures, flyers, catalogues and magazines that explain your offer and sell it on the page.",
     "tags": ["Brochures & flyers", "Catalogues", "Magazines"],
     "detail": 'A good brochure explains your offer clearly and makes people want it. We plan the content, layout and visuals together so every page leads the reader to the next step.',
     "includes": ['Bi-fold and tri-fold brochures', 'Flyers and leaflets', 'Product catalogues', 'Magazines and booklets', 'Print-ready and digital PDF files'],
     "ideal": 'Businesses selling at events, in stores or through a sales team.'},
    {"group": "design", "slug": "presentation-pitch-deck-design", "name": "Presentation & Pitch Deck Design", "solves": "When great work is badly explained",
     "body": "Decks that make investors and clients lean in and say yes.",
     "tags": ["Pitch decks", "Sales decks", "Company profiles"],
     "detail": 'Investors and clients decide fast. We turn your story, numbers and offer into a clear, confident deck with a structure that builds to a yes.',
     "includes": ['Pitch and investor decks', 'Sales presentations', 'Company profiles', 'Data and chart design', 'Editable PowerPoint and Google Slides files'],
     "ideal": 'Founders raising funds and teams pitching to clients.'},
    {"group": "design", "slug": "product-label-designing", "name": "Product Label Designing", "solves": "When the shelf hides your product",
     "body": "Labels and packaging graphics that stand out on the shelf and print cleanly.",
     "tags": ["Labels", "Packaging", "Print-ready files"],
     "detail": 'On a crowded shelf, your label has seconds to win attention. We design labels and packaging graphics that stand out, carry every detail they need and print cleanly.',
     "includes": ['Label and sticker design', 'Packaging and box graphics', 'Product range systems', 'Mock-ups for approval', 'Print-ready files with dielines'],
     "ideal": 'Product brands launching new items or refreshing their range.'},
    {"group": "marketing", "slug": "digital-marketing", "name": "Digital Marketing", "solves": "When you're online but invisible",
     "body": "Search, WhatsApp and email campaigns that turn attention into enquiries and sales.",
     "tags": ["SEO", "WhatsApp marketing", "Email marketing"],
     "detail": 'Being online is not the same as being found. We plan and run campaigns across search, WhatsApp and email that bring the right people to you and turn their interest into enquiries.',
     "includes": ['Digital marketing strategy', 'SEO and content', 'WhatsApp campaigns', 'Email campaigns', 'Monthly performance reports'],
     "ideal": 'Businesses that want a steady flow of leads, not one-off spikes.'},
    {"group": "marketing", "slug": "social-media-management", "name": "Social Media Management", "solves": "When the feed goes quiet",
     "body": "We handle your platforms, community engagement, audience growth and active interactions.",
     "tags": ["Content calendar", "Posting", "Engagement"],
     "detail": 'Consistency builds audiences. We plan your content calendar, design and publish posts, and manage comments and messages, so your pages stay active and keep growing.',
     "includes": ['Monthly content calendar', 'Post and reel design', 'Scheduling and publishing', 'Community and engagement management', 'Monthly growth report'],
     "ideal": "Brands that know social media matters but don't have time to run it."},
    {"group": "marketing", "slug": "performance-marketing", "name": "Performance Marketing", "solves": "When ads spend more than they earn",
     "body": "Targeted multi-channel ad campaigns that scale leads, sales and web conversions.",
     "tags": ["Meta Ads", "Google Ads", "ROI reports"],
     "detail": 'Every rupee of ad spend should work. We build targeted Meta and Google campaigns, track every conversion and keep optimising until the numbers make sense.',
     "includes": ['Meta and Google ad campaigns', 'Audience research and targeting', 'Ad creatives and copy', 'Conversion tracking setup', 'ROI reporting and optimisation'],
     "ideal": 'Businesses ready to scale leads and sales with paid ads.'},
    {"group": "marketing", "slug": "gmb-management", "name": "GMB Management", "solves": "When local customers can't find you",
     "body": "Google Business Profile setup, posts and reviews that win local search.",
     "tags": ["Profile setup", "Reviews", "Local SEO"],
     "detail": 'When people search nearby, your Google Business Profile is often the first thing they see. We set it up properly and keep it active, so you show up higher in local search and on Maps.',
     "includes": ['Profile setup and verification', 'Regular posts and updates', 'Photos and offers', 'Review management and replies', 'Local SEO improvements'],
     "ideal": 'Shops, clinics, restaurants and any business that serves a local area.'},
    {"group": "content", "slug": "video-shoot-editing", "name": "Video Shoot & Editing", "solves": "When your story isn't on camera",
     "body": "Shoots and cinematic vertical edits for Reels and Shorts that hold attention to the last second.",
     "tags": ["Shoots", "Reels & Shorts", "Editing"],
     "detail": 'Video is how most people meet a brand now. We plan, shoot and edit reels, shorts and brand films that hold attention to the last second.',
     "includes": ['Concept and shot planning', 'On-location and studio shoots', 'Reels and shorts editing', 'Brand and product films', 'Colour grading and sound'],
     "ideal": 'Brands that want to show their product, place or people on camera.'},
    {"group": "content", "slug": "motion-graphics-visual-content", "name": "Motion Graphics and Visual Content", "solves": "When static isn't enough",
     "body": "Animated graphics, explainers and product photography that make people stop scrolling.",
     "tags": ["Motion graphics", "Explainers", "Product photography"],
     "detail": 'Motion makes people stop scrolling. We create animated graphics, explainers and product visuals that bring your message to life on social media, websites and screens.',
     "includes": ['Logo animation', 'Explainer videos', 'Animated social posts and ads', 'Product photography', 'Visual content for launches'],
     "ideal": 'Brands launching products or explaining something new.'},
    {"group": "tech", "slug": "website-design-development", "name": "Website Design and Development", "solves": "When your website loses visitors",
     "body": "Modern, responsive, secure websites built to turn visitors into customers.",
     "tags": ["Business sites", "E-commerce", "Landing pages"],
     "detail": 'Your website works for you around the clock. We design and build modern, responsive and secure websites that load fast, rank well and turn visitors into customers.',
     "includes": ['Website design and development', 'Mobile responsive layouts', 'E-commerce and payment gateway', 'SEO-friendly structure', 'Hosting setup and support'],
     "ideal": 'Businesses that need a new site, or one that finally brings in leads.'},
    {"group": "tech", "slug": "ui-ux-designing", "name": "UI UX Designing", "solves": "When users get lost",
     "body": "Interfaces people understand at first glance and enjoy using.",
     "tags": ["UX research", "Wireframes", "UI design"],
     "detail": "If people can't find what they need, they leave. We research how your users think, then design interfaces that feel obvious from the first tap.",
     "includes": ['User research', 'User flows and wireframes', 'UI design', 'Clickable prototypes', 'Design handoff for developers'],
     "ideal": 'Apps, websites and software products that need to be easier to use.'},
    {"group": "tech", "slug": "app-development", "name": "App Development", "solves": "When customers live on their phones",
     "body": "Android and iOS apps, taken from idea to launch.",
     "tags": ["Android", "iOS", "Cross-platform"],
     "detail": 'Your customers live on their phones. We design and build Android and iOS apps, from the first idea to launch on the app stores.',
     "includes": ['App planning and design', 'Android and iOS development', 'Cross-platform builds', 'Testing', 'App store launch and updates'],
     "ideal": 'Businesses that want customers to order, book or connect in one tap.'},
    {"group": "tech", "slug": "software-development", "name": "Software Development", "solves": "When spreadsheets run the business",
     "body": "Custom software, dashboards and tools built around how you work.",
     "tags": ["Custom tools", "Dashboards", "Integrations"],
     "detail": 'When the business runs on spreadsheets and copy-paste, growth gets painful. We build custom software, dashboards and tools around the way your team actually works.',
     "includes": ['Custom business software', 'Dashboards and reporting', 'Billing and inventory tools', 'Integrations with the apps you use', 'Maintenance and support'],
     "ideal": 'Teams outgrowing spreadsheets and off-the-shelf tools.'},
    {"group": "tech", "slug": "ai-automation", "name": "AI and Automation", "solves": "When repetitive work eats the day",
     "body": "AI assistants and automated pipelines that take the busywork off your team.",
     "tags": ["AI chatbots", "Workflow automation", "AI content"],
     "detail": 'Repetitive work eats hours every week. We set up AI assistants and automated workflows that answer customers, move data and handle routine tasks for you.',
     "includes": ['AI chatbots for websites and WhatsApp', 'Workflow automation', 'AI content tools', 'Lead capture and follow-up automation', 'Team training'],
     "ideal": 'Businesses that want to save time and reply to customers faster.'},
]

PROCESS = {
    "label": "How we work",
    "title": "From first question to final result",
    "lede": "Six stages, one connected path. Each step feeds the next, and the last one loops back to the first.",
    "steps": [
        ("Discover", "Listening first: your goals, your audience, your market and what has been tried before."),
        ("Strategize", "Turning what we learn into a clear direction, a plan and a way to measure success."),
        ("Design", "Exploring ideas widely, then refining one into an identity, interface or campaign."),
        ("Develop", "Building it properly: websites, assets, content and campaigns ready for real use."),
        ("Launch", "Putting the work in front of people with care, with tracking in place from day one."),
        ("Optimize", "Reading the results, learning what works and improving it round after round."),
    ],
}

# Client logos for the moving strip. Leave the list empty to show placeholder slots.
# Put logo files in static/img/clients/ (transparent PNG or SVG) and add one line each:
#   {"name": "Company name", "logo": "img/clients/company.png"},
#   {"name": "Company without a logo file"},   # shown as the name in text
CLIENTS: list[dict] = []
CLIENT_PLACEHOLDERS = 8

PACKAGES = {
    "social": {
        "tab": "Social media",
        "title": "Social media packages",
        "intro": "Flexible packages designed to grow your brand, engage your audience and deliver measurable results.",
        "plans": [
            {"name": "Basic", "tier": "Startup presence", "price": "₹9,999", "popular": False,
             "features": ["2 social media platforms", "15 posts per month", "Basic graphics", "Engagement management",
                          "Unlimited design revisions", "Ad management", "2 campaigns per month", "Monthly report"]},
            {"name": "Standard", "tier": "Scale strategy", "price": "₹19,999", "popular": True,
             "features": ["3 social media platforms", "23 posts per month", "Reels + stories", "Engagement management",
                          "Unlimited design revisions", "Advanced ads management", "5 campaigns per month", "Monthly report"]},
            {"name": "Premium", "tier": "Market dominance", "price": "₹34,999", "popular": False,
             "features": ["4+ social media platforms", "30 posts per month", "Reels + stories + shorts", "Advanced ads management",
                          "Influencer & collab outreach", "Priority support", "Unlimited design revisions", "7 campaigns per month",
                          "Monthly report"]},
        ],
        "perks": [("Revisions", "Unlimited"), ("Support", "24/7 priority")],
    },
    "website": {
        "tab": "Websites",
        "title": "Website development packages",
        "intro": "Professional websites that convert visitors into customers and grow your business online.",
        "plans": [
            {"name": "Starter Website", "tier": "Perfect for small businesses", "price": "₹6,000", "popular": False,
             "features": ["Mobile responsive", "Contact form", "Basic features"]},
            {"name": "Business Website", "tier": "Ideal for growing businesses", "price": "₹12,000", "popular": True,
             "features": ["Mobile responsive", "Contact forms", "Theme customization", "Basic features"]},
            {"name": "Premium Website", "tier": "For businesses that want more", "price": "₹20,000", "popular": False,
             "features": ["Custom design", "E-commerce / payment gateway", "Advanced features", "Theme customization", "Priority support"]},
        ],
        "perks": [("Modern & responsive", "Looks great on every screen"), ("Secure & reliable", "Built with security best practices"),
                  ("SEO friendly", "Structured to rank higher"), ("Priority support", "Keeps your site running smoothly")],
    },
}

ADDONS = {
    "title": "Add-on services",
    "intro": "Extra solutions to complement your digital growth and take your brand to the next level.",
    "items": [
        ("Product Photography", "High-quality product shots that show your brand in the best light."),
        ("SEO", "Better rankings, more organic traffic and steady business growth."),
        ("WhatsApp Marketing", "Campaigns that reach customers directly on WhatsApp and build relationships."),
        ("Email Marketing", "Campaigns that nurture leads and keep customers coming back."),
        ("LinkedIn Marketing", "Profile, page and content strategy that builds authority and B2B leads."),
        ("Product and Label Designing", "Labels and packaging that stand out on the shelf and print cleanly."),
        ("Business Card Designing", "Cards that leave a professional, memorable first impression."),
        ("Influencer Marketing", "The right creators for your brand, from outreach to campaign reports."),
        ("Video Shoots", "Professional shoots for reels, ads and brand films."),
        ("Drone Shoots", "Aerial photos and video that show your place from a new angle."),
        ("WhatsApp Business API", "Official API setup for broadcasts, automated replies and chatbots."),
        ("Monthly Management", "Ongoing monthly care for your pages, campaigns and website."),
    ],
}

# Blog posts. Each opens in a reader on the home page and also has its own page at /blog/<slug>.
POSTS = [
    {
        "slug": "social-media-trends-2025",
        "title": "7 Social Media Trends That Will Define 2025",
        "category": "Social media",
        "date": "2025-06-10",
        "date_label": "10 June 2025",
        "read": "5 min read",
        "excerpt": "AI-made content is everywhere and private communities are booming. Here are the shifts brands should prepare for.",
        "body": [
            ("p", "Social media keeps changing faster than most brands can plan for. These are the seven shifts we're seeing that will shape how brands grow online this year."),
            ("h", "1. Short video stays, but originality wins"),
            ("p", "Reels and Shorts are more crowded than ever. Polished, ad-like videos blend into the noise, while raw, creator-style clips that feel real get watched to the end."),
            ("h", "2. AI content tools become standard"),
            ("p", "Almost every brand now uses AI to draft captions and visuals. That makes curation and a distinct brand voice the real advantage, not the tool itself."),
            ("h", "3. Micro-communities beat broadcast"),
            ("p", "Private groups and niche communities built around a shared interest bring more qualified engagement than shouting into a public feed."),
            ("h", "4. Social commerce shortens the path to purchase"),
            ("p", "In-app shops and checkouts let people discover a product and buy it in a single session, so every post can double as a storefront."),
            ("h", "5. LinkedIn is the underrated B2B channel"),
            ("p", "Thought-leadership posts from founders often outperform company pages. People follow people."),
            ("h", "6. Nano and micro creators beat macro influencers"),
            ("p", "Creators with tight, loyal niches tend to deliver higher engagement at a far lower cost than celebrity influencers."),
            ("h", "7. From vanity metrics to revenue metrics"),
            ("p", "Likes and followers matter less than attributed revenue, cost per acquisition and the lifetime value of your community. Measure what pays."),
        ],
    },
    {
        "slug": "brand-identity-mistakes",
        "title": "5 Brand Identity Mistakes That Are Costing You Customers",
        "category": "Branding",
        "date": "2025-05-28",
        "date_label": "28 May 2025",
        "read": "4 min read",
        "excerpt": "A logo is only one part of a brand. These five common identity mistakes quietly push customers away, and each has a quick fix.",
        "body": [
            ("p", "A logo is only one part of a brand. Customers judge the whole picture, and these five mistakes quietly push them away."),
            ("h", "1. Inconsistent visual language"),
            ("p", "Different fonts, colours and styles on your social media, website and packaging make a brand look unsure of itself. Build one brand kit and apply it on every channel."),
            ("h", "2. Designing for yourself"),
            ("p", "Your colours and look should speak to your ideal customer, not just your personal taste. Start with who you want to attract."),
            ("h", "3. Neglecting the verbal brand"),
            ("p", "Tone of voice is part of your identity. Decide how your captions, emails and calls to action sound, then keep to it."),
            ("h", "4. Chasing trends"),
            ("p", "Trendy design dates quickly. Aim for an identity that lasts five to ten years and refresh it gradually."),
            ("h", "5. No differentiation"),
            ("p", "If you look like your competitors, you get overlooked. Study them, then stand apart in at least one clear way."),
        ],
    },
    {
        "slug": "website-conversion-guide",
        "title": "How to Turn Your Website Into a 24/7 Sales Machine",
        "category": "Web & SEO",
        "date": "2025-05-14",
        "date_label": "14 May 2025",
        "read": "6 min read",
        "excerpt": "Most business websites are digital brochures. Here's how to build one that brings in leads while you sleep.",
        "body": [
            ("p", "Most business websites work like digital brochures: they look fine and do very little. A website built to convert keeps bringing in leads around the clock. Here's how."),
            ("h", "1. Make the homepage instantly clear"),
            ("p", "Visitors decide in seconds whether to stay. Your headline should say what you do, who it's for and why it matters."),
            ("h", "2. Put social proof up top"),
            ("p", "A strong testimonial or a recognisable client logo near the top of the page builds trust before visitors start scrolling."),
            ("h", "3. One main call to action per page"),
            ("p", "Too many buttons cause decision paralysis. Give every page one main action you want people to take."),
            ("h", "4. Speed it up"),
            ("p", "Slow pages lose customers. Compress images, use a content delivery network and check your Core Web Vitals every month."),
            ("h", "5. Design for mobile first"),
            ("p", "Most web traffic in India is on phones. A desktop site that only 'also works' on mobile leaves customers behind."),
            ("h", "6. Be transparent"),
            ("p", "About pages, team photos and clear pricing reduce anxiety and make it easier for visitors to say yes."),
        ],
    },
]

CONTACT = {
    "label": "Contact",
    "title": "Let's work together",
    "subtitle": "Your success is our mission.",
    "body": "Ready to take your business to the next level? Get in touch today to request a custom consultation tailored to your budget and goals.",
}

# The team on the About page. Desktop shows the founder in the middle; phones show
# the founder first. To add a photo, put it in static/img/team/ and set "photo".
TEAM = [
    {
        "name": "Arin Anand",
        "role": "Founder & Creative Director",
        "photo": "img/team/arin-anand.jpg",
        "bio": (
            "Arin founded Adon Mevix and leads its creative vision. A graphic designer, performance "
            "marketer and digital strategist, he shapes every brand identity, campaign and website the "
            "studio makes, so the work looks right and also brings results."
        ),
        "focus": ["Brand identity", "Creative direction", "Performance marketing"],
    },
    {
        "name": "Shashwat Shrivastava",
        "role": "Co-Founder & CIO",
        "photo": "img/team/shashwat-shrivastava.jpg",
        "bio": (
            "Shashwat co-founded Adon Mevix and leads technology and information. He oversees the "
            "websites, apps, software and AI automation the studio builds, and the systems and data "
            "that keep client work running smoothly and securely."
        ),
        "focus": ["Websites and apps", "Software and AI", "Data and security"],
    },
    {
        "name": "Kishlay Kumar Singh",
        "role": "Marketing Lead & CFO",
        "photo": "img/team/kishlay-kumar-singh.jpg",
        "bio": (
            "Kishlay leads marketing strategy and campaign planning across every client account, and "
            "runs the studio's finances: budgets, pricing and the monthly reporting that keeps every "
            "rupee of client spend accountable."
        ),
        "focus": ["Marketing strategy", "Campaign planning", "Finance and reporting"],
    },
]

# Work samples for the Explore our Work page. Until you add some, the page shows
# placeholder slots. Put images in static/img/work/ and add one entry each:
#   {"title": "Brand identity for a cafe", "group": "design", "image": "img/work/cafe-logo.jpg",
#    "client": "Client name", "summary": "One line about the project."},
# "group" is one of: design, marketing, content, tech.
WORK: list[dict] = []
WORK_PLACEHOLDERS = 8

# Customer reviews for the Testimonials section. Only add real reviews, with the
# customer's permission. Until then the section shows placeholder cards.
#   {"quote": "What the customer said.", "name": "Customer name", "company": "Company, City"},
TESTIMONIALS: list[dict] = []
TESTIMONIAL_PLACEHOLDERS = 3

# Headings for the separate pages.
PAGES = {
    "about": {"title": "About Adon Mevix", "label": "About us",
              "intro": "A creative and digital agency for brands that want to be impossible to miss."},
    "services": {"title": "What we can help you with", "label": "Services",
                 "intro": "Sixteen services across brand, marketing, video and technology. Pick one to see what's included."},
    "work": {"title": "Explore our work", "label": "Our work",
             "intro": "Samples of the brands, campaigns, videos and websites we've made for our clients."},
    "pricing": {"title": "Pricing and packages", "label": "Pricing",
                "intro": "Clear monthly packages for social media and websites, plus add-ons when you need them."},
    "blog": {"title": "The Adon Mevix blog", "label": "Insights & ideas",
             "intro": "Practical ideas on branding, social media, websites and growth."},
    "contact": {"title": "Let's work together", "label": "Contact",
                "intro": "Ready to take your business to the next level? Tell us what you need and we'll get back to you."},
}
