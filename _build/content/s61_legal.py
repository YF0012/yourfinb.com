from lib import *

UPDATED = '<p class="muted small">Last updated: December 2026</p>'
MAIL = '<a class="ul" href="mailto:%s">%s</a>' % (EMAIL, EMAIL)


def _legal(path, title, h1, lead, description, inner):
    b = hero([('Home', '/'), (h1, '')], h1, lead, buttons=False)
    b += sec('<div class="prose" style="max-width:760px">%s%s</div>' % (UPDATED, inner))
    return page(path, title, description, '', b)


_privacy = (
    '<h2>Who we are</h2>'
    '<p>This website is operated by YourFinB LLC, a Wyoming limited liability company with its registered address at %s. '
    'Our accounting team works from our office at %s. In this policy, &ldquo;we&rdquo;, &ldquo;us&rdquo; and &ldquo;our&rdquo; mean YourFinB LLC.</p>'
    '<p>This policy explains what personal information we receive through this website and related channels, how we use it and the choices you have.</p>'

    '<h2>What we collect</h2>'
    '<ul>'
    '<li><strong>Enquiry form.</strong> The enquiry form on our contact page prepares an email in your own email client. We receive what you choose to send: '
    'typically your name, company, email address, phone number and a description of your portfolio and needs.</li>'
    '<li><strong>Emails.</strong> When you write to us, we receive your message, your email address and anything you attach.</li>'
    '<li><strong>Calendar bookings.</strong> Consultations are booked through Cal.com. When you book, Cal.com shares with us the details you enter, such as your name, '
    'email address, chosen time and any notes. Cal.com processes this information under its own privacy policy.</li>'
    '<li><strong>WhatsApp messages.</strong> If you contact us on WhatsApp, we receive your phone number, profile name and the messages you send. WhatsApp processes '
    'this information under its own terms and privacy policy.</li>'
    '</ul>'

    '<h2>Cookies and tracking</h2>'
    '<p>This website does not use advertising or analytics tracking cookies. Pages load fonts from Google Fonts, which means your browser connects to Google&rsquo;s '
    'servers and shares technical information such as your IP address when a page loads. Our hosting provider may keep standard server logs for security and '
    'operation of the site.</p>'

    '<h2>How we use your information</h2>'
    '<ul>'
    '<li>To reply to your enquiry and arrange and hold consultations.</li>'
    '<li>To prepare proposals and, if you become a client, to manage the engagement.</li>'
    '<li>To keep records needed for our business, legal and tax obligations.</li>'
    '</ul>'
    '<p>We do not sell personal information, and we do not use it for advertising.</p>'

    '<h2>How long we keep it</h2>'
    '<p>We keep enquiry and booking information for as long as needed to respond and follow up, and for a reasonable period afterwards in case you contact us again. '
    'Client records are kept for the period our engagement terms and legal obligations require. When information is no longer needed, we delete it.</p>'

    '<h2>Who we share it with</h2>'
    '<p>We share personal information only with service providers that help us run our business, such as email, calendar scheduling, messaging and website hosting '
    'providers, and only for that purpose. We may also disclose information where the law requires it. Because our team works from India and the US, your information '
    'may be processed in both countries.</p>'

    '<h2>Your rights</h2>'
    '<p>You can ask us to tell you what personal information we hold about you, to correct it or to delete it, and you can ask us to stop contacting you. Depending on '
    'where you live, you may have additional rights under local law. We will respond within a reasonable time, and we may need to confirm your identity first.</p>'

    '<h2>Security</h2>'
    '<p>We take reasonable steps to protect the information we hold. For how we handle client data during an engagement, see '
    '<a class="ul" href="/data-protection/">Data protection and confidentiality</a>. Please do not send financial documents or account credentials through the '
    'enquiry form or by unencrypted email.</p>'

    '<h2>Changes to this policy</h2>'
    '<p>We may update this policy from time to time. The date at the top shows when it was last changed.</p>'

    '<h2>Contact</h2>'
    '<p>For questions or requests about this policy, email %s or write to YourFinB LLC, %s.</p>'
) % (REG_ADDR, IN_ADDR, MAIL, REG_ADDR)

_terms = (
    '<p>These terms apply to your use of yourfinb.com, operated by YourFinB LLC, a Wyoming limited liability company with its registered address at %s. '
    'By using the site, you agree to these terms.</p>'

    '<h2>Information only</h2>'
    '<p>The content on this site, including articles, samples and checklists, is general information about accounting for US real estate. It is not accounting, tax, '
    'legal or investment advice for your situation, and it may not reflect the most recent changes in standards or law. Consult a qualified professional before acting on it.</p>'

    '<h2>No client relationship</h2>'
    '<p>Using this site, sending an enquiry, booking a call or exchanging messages with us does not create a client relationship. A client relationship begins only when '
    'both parties sign an engagement letter setting out the scope of work and fees. Until then, please do not send us confidential financial information.</p>'

    '<h2>Intellectual property</h2>'
    '<p>The text, design, logos and other content on this site belong to YourFinB LLC or are used with permission. You may view and print pages for your own reference. '
    'You may not copy, republish or use the content commercially without our written permission. Stock photographs are licensed and remain the property of their owners.</p>'

    '<h2>Links to other sites</h2>'
    '<p>This site links to services we do not control, such as Cal.com for scheduling and WhatsApp for messaging. We are not responsible for their content, '
    'availability or privacy practices. Their own terms apply when you use them.</p>'

    '<h2>Accuracy and availability</h2>'
    '<p>We aim to keep the site accurate and available, but we provide it &ldquo;as is&rdquo; without warranties of any kind, and we may change or remove content at any time.</p>'

    '<h2>Limitation of liability</h2>'
    '<p>To the extent permitted by law, YourFinB LLC is not liable for any loss or damage arising from your use of this site or reliance on its content, including '
    'indirect or consequential loss. Nothing in these terms limits liability that cannot be limited by law. Services provided to clients are governed by the '
    'relevant engagement letter, not by these terms.</p>'

    '<h2>Governing law</h2>'
    '<p>These terms are governed by the laws of the State of Wyoming, United States, without regard to its conflict of law rules.</p>'

    '<h2>Changes</h2>'
    '<p>We may update these terms from time to time. The date at the top shows when they were last changed.</p>'

    '<h2>Contact</h2>'
    '<p>Questions about these terms can be sent to %s.</p>'
) % (REG_ADDR, MAIL)

_dp = (
    '<p>Our clients give us access to their accounting systems, bank records and tenant information. This page describes how YourFinB LLC protects that information '
    'and keeps it confidential. The specific controls for each client are set out in the engagement letter.</p>'

    '<h2>Access to your systems</h2>'
    '<ul>'
    '<li><strong>Named user logins you control.</strong> We work inside your accounting platform under individual logins that you create. You can see who has access '
    'and revoke it at any time. We do not share logins between team members.</li>'
    '<li><strong>Least privilege.</strong> We ask only for the permissions the agreed scope needs. Releasing payments and controlling bank accounts stays with your team unless agreed otherwise in writing.</li>'
    '<li><strong>Your data stays in your systems.</strong> We do not move your ledgers or records out to systems you do not control. Working files are kept to what the work requires.</li>'
    '</ul>'

    '<h2>Our people</h2>'
    '<ul>'
    '<li><strong>Confidentiality agreements.</strong> Every team member signs a confidentiality agreement before working on client accounts.</li>'
    '<li><strong>Preparer and reviewer.</strong> Work is prepared by one accountant and reviewed by another, which limits the scope for undetected errors and misuse.</li>'
    '<li><strong>Access removed when it is no longer needed.</strong> When a team member leaves your account, or the engagement ends, we ask you to remove their logins '
    'and we remove our own access to shared folders and files.</li>'
    '</ul>'

    '<h2>Devices and office</h2>'
    '<ul>'
    '<li><strong>Company-managed devices.</strong> Client work is done on company-managed computers with full-disk encryption.</li>'
    '<li><strong>Multi-factor authentication.</strong> We use multi-factor authentication on our email and on client systems wherever the system supports it.</li>'
    '<li><strong>Office access.</strong> Our office in Vadodara, India is access-controlled, and client work is done from the office or on managed devices.</li>'
    '</ul>'

    '<h2>Sharing documents</h2>'
    '<ul>'
    '<li><strong>NDA before detailed conversations.</strong> We are happy to sign a non-disclosure agreement before you share detailed information about your portfolio.</li>'
    '<li><strong>A secure channel for documents.</strong> We agree a secure channel for documents with each client, such as a shared folder you control. Please never send '
    'financial documents, bank details or credentials through the enquiry form on this website.</li>'
    '</ul>'

    '<h2>End of an engagement</h2>'
    '<p>When an engagement ends, we hand back working papers as agreed, our logins to your systems are removed, and we retain only the records our engagement terms and '
    'legal obligations require.</p>'

    '<h2>Questions</h2>'
    '<p>If you would like more detail about these controls before engaging us, email %s. See also our <a class="ul" href="/privacy-policy/">privacy policy</a>.</p>'
) % MAIL


def _sitemap():
    def col(groups):
        out = ''
        for h, href, items in groups:
            out += '<h3 style="margin-top:28px"><a href="%s" style="color:inherit;text-decoration:none">%s</a></h3>' % (href, h) if href else '<h3 style="margin-top:28px">%s</h3>' % h
            if items:
                out += '<ul class="links">%s</ul>' % ''.join('<li><a href="%s">%s</a></li>' % (u, t) for u, t in items)
        return '<div>%s</div>' % out
    c1 = col([('Home', '/', None),
              ('Solutions', '/solutions/', [(h, t) for h, t, _ in SOLUTIONS]),
              ('Industries', '/industries/', [(h, t) for h, t, _ in INDUSTRIES])])
    c2 = col([('Software', '/software/', [(h, t) for h, t, _ in SOFTWARE + OTHER_SW] + [('/software/yardi/breeze-health-check/', 'Free Yardi Breeze Health Check')]),
              ('Case studies', '/case-studies/', [(CASES[k]['href'], CASES[k]['title']) for k in ('multi', 'cam', 'refi')])])
    c3 = col([('Insights', '/insights/', list(INSIGHTS) + [('/insights/sample-reporting-package/', 'Sample monthly reporting package'),
                                                         ('/insights/sample-cam-reconciliation/', 'Sample CAM reconciliation statement'),
                                                         ('/insights/month-end-close-checklist/', 'Month-end close checklist')]),
              ('Company', None, [('/about/', 'About Us'), ('/how-we-work/', 'How We Work and Pricing'), ('/contact/', 'Contact')]),
              ('Legal', None, [('/privacy-policy/', 'Privacy Policy'), ('/terms-of-use/', 'Terms of Use'),
                               ('/data-protection/', 'Data Protection and Confidentiality')])])
    b = hero([('Home', '/'), ('Sitemap', '')], 'Sitemap', 'Every page on the YourFinB website.', buttons=False)
    b += sec('<div class="cards" style="align-items:start">%s%s%s</div>' % (c1, c2, c3))
    return page('/sitemap/', 'Sitemap', 'A list of every page on the YourFinB website.', '', b)


def _404():
    b = hero([('Home', '/'), ('Page not found', '')], 'Page not found', 'The page you were looking for has moved or no longer exists.',
             buttons='<div class="btns">%s%s</div>' % (btn('Home', '/', 'green'), btn('Contact', '/contact/', 'ow')))
    return page('/404/', 'Page not found', 'The page you were looking for has moved or no longer exists.', '', b, cta=False)


PAGES = [
    _legal('/privacy-policy/', 'Privacy policy', 'Privacy policy', 'How YourFinB LLC collects, uses and protects personal information.',
           'How YourFinB LLC collects, uses and protects personal information received through this website, email, Cal.com and WhatsApp.', _privacy),
    _legal('/terms-of-use/', 'Terms of use', 'Terms of use', 'The terms that apply when you use this website.',
           'Terms of use for the YourFinB website: information only, no client relationship without an engagement letter, liability and governing law.', _terms),
    _legal('/data-protection/', 'Data protection and confidentiality', 'Data protection and confidentiality',
           'How we protect client data and keep your information confidential.',
           'How YourFinB protects client data: named logins you control, least privilege, managed devices, confidentiality agreements and secure document sharing.', _dp),
    _sitemap(),
    _404(),
]
