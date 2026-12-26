"""Generate static SEO landing pages for services, industries, and service areas."""

import html
import json
from pathlib import Path
from urllib.parse import urlencode


ROOT = Path(__file__).resolve().parent
SITE = "https://adwebcomicagency.vercel.app"
AREA_NAMES = {
    "services/landing-page-development": "Landing page development",
    "services/custom-web-application-development": "Custom web application development",
    "industries/real-estate-website-development": "Real estate websites",
    "industries/restaurant-website-development": "Restaurant websites",
    "industries/supermarket-website-development": "Supermarket websites",
    "industries/retail-ecommerce-website-development": "Retail e-commerce websites",
    "industries/interior-design-website-development": "Interior design websites",
    "industries/corporate-website-development": "Corporate websites",
    "locations/uae-website-development": "United Arab Emirates",
    "locations/dubai-website-development": "Dubai, United Arab Emirates",
    "locations/saudi-arabia-website-development": "Saudi Arabia",
    "locations/riyadh-website-development": "Riyadh, Saudi Arabia",
    "locations/jeddah-website-development": "Jeddah, Saudi Arabia",
    "locations/bahrain-website-development": "Bahrain",
    "locations/manama-website-development": "Manama, Bahrain",
}


PAGES = [
    {
        "path": "services/landing-page-development",
        "kind": "service",
        "title": "Landing Page Development for Business Campaigns | AD WEB COMIC",
        "description": "Conversion-focused landing page design and development for campaigns, services and product launches. Scope your page with an India-based, founder-led studio.",
        "eyebrow": "Campaign pages · Lead generation · Responsive development",
        "h1": "Landing page development built around one clear next step",
        "intro": "Give a campaign, service or product launch a focused page with a useful message, an intentional visitor journey and a clear enquiry action. We plan the page around your audience and campaign requirements.",
        "section_title": "A landing page should make the next step obvious",
        "section_copy": "A campaign page often has a different job from a full business website. We align the headline, supporting information, proof you can substantiate and call to action with the source of the traffic. We do not promise a conversion rate; the offer, audience, channel and follow-up all affect results.",
        "scope": ["Campaign goal and visitor journey planning", "Responsive page design and implementation", "Accessible content hierarchy and clear calls to action", "Lead form or WhatsApp enquiry path, as scoped", "Metadata, analytics event planning and launch checks"],
        "faq": [
            ("What is included in landing page development?", "Scope may include campaign discovery, page structure, responsive UI, copy placement, form or WhatsApp integration, metadata and quality checks. Content, analytics, integrations and the final number of sections are agreed in the proposal."),
            ("Can you build a landing page for an ad campaign?", "Yes. We can plan a page around a specific campaign and its target audience. Ad creative, media buying, audience targeting and campaign outcomes are outside the page build unless separately included in writing."),
            ("Do you guarantee more leads or conversions?", "No. We can make the page clear, responsive and measurable when tracking is configured, but outcomes depend on the offer, traffic quality, competition, follow-up and many other factors."),
        ],
        "service": "landing-page",
        "industry": "Other",
        "country": "",
        "portfolio": "https://www.nylainteriors.in/",
        "portfolio_name": "Nyla Interiors",
        "portfolio_note": "a live example of a focused business website; its published content should be reviewed directly",
    },
    {
        "path": "services/custom-web-application-development",
        "kind": "service",
        "title": "Custom Web Application Development | AD WEB COMIC Agency",
        "description": "Plan a custom web application around your team's users, workflows, data and integrations with an India-based founder-led development studio.",
        "eyebrow": "Custom software · Browser-based tools · Workflow design",
        "h1": "Custom web applications for the way your team works",
        "intro": "Turn a defined business workflow into a browser-based tool designed for its users. We begin with the process, roles, data and integrations, then agree a maintainable scope before development.",
        "section_title": "Start with the workflow—not a feature checklist",
        "section_copy": "A useful application reflects real users, permissions, exceptions and operational constraints. Discovery clarifies what the application must do, what data it handles, which systems it connects to and what should happen when a service is unavailable. Security, hosting and maintenance responsibilities are explicitly scoped.",
        "scope": ["User roles, tasks and workflow discovery", "Information architecture and application interface", "Frontend and backend implementation appropriate to the brief", "API and third-party integration feasibility", "Testing, deployment planning and agreed handover documentation"],
        "faq": [
            ("What types of custom web applications can you build?", "Possible projects include internal dashboards, customer portals, workflow tools and web-based operational systems. Feasibility depends on the requirements, integrations, data and maintenance plan; we define a specific scope before recommending an approach."),
            ("How do you handle application security?", "Security requirements are discussed during discovery and depend on the data, users, hosting and integrations involved. The proposal should define authentication, access controls, data handling, testing and ongoing maintenance responsibilities; no system can be described as secure without an agreed threat and operating context."),
            ("Can a web application connect to our existing tools?", "Potentially. We review the available APIs, provider terms, access and data flows before confirming an integration. Third-party availability, fees and approvals remain subject to the relevant provider."),
        ],
        "service": "web-application",
        "industry": "Corporate / professional services",
        "country": "",
        "portfolio": "https://globalbestuae.com/",
        "portfolio_name": "Global Best UAE",
        "portfolio_note": "a live public business website, not a claim that it is a custom web application",
    },
    {
        "path": "industries/real-estate-website-development",
        "kind": "industry",
        "title": "Real Estate Website Development for Property Businesses | AD WEB COMIC",
        "description": "Real estate website design for property businesses: present listings, locations, project details and enquiry paths in a responsive experience.",
        "eyebrow": "Property websites · Listings · Enquiry journeys",
        "h1": "Real estate websites that make property information easier to explore",
        "intro": "Help prospective buyers, tenants or investors find relevant property information and contact your team. We plan real estate websites around the way your inventory, locations and enquiries are managed.",
        "section_title": "Organize listings around the questions people ask",
        "section_copy": "Property pages need more than attractive photography. Visitors often compare location, type, size, availability and project details before they enquire. We map the information your team can maintain and decide whether listing management, maps, filters or portal feeds belong in the agreed scope.",
        "scope": ["Property and project information architecture", "Listing cards and property detail page patterns", "Location, amenities and image presentation", "Viewing request or sales enquiry paths", "Optional listing CMS and external feed feasibility review"],
        "faq": [
            ("Can you build a property listing website?", "Yes. We can scope listing pages, property details, enquiry paths and content management based on how your team updates inventory. Search filters, map features and portal integrations depend on data and API availability."),
            ("Can listings be updated by our staff?", "A content management option can be considered so authorized staff can maintain listings. The right setup depends on inventory volume, approval workflow, platform and whether an existing property system needs to remain the source of truth."),
            ("Can you integrate property portals or a CRM?", "Possibly, after reviewing the portal or CRM documentation, available APIs, account permissions and data rules. Integrations are quoted separately when they add scope or depend on a third-party provider."),
        ],
        "service": "business-website",
        "industry": "Real estate",
        "country": "",
        "portfolio": "",
        "portfolio_name": "",
        "portfolio_note": "",
    },
    {
        "path": "industries/restaurant-website-development",
        "kind": "industry",
        "title": "Restaurant Website Design & Development | AD WEB COMIC",
        "description": "Restaurant website development for menus, location details, reservations and customer enquiries. Plan a fast, mobile-first restaurant site.",
        "eyebrow": "Restaurant websites · Menus · Reservations",
        "h1": "Restaurant websites that help guests decide where to eat",
        "intro": "Make your menu, opening information, location and booking or ordering options easy to find on a phone. We build restaurant websites around the guest journey and the tools your team already uses.",
        "section_title": "Put essential guest information within easy reach",
        "section_copy": "Visitors need current menus, accurate hours, clear location details and a reliable way to reserve or order. We identify which information your team can maintain and whether booking, delivery or payment providers can be linked or integrated within the agreed project.",
        "scope": ["Mobile-friendly menu and food content structure", "Location, opening hours and contact information", "Reservation or ordering links and integration planning", "Accessible design for common mobile tasks", "Local SEO foundations and launch quality checks"],
        "faq": [
            ("Can the restaurant website include a digital menu?", "Yes. Menus can be presented as accessible page content, with categories and details that are easier to read on mobile than an image-only menu. Content update responsibilities and dietary information should be confirmed with the restaurant."),
            ("Can customers book a table or order online?", "A website can link to your existing booking or delivery service, or an integration can be assessed if the provider supports it. Provider fees, availability and account approval are separate from development."),
            ("Can we update opening hours and menu items ourselves?", "We can scope a content management approach for updates. The choice depends on update frequency, staff workflow and the platform; the proposal will state what editors can change and what support is included."),
        ],
        "service": "business-website",
        "industry": "Restaurant / hospitality",
        "country": "",
        "portfolio": "",
        "portfolio_name": "",
        "portfolio_note": "",
    },
    {
        "path": "industries/supermarket-website-development",
        "kind": "industry",
        "title": "Supermarket & Grocery Website Development | AD WEB COMIC",
        "description": "Supermarket website development for store locations, catalogues and online grocery options, with integrations scoped to real inventory operations.",
        "eyebrow": "Supermarket websites · Grocery catalogues · Retail",
        "h1": "Supermarket websites built around store and shopping information",
        "intro": "Give shoppers a clear way to find your branches, browse key categories and understand available shopping or delivery options. We scope supermarket websites around the catalogue and systems your operations can support.",
        "section_title": "Match the online catalogue to the way stores operate",
        "section_copy": "A product catalogue is useful only when its availability, prices and fulfillment information can be kept accurate. We define whether your site needs store information, featured categories, a request flow or full e-commerce, and identify any inventory, delivery or payment dependencies before quoting.",
        "scope": ["Branch pages, hours and service area details", "Product and category discovery patterns", "Online order and delivery feasibility planning", "Inventory and point-of-sale integration review", "Mobile performance and catalogue content foundations"],
        "faq": [
            ("Can you build an online grocery store?", "We can scope an online storefront, product categories, cart and checkout. Product data, inventory accuracy, delivery operations, payment provider eligibility and the selected platform all affect the final solution."),
            ("Can the website show live stock across branches?", "Live branch-level availability requires a reliable inventory source and a supported integration. We assess the source system and API before making any commitment; manual or delayed stock updates may be more appropriate for some businesses."),
            ("Can customers choose delivery or store pickup?", "Delivery and pickup rules can be planned into the shopping journey where the platform and fulfillment process support them. Service areas, cut-off times, fees and operational ownership must be supplied and confirmed by the business."),
        ],
        "service": "ecommerce",
        "industry": "Supermarket / grocery",
        "country": "",
        "portfolio": "https://welcomemart.shop/",
        "portfolio_name": "Welcome Mart",
        "portfolio_note": "a live retail storefront to review; its current platform and exact scope should be verified on the site",
    },
    {
        "path": "industries/retail-ecommerce-website-development",
        "kind": "industry",
        "title": "Retail E-commerce Website Development | AD WEB COMIC",
        "description": "Retail e-commerce website development for product catalogues, variants, mobile shopping, checkout and fulfillment workflows.",
        "eyebrow": "Retail websites · E-commerce · Product discovery",
        "h1": "Retail e-commerce websites shaped around your products and operations",
        "intro": "Make products easier to discover and buying steps easier to understand. We plan retail storefronts around your catalogue, fulfillment model, payment options and how your team will manage orders.",
        "section_title": "A storefront needs to work for customers and staff",
        "section_copy": "Catalogue structure, product variants, stock, shipping and checkout all affect how an online store works in practice. We review those requirements with you and select a suitable platform and integration scope rather than assuming a generic store setup fits every retailer.",
        "scope": ["Product, category, variant and search planning", "Responsive storefront and checkout experience", "Payment, shipping and tax integration assessment", "Order management and catalogue workflow discussion", "Product metadata and performance-conscious implementation"],
        "faq": [
            ("What is included in a retail e-commerce build?", "A project may include storefront design, product and category patterns, cart and checkout setup, payment and shipping integration planning, testing and handover. Catalogue size, content, integrations and platform determine the final scope."),
            ("Can you migrate products from our current store?", "Migration can be assessed after reviewing the current platform, export formats, product data quality, images, variants and redirect requirements. Data cleanup and migration are separately scoped when needed."),
            ("Are payment gateway fees included in your quote?", "No. Provider charges, transaction fees, settlement terms and account approval are set by the payment provider. Development fees and any integration work are clarified separately in the proposal."),
        ],
        "service": "ecommerce",
        "industry": "Retail / e-commerce",
        "country": "",
        "portfolio": "https://www.demir.co.in/",
        "portfolio_name": "Demir",
        "portfolio_note": "a live retail brand website; visit it to review its current public experience",
    },
    {
        "path": "industries/interior-design-website-development",
        "kind": "industry",
        "title": "Interior Design Website Design & Development | AD WEB COMIC",
        "description": "Interior design website development for studio portfolios, project galleries, service pages and consultation enquiries.",
        "eyebrow": "Interior design websites · Portfolios · Enquiries",
        "h1": "Interior design websites that let your projects speak clearly",
        "intro": "Present your studio, services and completed spaces with a visual portfolio that works across screens. We plan image-led websites around your project stories, ideal clients and consultation process.",
        "section_title": "Build a portfolio people can browse and understand",
        "section_copy": "Strong project photography deserves a thoughtful context. We organize work by project or service, make studio information easy to find and add enquiry paths that help prospective clients take the next step. The portfolio structure should remain maintainable as new projects are added.",
        "scope": ["Project portfolio and gallery information architecture", "Responsive image presentation and alt text planning", "Studio, services and project-detail pages", "Consultation enquiry and contact paths", "Content management and image optimization options"],
        "faq": [
            ("Can you create a portfolio website for an interior design studio?", "Yes. We can plan a portfolio with project categories, image galleries, service information and consultation enquiries. The studio supplies approved images, project details and usage permissions."),
            ("How should project photographs be prepared?", "Use high-quality images you have permission to publish, with consistent crops where possible and descriptive context. We can agree image dimensions and optimization during the build; the client should confirm photographer and client usage rights."),
            ("Can the team add new projects after launch?", "A content management workflow can be included if it fits the budget and platform. The project scope will define how staff add images and text, any editor training and whether ongoing updates are part of a support plan."),
        ],
        "service": "business-website",
        "industry": "Interior design",
        "country": "",
        "portfolio": "https://www.nylainteriors.in/",
        "portfolio_name": "Nyla Interiors",
        "portfolio_note": "a live interiors website to explore; review its current public portfolio directly",
    },
    {
        "path": "industries/corporate-website-development",
        "kind": "industry",
        "title": "Corporate Website Design & Development | AD WEB COMIC",
        "description": "Corporate website development for clear service information, company profiles, recruitment and qualified business enquiries.",
        "eyebrow": "Corporate websites · Business services · B2B",
        "h1": "Corporate websites that make your business easier to understand",
        "intro": "Organize your company story, services and contact information so customers, partners and candidates can find what they need. We design corporate websites around your audiences and internal review process.",
        "section_title": "Turn complex business information into a clear structure",
        "section_copy": "Corporate websites often serve multiple audiences with different questions. Discovery helps prioritize service pages, company information, case studies, careers and enquiry paths, while content owners and approval steps are agreed before implementation.",
        "scope": ["Audience and service-page information architecture", "Company, capability and leadership content patterns", "Accessible responsive page templates", "Enquiry, recruitment or partner contact paths", "SEO metadata, redirects and launch planning"],
        "faq": [
            ("What pages does a corporate website usually need?", "Common pages include company information, services, industries, case studies, careers, contact and policy content. The sitemap should reflect your audiences and available approved content rather than follow a fixed template."),
            ("Can you redesign an existing corporate website?", "Yes. We can review the current structure, content, platform, redirects and technical constraints, then recommend a rebuild or focused improvements. Access and migration requirements are established during discovery."),
            ("Can the website be bilingual?", "A multilingual build can be scoped with language-specific content, metadata, navigation and right-to-left layout where required. The organization should provide or approve professional translations; language support and translation services are distinct deliverables."),
        ],
        "service": "business-website",
        "industry": "Corporate / professional services",
        "country": "",
        "portfolio": "https://globalbestuae.com/",
        "portfolio_name": "Global Best UAE",
        "portfolio_note": "a live business website to review, without implying a particular feature set",
    },
    {
        "path": "locations/uae-website-development",
        "kind": "location",
        "title": "Website Development for UAE Businesses | AD WEB COMIC",
        "description": "India-based website development for UAE businesses. Plan a responsive website or e-commerce store with direct founder communication and a scoped quote.",
        "eyebrow": "Remote website development · United Arab Emirates",
        "h1": "Website development for UAE businesses, delivered remotely from India",
        "intro": "Work directly with an India-based, founder-led studio on a business website, online store or custom web project. We collaborate remotely with UAE businesses and agree the scope, schedule and working arrangements before development.",
        "section_title": "A remote project should feel clear from the start",
        "section_copy": "Discovery establishes your audience, service area, preferred language, content and integrations. We plan the page structure and quote in the currency you request, without publishing invented local package rates or suggesting that the agency has a UAE office.",
        "scope": ["Business website and service-page planning", "E-commerce catalogue and payment feasibility", "English and Arabic content/RTL requirements discussion", "AED quotation preference, with final project scope agreed in writing", "Remote reviews, milestones and handover planning"],
        "faq": [
            ("Does AD WEB COMIC Agency have an office in the UAE?", "No. AD WEB COMIC Agency is based in Ulliyeri, Kozhikode, Kerala, India. Suitable UAE projects are handled remotely; no UAE office or local in-person availability is claimed."),
            ("Can you build an Arabic and English website for a UAE business?", "A bilingual website with Arabic right-to-left layouts can be scoped. The client should supply or approve final Arabic and English content; translation, review and language-specific SEO responsibilities are agreed before work starts."),
            ("Can I receive a website quote in AED?", "Yes, you can request AED as your preferred quotation currency. Published starting prices are in INR; the final UAE project quotation is prepared after requirements and scope are understood."),
        ],
        "service": "business-website",
        "industry": "Other",
        "country": "AE",
        "portfolio": "https://globalbestuae.com/",
        "portfolio_name": "Global Best UAE",
        "portfolio_note": "a public website serving a UAE audience; visit the live site to review its current content",
    },
    {
        "path": "locations/dubai-website-development",
        "kind": "location",
        "title": "Website Development Company for Dubai Businesses | AD WEB COMIC",
        "description": "Remote website design and development for businesses in Dubai from an India-based studio. Plan a clear, responsive site and request an AED quote.",
        "eyebrow": "Remote website development · Dubai, UAE",
        "h1": "A remote website development partner for businesses in Dubai",
        "intro": "Plan a business website, e-commerce storefront or campaign page with a founder-led studio based in India. We work remotely with Dubai businesses and make project ownership, reviews and deliverables clear from the outset.",
        "section_title": "Build for the customer journey your Dubai business needs",
        "section_copy": "A service company, retailer and hospitality business need different information and enquiry paths. We map your audience, language needs and existing systems before selecting a platform or proposing integrations. The studio is not physically located in Dubai.",
        "scope": ["Service, company and contact page planning", "Retail storefront and checkout feasibility", "Mobile-first design and technical SEO foundations", "English and Arabic content structure discussion", "Remote project milestones and AED quotation preference"],
        "faq": [
            ("Is the agency physically located in Dubai?", "No. The studio is based in Ulliyeri, Kozhikode, Kerala, India. Work with Dubai businesses is remote and project suitability is confirmed during discovery."),
            ("Can you design a Dubai business website for local customers?", "We can structure the website around the audience, locations, services and contact routes you provide. Local market details, business claims, licensing and regulated content must be supplied and approved by the business."),
            ("Can you quote in AED and support Arabic RTL?", "You can request a quotation in AED and discuss Arabic right-to-left support. The final currency, language content, translation review and scope are confirmed in the written proposal."),
        ],
        "service": "business-website",
        "industry": "Other",
        "country": "AE",
        "portfolio": "https://globalbestuae.com/",
        "portfolio_name": "Global Best UAE",
        "portfolio_note": "a live UAE-facing business site; its current content is available to review directly",
    },
    {
        "path": "locations/saudi-arabia-website-development",
        "kind": "location",
        "title": "Website Development for Saudi Arabian Businesses | AD WEB COMIC",
        "description": "Remote website development for companies in Saudi Arabia from an India-based studio. Scope responsive business websites, e-commerce and Arabic RTL needs.",
        "eyebrow": "Remote website development · Saudi Arabia",
        "h1": "Website development for Saudi businesses, with a remote India-based partner",
        "intro": "Plan a website for your Saudi audience with an independent, founder-led studio in India. Project communication, language needs, time-zone expectations and delivery milestones are discussed before work begins.",
        "section_title": "Plan language, content and integrations together",
        "section_copy": "Arabic-first and bilingual experiences need more than translating headings: page structure, right-to-left layout, navigation and metadata should be considered together. We scope the website and its content responsibilities with your team, without claiming a Saudi office or unsupported local market credentials.",
        "scope": ["Business and service website discovery", "Arabic RTL and bilingual requirements planning", "E-commerce and payment-provider feasibility", "SAR quotation preference with scope-based pricing", "Remote milestone reviews and launch handover"],
        "faq": [
            ("Does the agency have an office in Saudi Arabia?", "No. AD WEB COMIC Agency is based in Ulliyeri, Kozhikode, Kerala, India. Saudi client projects are delivered remotely where requirements and communication are a suitable fit."),
            ("Can you make an Arabic-first website for Saudi customers?", "Arabic-first or bilingual experiences can be scoped, including right-to-left layout and language-specific page metadata. The client should provide or approve final Arabic content and any regulated business information."),
            ("Can I request pricing in SAR?", "You may request SAR as your preferred quotation currency. Published starting prices are in INR; Saudi project fees are determined after discovery and documented scope."),
        ],
        "service": "business-website",
        "industry": "Other",
        "country": "SA",
        "portfolio": "",
        "portfolio_name": "",
        "portfolio_note": "",
    },
    {
        "path": "locations/riyadh-website-development",
        "kind": "location",
        "title": "Website Development for Riyadh Businesses | AD WEB COMIC",
        "description": "Remote website design and development for Riyadh businesses. Work directly with an India-based founder-led studio and scope Arabic or bilingual needs.",
        "eyebrow": "Remote website development · Riyadh, Saudi Arabia",
        "h1": "A remote web development partner for businesses in Riyadh",
        "intro": "Work directly with an India-based studio on a business site, service website or online store for your Riyadh audience. We agree your content, languages, technical requirements and review process before development.",
        "section_title": "Give customers in Riyadh a clear path to your business",
        "section_copy": "Your website should explain what you offer, who you serve and how customers can reach you. We shape pages around your actual services and contact channels, and discuss Arabic content, right-to-left layouts and integrations during discovery.",
        "scope": ["Company and service information structure", "Arabic-first and bilingual page requirements", "Lead enquiry and WhatsApp contact options", "Mobile layout and crawlable technical foundations", "Remote reviews and SAR quote preference"],
        "faq": [
            ("Do you have a Riyadh office or local team?", "No. The agency is based in Ulliyeri, Kozhikode, Kerala, India, and works remotely with suitable Riyadh projects. No local office is represented."),
            ("Can you build an Arabic website for our Riyadh business?", "Arabic RTL implementation can be included in the scope. Your business should supply or approve the Arabic content, service-area details and any legal or regulated statements."),
            ("Can we discuss a SAR project quotation?", "Yes. Tell us SAR is your preferred currency. The project quote is prepared after understanding the requirements; published website starting prices are currently in INR."),
        ],
        "service": "business-website",
        "industry": "Other",
        "country": "SA",
        "portfolio": "",
        "portfolio_name": "",
        "portfolio_note": "",
    },
    {
        "path": "locations/jeddah-website-development",
        "kind": "location",
        "title": "Website Development for Jeddah Businesses | AD WEB COMIC",
        "description": "Responsive websites and online stores for Jeddah businesses, developed remotely by an India-based founder-led studio.",
        "eyebrow": "Remote website development · Jeddah, Saudi Arabia",
        "h1": "Website development for businesses serving customers in Jeddah",
        "intro": "A website project can be managed remotely with direct founder communication, agreed reviews and a clear scope. We work with Jeddah businesses to plan service websites, landing pages and online stores around their real customer journeys.",
        "section_title": "Make your services and contact options easy to understand",
        "section_copy": "We begin with your customers' needs, the information your team can maintain and the action visitors should take. Language, local content, payment providers and third-party tools are reviewed as project requirements, not assumed in advance.",
        "scope": ["Responsive business and service pages", "Arabic RTL and bilingual site planning", "Storefront and payment integration assessment", "Accessible enquiry routes and clear page structure", "Remote project reviews and SAR quote preference"],
        "faq": [
            ("Is AD WEB COMIC Agency based in Jeddah?", "No. The studio is based in Ulliyeri, Kozhikode, Kerala, India. Projects for Jeddah businesses are remote and accepted based on project fit."),
            ("Can the site support Arabic and English?", "Yes, bilingual content and right-to-left layout can be scoped. The business should provide or approve the final language content and any location-specific claims."),
            ("How is the project price set for Jeddah?", "We quote based on pages, design, content, functionality and integrations. SAR can be requested as the preferred quotation currency; public website starting prices are in INR."),
        ],
        "service": "business-website",
        "industry": "Other",
        "country": "SA",
        "portfolio": "",
        "portfolio_name": "",
        "portfolio_note": "",
    },
    {
        "path": "locations/bahrain-website-development",
        "kind": "location",
        "title": "Website Development for Bahrain Businesses | AD WEB COMIC",
        "description": "Remote website development for Bahrain businesses from an India-based studio. Plan mobile-first websites, e-commerce and Arabic RTL requirements.",
        "eyebrow": "Remote website development · Bahrain",
        "h1": "Website development for Bahrain businesses, delivered remotely",
        "intro": "Work directly with an independent development studio in India on your business website, landing page or online store. We agree communication, content, technology and milestones before starting your project.",
        "section_title": "A scoped website for your Bahrain audience",
        "section_copy": "Discovery covers your customers, service areas, languages and existing systems. Arabic and English layouts can be planned together; any Bahrain-specific business information and translated content must be reviewed and approved by your organization.",
        "scope": ["Business website structure and responsive design", "Arabic RTL and bilingual site requirements", "E-commerce platform and payment assessment", "BHD quotation preference and written scope", "Remote reviews, handover and agreed support terms"],
        "faq": [
            ("Does the studio have an office in Bahrain?", "No. AD WEB COMIC Agency is based in Ulliyeri, Kozhikode, Kerala, India. Work with Bahrain businesses is handled remotely; no Bahrain office or local meeting availability is claimed."),
            ("Can you build a bilingual website for Bahrain?", "A bilingual English and Arabic site can be scoped with language-specific content and RTL layout. Translation and final content approval should be provided or approved by the client."),
            ("Can you quote in BHD?", "You can request BHD as your preferred quotation currency. Published package starting prices are in INR and final project fees depend on the agreed scope."),
        ],
        "service": "business-website",
        "industry": "Other",
        "country": "BH",
        "portfolio": "",
        "portfolio_name": "",
        "portfolio_note": "",
    },
    {
        "path": "locations/manama-website-development",
        "kind": "location",
        "title": "Website Development for Manama Businesses | AD WEB COMIC",
        "description": "Website design and development for businesses in Manama, delivered remotely from India with direct founder communication and a scoped quote.",
        "eyebrow": "Remote website development · Manama, Bahrain",
        "h1": "A remote website development partner for businesses in Manama",
        "intro": "Plan a responsive business website or e-commerce project with a founder-led studio based in India. We coordinate discovery and reviews remotely and define language, integrations, responsibilities and milestones before development.",
        "section_title": "Make your Manama business easy to find and understand",
        "section_copy": "We structure your pages around the services you offer, the customers you want to reach and the action you want visitors to take. Arabic RTL and English content can be planned together; local claims, translations and regulated information need approval from your business.",
        "scope": ["Company, service and contact information planning", "Arabic/English content and RTL layout discussion", "Mobile-first page and enquiry design", "Payment or booking integration feasibility", "Remote reviews and BHD quote preference"],
        "faq": [
            ("Is your agency based in Manama?", "No. AD WEB COMIC Agency is based in Ulliyeri, Kozhikode, Kerala, India. We work remotely with suitable projects in Manama and do not claim a Bahrain office."),
            ("Can I request Arabic RTL design for a Manama business?", "Yes. Arabic right-to-left layout and bilingual page structure can be included in the scope. Final Arabic content should be supplied or approved by your business."),
            ("How do you quote a project in Bahrain?", "Share your requirements and request BHD as your preferred quote currency. Final pricing is project-specific; the public website package starting prices are in INR."),
        ],
        "service": "business-website",
        "industry": "Other",
        "country": "BH",
        "portfolio": "",
        "portfolio_name": "",
        "portfolio_note": "",
    },
]


def build_page(page):
    canonical = SITE + "/" + page["path"] + "/"
    area = page.get("area", AREA_NAMES.get(page["path"], "India and GCC"))
    served_area = area if page["kind"] == "location" else [
        "India", "United Arab Emirates", "Saudi Arabia", "Bahrain"
    ]
    request_params = {"service": page["service"]}
    if page["country"]:
        request_params["country"] = page["country"]
    if page["kind"] == "industry":
        request_params["industry"] = page["industry"]
    request_url = "/?" + urlencode(request_params) + "#contact"
    escape = html.escape

    faq_entities = []
    faq_markup = []
    for question, answer in page["faq"]:
        faq_entities.append({
            "@type": "Question",
            "name": question,
            "acceptedAnswer": {"@type": "Answer", "text": answer},
        })
        faq_markup.append(
            '<details><summary>{}</summary><p>{}</p></details>'.format(
                escape(question), escape(answer)
            )
        )

    structured_data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": SITE + "/#organization",
                "name": "AD WEB COMIC Agency",
                "url": SITE + "/",
                "founder": {"@type": "Person", "name": "Muhammed Adnan"},
            },
            {
                "@type": "Service",
                "@id": canonical + "#service",
                "name": page["title"].split("|")[0].strip(),
                "serviceType": page["eyebrow"],
                "provider": {"@id": SITE + "/#organization"},
                "areaServed": served_area,
                "url": canonical,
            },
            {
                "@type": "FAQPage",
                "@id": canonical + "#faq",
                "mainEntity": faq_entities,
            },
        ],
    }

    portfolio = ""
    if page["portfolio"]:
        portfolio = (
            '<p>Relevant public project: <a href="{url}" target="_blank" rel="noopener noreferrer">'
            '{name}</a> — {note}. This link is a reference, not a claim that the project had '
            'the same scope as yours.</p>'
        ).format(
            url=escape(page["portfolio"]),
            name=escape(page["portfolio_name"]),
            note=escape(page["portfolio_note"]),
        )

    items = "".join("<li>{}</li>".format(escape(item)) for item in page["scope"])
    breadcrumb = [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": page["title"].split("|")[0].strip(), "item": canonical},
    ]
    structured_data["@graph"].append({"@type": "BreadcrumbList", "itemListElement": breadcrumb})

    return """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#0c0c0b">
  <meta name="description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{canonical}">
  <link rel="canonical" href="{canonical}">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/site.css">
  <script type="application/ld+json">{schema}</script>
  <script src="/site.js" defer></script>
  <title>{title}</title>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <div class="topline">India-based · Founder-led · Remote projects across India and the GCC</div>
  <header class="site-header"><div class="wrap nav">
    <a class="brand" href="/" aria-label="AD WEB COMIC Agency home"><strong>AD WEB COMIC</strong><small>Independent website development studio</small></a>
    <nav class="nav-links desktop-nav" aria-label="Main navigation"><a href="/#work">Work</a><a href="/#services">Services</a><a href="/#industries">Industries</a><a href="/#coverage">Service areas</a></nav>
    <a class="nav-cta" href="{request_url}">Discuss a project ↗</a>
    <details class="mobile-menu"><summary>Menu</summary><nav class="nav-links" aria-label="Mobile navigation"><a href="/#work">Work</a><a href="/#services">Services</a><a href="/#industries">Industries</a><a href="/#coverage">Service areas</a><a href="/ar/" lang="ar">العربية</a></nav></details>
  </div></header>
  <main id="main">
    <nav class="wrap breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> / <span>{kind_label}</span> / <span aria-current="page">{area}</span></nav>
    <section class="hero"><div class="wrap">
      <p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p class="hero-copy">{intro}</p>
      <div class="hero-actions"><a class="button" href="{request_url}">Discuss your requirements ↗</a><a class="button secondary" href="/#work">Review selected work</a></div>
      <p class="hero-note">AD WEB COMIC Agency is based in Ulliyeri, Kozhikode, Kerala, India. International engagements are handled remotely.</p>
    </div></section>
    <section class="section"><div class="wrap split">
      <div><p class="section-label">A considered approach</p><h2>{section_title}</h2></div>
      <div class="split-copy"><p>{section_copy}</p>{portfolio}</div>
    </div></section>
    <section class="section services-section"><div class="wrap">
      <div class="section-head"><div><p class="section-label">Possible project scope</p><h2>Agree the deliverables <em>before development.</em></h2></div><p>{scope_intro}</p></div>
      <ul class="deliverables">{items}</ul>
      <p class="fine-print">Scope, platform, content responsibilities, schedule, third-party fees and post-launch support are confirmed in the written proposal. No ranking, sales or performance result is guaranteed.</p>
    </div></section>
    <section class="section"><div class="wrap split">
      <div><p class="section-label">Frequently asked questions</p><h2>Clear answers for <em>{area}.</em></h2></div>
      <div class="faq-list">{faqs}</div>
    </div></section>
    <section class="section"><div class="wrap contact">
      <p class="section-label">Start a conversation</p><h2>Share your brief. <em>We’ll scope the next step.</em></h2>
      <p class="contact-copy">Tell us about your business, requirements, budget and intended launch. The enquiry form opens a prepared WhatsApp message; it does not submit your information to this site.</p>
      <div class="hero-actions"><a class="button" href="{request_url}">Request a project conversation ↗</a><a class="button secondary" href="https://wa.me/919656778508?text=Hello%2C%20I%27d%20like%20to%20discuss%20a%20website%20project">Message on WhatsApp ↗</a></div>
    </div></section>
  </main>
  <footer class="footer"><div class="wrap footer-inner">
    <a class="brand" href="/"><strong>AD WEB COMIC</strong><small>Independent website development studio</small></a>
    <nav class="footer-links" aria-label="Footer navigation"><a href="/#services">Services</a><a href="/#industries">Industries</a><a href="/#coverage">Service areas</a><a href="/pricing">Packages</a><a href="/ar/" lang="ar">العربية</a></nav>
    <div class="footer-meta">India-based · Ulliyeri, Kozhikode, Kerala · MSME-KL-08-0101744</div>
  </div></footer>
</body>
</html>
""".format(
        description=escape(page["description"]),
        title=escape(page["title"]),
        canonical=escape(canonical),
        schema=json.dumps(structured_data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c"),
        request_url=escape(request_url, quote=True),
        kind_label=escape(page["kind"].title()),
        area=escape(area),
        eyebrow=escape(page["eyebrow"]),
        h1=escape(page["h1"]),
        intro=escape(page["intro"]),
        section_title=escape(page["section_title"]),
        section_copy=escape(page["section_copy"]),
        portfolio=portfolio,
        scope_intro=escape("The final deliverables depend on your brief, platform, content readiness and integration requirements."),
        items=items,
        faqs="".join(faq_markup),
    )


def main():
    for page in PAGES:
        output = ROOT / page["path"] / "index.html"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(build_page(page), encoding="utf-8", newline="\n")
        print("Generated {}".format(output.relative_to(ROOT)))


if __name__ == "__main__":
    main()
