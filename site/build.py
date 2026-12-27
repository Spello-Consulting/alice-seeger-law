#!/usr/bin/env python3
"""Builds the static site into site/dist. Usage: python3 site/build.py"""
import json, os, shutil
from pathlib import Path
import art

HERE = Path(__file__).parent
OUT = HERE / 'dist'
PREVIEW = os.environ.get('SITE_LIVE') != '1'  # Set SITE_LIVE=1 to let search engines index the site.

NAV = [('estate-planning', 'Estate planning'), ('small-business', 'Small business'), ('parents', 'For parents'),
       ('why-plan', 'Why plan'), ('pricing', 'Pricing'), ('first-meeting', 'First meeting'), ('about', 'About')]
LEGAL = '''<p>The information on this site is general and is not legal advice for your situation. Contacting me does not by itself create an attorney-client relationship; that begins when we both sign a written agreement. Please don’t send confidential details until then.</p>'''

def page(slug, title, desc, body, extra=''):
    links = ''.join(f'<a href="{s}.html"{" aria-current=page" if s == slug else ""}>{t}</a>' for s, t in NAV)
    robots = '<meta name="robots" content="noindex,nofollow">' if PREVIEW else ''
    (OUT / f'{slug}.html').write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<meta name="theme-color" content="#10363b">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link rel="icon" href="assets/icon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/young-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">
<script>document.documentElement.classList.add('js')</script>{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="index.html"><b>Alice Seeger</b><span>Attorney, West Linn, Oregon</span></a>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Main">{links}<a class="btn" href="contact.html">Contact Alice</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<div class="fg">
<div><b class="n">Alice Seeger</b><p>Estate planning and small business representation in West Linn, Oregon.</p></div>
<ul><li><a href="estate-planning.html">Estate planning</a></li><li><a href="small-business.html">Small business</a></li><li><a href="parents.html">For parents</a></li><li><a href="why-plan.html">Why plan</a></li></ul>
<ul><li><a href="pricing.html">Pricing</a></li><li><a href="first-meeting.html">First meeting</a></li><li><a href="about.html">About</a></li><li><a href="contact.html">Contact</a></li></ul>
<ul><li><a href="tel:+15036992672">(503) 699-2672</a> office</li><li><a href="tel:+15033175023">(503) 317-5023</a> cell</li><li><a href="mailto:alice@aseegerlaw.com">alice@aseegerlaw.com</a></li><li>P.O. Box 573<br>West Linn, OR 97068</li></ul>
</div>
<div class="legal">{LEGAL}</div>
</div></footer>
<script src="assets/site.js"></script>
</body>
</html>
''', encoding='utf-8')

def head(h1, lead, pic=''):
    return f'''<section class="ph dark"><div class="wrap{'' if pic else ' one'}"><div><h1>{h1}</h1><p class="lead">{lead}</p></div>{pic}</div>{art.ridge()}</section>'''

def cta(h='The first hour is free.', p='Call or email, tell me a little about what you need, and we’ll find a time and place that suits you.'):
    return f'''<section class="band peach cta"><div class="wrap"><h2>{h}</h2><p class="lead">{p}</p><div class="btns"><a class="btn" style="background:var(--pine);color:#fff" href="tel:+15036992672">Call (503) 699-2672</a><a class="btn ghost" style="color:var(--pine)" href="mailto:alice@aseegerlaw.com">Email Alice</a></div></div></section>'''

def radios(name, legend, opts, fid='', hidden=False):
    o = ''.join(f'<label><input type="radio" name="{name}" value="{v}"{" checked" if i == 0 else ""}>{t}</label>' for i, (v, t) in enumerate(opts))
    return f'<fieldset{f" id={fid}" if fid else ""}{" hidden" if hidden else ""}><legend>{legend}</legend><div class="opts">{o}</div></fieldset>'

HEIRS = f'''<section class="band dark" id="without-a-will"><div class="wrap">
<div class="head"><h2>No will? Oregon has already decided who gets what.</h2><p class="lead">State law sets the shares, with almost no exceptions for your circumstances. Answer a couple of questions to see the general rule for a family like yours.</p></div>
<div class="tool"><form id="heirs">
{radios('status', 'Which describes you?', [('partner', 'Living with a partner, not married'), ('married', 'Married or in a registered domestic partnership'), ('single', 'Single, divorced or widowed')])}
{radios('mkids', 'Do you have children?', [('other', 'Yes, at least one from another relationship'), ('shared', 'Yes, all with my current spouse'), ('none', 'No')], 'q-mkids', True)}
{radios('kids', 'Do you have children?', [('none', 'No'), ('yes', 'Yes')], 'q-kids')}
{radios('parents', 'Is either of your parents living?', [('yes', 'Yes'), ('no', 'No')], 'q-parents')}
{radios('sibs', 'Any living brothers, sisters, nieces or nephews?', [('yes', 'Yes'), ('no', 'No')], 'q-sibs', True)}
</form>
<div class="out" id="heirs-out" aria-live="polite"><h3>The general rules</h3><p>A spouse usually receives everything, or half if you have children from another relationship. If you are not married, your estate goes to your children, then parents, then siblings, then more distant relatives, and finally the state.</p></div></div>
<p class="small" style="margin-top:22px">A simplified view of the general rules in ORS 112.025 to 112.055. There are exceptions, and assets with a named beneficiary or joint owner can pass differently. Your answers stay in your browser.</p>
</div></section>'''

def home():
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'LegalService', 'name': 'Alice Seeger, Attorney', 'url': 'https://www.aseegerlaw.com/', 'telephone': '+1-503-699-2672', 'email': 'alice@aseegerlaw.com', 'areaServed': 'Oregon', 'address': {'@type': 'PostalAddress', 'postOfficeBoxNumber': '573', 'addressLocality': 'West Linn', 'addressRegion': 'OR', 'postalCode': '97068', 'addressCountry': 'US'}})
    page('index', 'Alice Seeger, Attorney | Estate planning and small business, West Linn, Oregon', 'Estate planning and small business legal help in West Linn, Oregon. House calls at no extra fee and a free first consultation of up to one hour.', f'''
<section class="hero"><div class="wrap txt"><h1>Good legal advice, at your own kitchen table.</h1>
<p class="lead">I’m Alice Seeger, an attorney in West Linn. I help people plan their estates and run their small businesses, and I make house calls.</p>
<div class="btns"><a class="btn" href="contact.html">Book a free first hour</a><a class="btn ghost" href="pricing.html">See what it costs</a></div></div>{art.dusk()}</section>
<section class="band"><div class="wrap trio">
<div><b>The first hour is free</b><p>We talk through what you need. Then you decide whether to go ahead.</p></div>
<div><b>I come to you</b><p>Home, office or somewhere else convenient, for no additional fee.</p></div>
<div><b>You know the cost first</b><p>You get a written statement of what I’ll charge before any work begins.</p></div>
</div></section>
<section class="band mist"><div class="wrap split start">
<div><h2>Estate planning</h2><p class="lead">Whoever you are and however much you own, people depend on you. A plan makes things easier for the ones you leave behind.</p>
<ul class="links"><li><a href="estate-planning.html#wills">Wills</a></li><li><a href="estate-planning.html#trusts">Trusts</a></li><li><a href="estate-planning.html#healthcare">Powers of attorney and healthcare directives</a></li><li><a href="estate-planning.html#outside-probate">Passing property outside probate</a></li><li><a href="estate-planning.html#taxes">Reducing estate taxes</a></li></ul></div>
<div><h2>For parents of young children</h2><p class="lead">Without a will, a judge decides who raises your children, and does it without your input.</p><p>You can name the person who cares for them, and a different person to look after the money. You can also pair a plan with term life insurance, so there is money to look after even if there isn’t much today.</p><p><a href="parents.html"><strong>How to protect your children</strong></a></p></div>
</div></section>
{HEIRS}
<section class="band peach"><div class="wrap split"><div><h2>I’ve been the small business owner.</h2><p class="lead">For 14 years I owned and ran Upper Crust Bread Company. I know what it takes to start a business, keep it going, plan ahead and eventually sell it.</p><p>That experience comes with me when we talk about your lease, your partners or your exit.</p><div class="btns"><a class="btn" style="background:var(--pine);color:#fff" href="small-business.html">Small business help</a></div></div>{art.shop()}</div></section>
<section class="band"><div class="wrap"><div class="head"><h2>It’s easier than you think</h2></div><ol class="steps">
<li><h3>Call or email</h3><p>That’s all it takes to start. We’ll pick a time and a place.</p></li>
<li><h3>Meet for about an hour</h3><p>I can usually get most of what I need for your estate planning documents in that one conversation.</p></li>
<li><h3>Decide with a price in hand</h3><p>I’ll estimate the cost. If you want to proceed, we both sign a statement of what I’ll charge.</p></li></ol>
<p style="margin-top:40px"><a href="first-meeting.html"><strong>What to have ready for our first meeting</strong></a></p></div></section>
{cta('Let’s get it done.')}''', f'<script type="application/ld+json">{ld}</script>')

def estate():
    toc = [('wills', 'Wills'), ('trusts', 'Trusts'), ('healthcare', 'Powers of attorney and healthcare'), ('outside-probate', 'Passing property outside probate'), ('family-business', 'Family partnerships and LLCs'), ('taxes', 'Estate and income taxes')]
    page('estate-planning', 'Estate planning | Alice Seeger, Attorney', 'Wills, trusts, powers of attorney, advance directives, transfer on death deeds and estate tax planning in West Linn, Oregon.',
    head('An estate plan is for the people you love.', 'It lets you decide who receives what, who is in charge, and how the people who depend on you are looked after.', art.table()) + f'''
<div class="band"><div class="wrap two"><nav class="toc" aria-label="On this page">{''.join(f'<a href="#{i}">{t}</a>' for i, t in toc)}</nav><div class="prose">
<section id="wills"><h2>Wills</h2><p>A will says who should receive your money, home, personal property and anything else that matters to you. It names a personal representative to carry out your wishes and, if you have young children, a guardian to care for them.</p><p>Probate is generally simpler and less expensive with a will than without one. You can also waive the bond requirements for your personal representative and trustee, which saves money.</p><p><a href="why-plan.html#without-a-will">See what happens in Oregon without a will</a></p></section>
<section id="trusts"><h2>Trusts</h2><p>A trust is a legal entity that holds assets for the benefit of others, managed by a trustee. It can be revocable or irrevocable, and set up during your lifetime or as part of your will.</p>
<dl><dt>Spendthrift trust</dt><dd>Provides for someone who is struggling financially without exposing the bulk of the assets to their creditors.</dd>
<dt>Special needs trust</dt><dd>Provides for a person with a disability, with care taken not to interfere with their government benefits.</dd>
<dt>Charitable trust</dt><dd>Benefits one or more charities, or has trustees provide funds to charitable organizations.</dd>
<dt>Pet trust</dt><dd>Makes sure someone will care for your pets, with money set aside to do it.</dd>
<dt>Life insurance trust</dt><dd>Prepared and signed properly during your lifetime, it can keep life insurance proceeds out of your estate and so reduce estate taxes.</dd></dl></section>
<section id="healthcare"><h2>Powers of attorney and healthcare directives</h2><p>A power of attorney lets you choose someone to act for you in financial and legal matters.</p><p>Many of us will need help managing our affairs at some point. The need can come suddenly, as with an accident, or gradually, as health declines. A power of attorney lets you choose now who would manage your finances if you couldn’t, and set limits on what they can do.</p><p>An advance directive names a person to make healthcare decisions if you can’t, and records your preferences about end-of-life care. Oregon publishes a free form. You don’t have to fill one out, but if you do, follow its witnessing or notary instructions carefully, or it may not be enforceable.</p><p><a href="https://www.oregon.gov/oha/ph/about/pages/adac-forms.aspx">Get the form from the Oregon Health Authority</a>, or ask a hospital or healthcare provider for a copy. If you have questions about completing it, call me.</p></section>
<section id="outside-probate"><h2>Passing property outside probate</h2><h3>Account and insurance designations</h3><p>Banks, retirement accounts and life insurers let you name who receives the money when you die. Those funds pass without probate, though estate or income taxes may still be due. You can also direct them to a trustee for the benefit of family or friends.</p>
<h3>Transfer on death deeds</h3><p>Oregon lets you record a deed that passes real estate to the person you name when you die. You can revoke it at any time while you’re alive, and it doesn’t stop you selling the property.</p><p>These deeds are especially useful if you own real estate in more than one state. Where a state allows them, they can spare your family a separate probate there.</p></section>
<section id="family-business"><h2>Family partnerships and LLCs</h2><p>If your family owns a business, real estate or investments together, a family limited partnership or limited liability company can help reduce taxes and make transitions smoother. It sets out who has rights to income, growth and control.</p><p>Working through those questions also gives the family a road map if someone active in the business dies, gets sick or wants to retire.</p></section>
<section id="taxes"><h2>Estate and income taxes</h2><p>You may be closer to Oregon’s estate tax than you think. The threshold is far lower than the federal one, and it counts your home, retirement accounts, life insurance proceeds and the value of any small business.</p>
<div class="bars"><div><b><span>Oregon exemption</span><span>$1 million</span></b><div class="bar"><i class="hot" style="width:6.67%"></i></div></div><div><b><span>Federal exemption</span><span>$15 million</span></b><div class="bar"><i style="width:100%"></i></div></div></div><p class="small">Per person, for deaths in 2026. These figures can change, so please confirm before relying on them.</p>
<h3>Lifetime gifts</h3><p>For the most part, Oregon doesn’t count gifts you make before death, so giving some assets away during your lifetime can reduce Oregon estate tax. Federal law does count certain lifetime gifts and has its own gift tax.</p>
<h3>Retirement accounts</h3><p>Your heirs generally report inherited retirement money as income. With planning, that income can often be spread out to reduce the total tax.</p>
<div class="note"><p><strong>Own property in Oregon but live elsewhere?</strong> Oregon looks at your worldwide assets to decide whether its estate tax applies, then taxes the Oregon share. You may owe it even if your Oregon property is worth less than $1 million. Planning ahead can help.</p></div></section>
</div></div></div>''' + cta('Not sure what you need?', 'Most people aren’t. Use the free first hour to find out, and I’ll tell you what it would cost.'))

def business():
    page('small-business', 'Small business representation | Alice Seeger, Attorney', 'Legal help for Oregon small businesses from an attorney who owned one: entity formation, leases, owner disputes, sales and insurance coverage.',
    head('Legal help from someone who has run the shop.', 'For 14 years I owned and operated Upper Crust Bread Company. I know what it takes to build a small business, plan for its future and sell it.', art.shop()) + '''
<section class="band"><div class="wrap"><div class="head"><h2>Help at every stage of your business</h2></div><ol class="steps">
<li><h3>Starting</h3><p><strong>Entity formation.</strong> Choose and set up the structure that fits how you’ll own and run the business.</p><p><strong>Lease negotiations.</strong> Understand and negotiate the terms before you sign.</p></li>
<li><h3>Running</h3><p><strong>Owner disputes.</strong> Work through disagreements between the people who own the business.</p><p><strong>Commercial disputes.</strong> Representation when a business relationship goes wrong.</p><p><strong>Insurance coverage.</strong> Advice on what your policy covers, and help when there’s a dispute.</p></li>
<li><h3>Moving on</h3><p><strong>Sales and transfers.</strong> Sell the business or hand it to someone else.</p><p><strong>Family succession.</strong> Decide what happens if an owner dies, gets sick or wants to retire. <a href="estate-planning.html#family-business">Family partnerships and LLCs</a></p></li></ol></div></section>
<section class="band mist"><div class="wrap split"><h2>What will it cost?</h2><div><p class="lead">Business matters vary too much for a price list. We start with a free consultation of up to one hour, and then I give you an estimate for your situation.</p><p>My usual rate is $150 per hour plus out-of-pocket expenses. <a href="pricing.html">More about pricing</a></p></div></div></section>''' + cta('Starting, running or selling?', 'Tell me where you are with your business. The first hour is free.'))

def parents():
    page('parents', 'Estate planning for parents | Alice Seeger, Attorney', 'How a will protects minor children in Oregon: choosing a guardian, choosing who manages the money, and using term life insurance.',
    head('If something happened to you, who would step in?', 'Your plan should protect your children whatever your wealth. They need care, stability and money, and you can arrange all three.', art.table()) + '''
<section class="band"><div class="wrap split start"><div><h2>Someone to care for them</h2><p class="lead">Your children would need someone to step in right away, with as little uncertainty as possible.</p><p>Without a will, a judge decides who takes care of them, without your input. While the judge is deciding, your children have to live with not knowing.</p><p>In your will you can name a guardian, and at least one alternate. It’s better to name one individual than joint guardians.</p></div>
<div><h2>Someone to manage the money</h2><p class="lead">The best caregiver for your children may not be the best money manager.</p><p>You can choose a different person to watch over the money and other assets.</p><p>If you don’t have significant savings, a structured plan funded by term life insurance can help make sure your children are provided for until they can take care of themselves.</p></div></div></section>
<section class="band dark"><div class="wrap split"><h2>“But my spouse would be there.”</h2><div><p class="lead">Probably. But one accident could involve you both. Your will is your back-up plan.</p><p>Even if your spouse survives you, a plan lightens the load. Decisions have already been made, there is less uncertainty, and probate is generally faster and less expensive.</p></div></div></section>
<section class="band"><div class="wrap"><div class="head"><h2>Three questions to talk over at home</h2></div><ol class="steps"><li><h3>Who would raise them?</h3><p>Think about who would be responsible for their day-to-day care and wellbeing.</p></li><li><h3>Who would handle the money?</h3><p>It doesn’t need to be the same person.</p></li><li><h3>Who is the back-up?</h3><p>Choose at least one alternate for each role.</p></li></ol></div></section>''' + cta('You don’t need all the answers yet.', 'We can work through them together. The first hour is free, and I can come to you.'))

def why():
    R = [('You decide who gets what', 'You direct who receives your money, home, personal property and the other things that matter to you. Without a plan, state law decides. <a href="#without-a-will">See how</a>'),
     ('Your children need protection', 'Physical, financial and emotional. You can choose who cares for them and who manages the money. <a href="parents.html">For parents</a>'),
     ('You can look after others, too', 'Your will can create a trust for family or friends who depend on you, for a relative with special needs, for a charity or for a pet. <a href="estate-planning.html#trusts">Types of trusts</a>'),
     ('It’s easy', 'It starts with a call or an email. In about an hour, you can give me most of what I need. I even make house calls.'),
     ('It’s not expensive', 'Basic documents for one person generally cost between $300 and $500. <a href="pricing.html">Pricing</a>'),
     ('You make the most of what you have', 'Naming beneficiaries for insurance, retirement, bank and investment accounts can keep them out of probate, which reduces cost and delay. Sometimes real estate can pass that way too.'),
     ('You can reduce your taxes', 'Oregon’s estate tax can start at $1 million, and that total includes your house, retirement accounts and life insurance. <a href="estate-planning.html#taxes">About estate taxes</a>'),
     ('It saves time and money later', 'Probate is generally simpler and less expensive with a will, and the people you leave behind aren’t left guessing.'),
     ('It can bring people together', 'Asking a grieving family to divide everything among themselves can drive a wedge between them. A clear plan encourages them to work together.'),
     ('The time to plan is before you need it', 'Estate plans are a lot like insurance: there when you need them, if you’re prepared. Sometimes, it’s just too late.')]
    page('why-plan', 'Ten reasons to have an estate plan | Alice Seeger, Attorney', 'Ten reasons everyone benefits from an estate plan, and what Oregon law does with your property if you die without a will.',
    head('Ten reasons to have an estate plan', 'It’s important for everyone, not just people with significant financial resources.') +
    '<section class="band"><div class="wrap"><ol class="reasons">' + ''.join(f'<li><h2>{a}</h2><div><p>{b}</p></div></li>' for a, b in R) + '</ol></div></section>' + HEIRS + cta('If you call me, I can help you get it done.', 'The first hour is free, and I’ll come to you.'))

def pricing():
    page('pricing', 'Pricing | Alice Seeger, Attorney', 'Free first consultation of up to one hour. Basic estate planning documents generally cost $300 to $500 for one person. Hourly rate $150.',
    head('Clear prices, before you commit.', 'I work out of my home, which keeps my costs down and my rates reasonable. You’ll have an estimate before you decide.') + f'''
<section class="band"><div class="wrap"><h2>What to expect</h2><div class="fees"><div><strong>Free</strong><p>First consultation, up to one hour</p></div><div><strong>$300–$500</strong><p>Basic estate planning documents for one person, generally</p></div><div><strong>+$150 or less</strong><p>Similar documents for the second person in a couple, usually</p></div><div><strong>$150/hour</strong><p>My usual hourly rate, plus out-of-pocket expenses</p></div></div></div></section>
<section class="band mist"><div class="wrap split start"><div><h2>Estate planning</h2><p style="margin-top:20px">If your situation looks more complicated than basic documents can handle, I’ll tell you at the free consultation, before you decide to proceed.</p></div><div><h2>Small business</h2><p style="margin-top:20px">Business work covers too many variables for a standard price. After we discuss your needs, I’ll give you an estimate.</p></div></div></section>
<section class="band"><div class="wrap"><div class="head"><h2>How it works</h2></div><ol class="steps"><li><h3>We talk</h3><p>It’s important that you’re comfortable with me. The first consultation is free, for up to one hour.</p></li><li><h3>You decide</h3><p>I’ll estimate the cost, and you choose whether to go ahead.</p></li><li><h3>We put it in writing</h3><p>We sign a statement that sets out what I’ll charge.</p></li></ol><div class="note" style="margin-top:44px"><p><strong>House calls cost nothing extra.</strong> We can also meet at your office or in a meeting space I lease.</p></div></div></section>''' + cta())

def about():
    T = [('1984', 'University of Wisconsin–Madison', 'Bachelor of Business Administration with honors, majoring in finance, investment and banking.'),
     ('Two years', 'IBM', 'After graduation, in Endicott, New York.'),
     ('1989', 'University of Texas School of Law', 'Juris Doctor with honors, and inducted into the Order of the Coif.'),
     ('About five years', 'A large law firm', 'In Wisconsin.'), ('About three years', 'A small law firm', 'In Oregon.'),
     ('14 years', 'Upper Crust Bread Company', 'I owned and operated the business.'), ('Today', 'My own practice', 'Estate planning and small business representation, based in West Linn.')]
    page('about', 'About Alice Seeger | Attorney in West Linn, Oregon', 'Alice Seeger is an attorney in West Linn, Oregon, a University of Texas law graduate and the former owner of Upper Crust Bread Company.',
    head('Lawyer, and former bakery owner.', 'My mission is to make it easy and affordable to get great legal advice and representation.', art.shop()) + f'''
<section class="band"><div class="wrap two"><div><h2>How I got here</h2></div><div><p class="lead">I was born and raised in Milwaukee, Wisconsin, the youngest of six children. I’ve worked in a large firm and a small one, and I spent 14 years running a business of my own.</p><ol class="time" style="margin-top:36px">{''.join(f'<li><b>{a}</b><div><h3>{b}</h3><p>{c}</p></div></li>' for a, b, c in T)}</ol></div></div></section>
<section class="band dark"><div class="wrap split"><h2>Why I work from home, and come to yours</h2><div><p class="lead">Working out of my home lets me offer great service at very reasonable prices.</p><p>Meeting at your place helps, too. If you’ve forgotten a piece of information, you can just go and get it, and we can move forward.</p></div></div></section>''' + cta('Come and see if we’re a good fit.', 'It’s important that you’re comfortable with me. The first hour is free.'))

def meeting():
    C = [('people', 'Your people', 'Names and addresses of family members and friends you may want to include.'),
     ('accounts', 'Bank and retirement accounts', 'The institution, type of account and approximate value. I don’t need or want account numbers.'),
     ('things', 'Significant possessions', 'Real estate, collections, jewelry or anything you may want to treat differently in your will.'),
     ('insurance', 'Life insurance and death benefits', 'Any policies, and any retirement benefits paid on death.'),
     ('guardians', 'If you have minor children', 'Who you’d want as guardian and who you’d want to manage their finances, with at least one alternate for each.'),
     ('statement', 'If your total could reach $1 million', 'A financial statement, counting your assets and insurance policies together. It helps me find ways to reduce estate tax.')]
    page('first-meeting', 'Preparing for our first meeting | Alice Seeger, Attorney', 'What to expect at a free first estate planning meeting, and a printable checklist of helpful information to have ready.',
    head('Our first meeting takes about an hour.', 'We can meet at your home, your office or somewhere else convenient. You don’t have to prepare anything.', art.table()) + f'''
<section class="band"><div class="wrap two"><div><h2>If you’d like to get organized</h2><p style="margin-top:18px">These are helpful but not required. I can usually get most of what I need just by talking with you. If you’d rather write it down first, ask me for a questionnaire.</p><p class="noprint" style="margin-top:24px"><button class="btn" style="border:0;font:700 1rem Figtree,sans-serif;cursor:pointer" type="button" onclick="print()">Print this checklist</button></p></div><ul class="check">{''.join(f'<li><label for="c-{i}"><input type="checkbox" id="c-{i}"><span><b>{a}</b>{b}</span></label></li>' for i, a, b in C)}</ul></div></section>''' + cta('Ready when you are.', 'A call or an email is all it takes to start.'))

def contact():
    page('contact', 'Contact Alice Seeger | Attorney in West Linn, Oregon', 'Call (503) 699-2672 or email alice@aseegerlaw.com to arrange a free first consultation in West Linn, Oregon.',
    head('Let’s talk.', 'Call or email to arrange a free first consultation of up to one hour. I’m happy to come to you.', art.table()) + '''
<section class="band"><div class="wrap split start"><div class="contact"><div class="row">Office<a class="big" href="tel:+15036992672">(503) 699-2672</a></div><div class="row">Cell<a class="big" href="tel:+15033175023">(503) 317-5023</a></div><div class="row">Email<a class="big" href="mailto:alice@aseegerlaw.com">alice@aseegerlaw.com</a></div><div class="row">Mail<br><strong>P.O. Box 573, West Linn, OR 97068</strong></div></div>
<div><h2>Where we’ll meet</h2><p style="margin-top:20px">At your home or office, or in a meeting space I lease. House calls cost nothing extra.</p><h2 style="margin-top:44px">What to say</h2><p style="margin-top:20px">Just your name, how to reach you, and whether it’s about an estate plan or a business. Please keep confidential details for when we talk.</p><p><a href="first-meeting.html"><strong>What to have ready for our first meeting</strong></a></p></div></div></section>''')

# Old page addresses, so existing links and bookmarks keep working once the domain moves here.
OLD = {1: 'index', 2: 'why-plan', 3: 'about', 4: 'estate-planning.html#healthcare', 5: 'parents', 6: 'first-meeting', 7: 'contact', 8: 'pricing', 10: 'why-plan.html#without-a-will', 11: 'estate-planning.html#wills', 12: 'estate-planning.html#trusts', 13: 'estate-planning.html#healthcare', 15: 'estate-planning.html#taxes', 16: 'estate-planning', 17: 'estate-planning.html#trusts', 18: 'first-meeting', 20: 'estate-planning.html#outside-probate', 21: 'estate-planning.html#taxes', 22: 'why-plan', 23: 'why-plan', 24: 'why-plan', 25: 'estate-planning.html#outside-probate', 26: 'estate-planning.html#outside-probate', 27: 'estate-planning.html#family-business', 28: 'estate-planning.html#healthcare'}

if __name__ == '__main__':
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(HERE / 'assets', OUT / 'assets')
    (OUT / '.nojekyll').touch()
    (OUT / 'assets/icon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#10363b"/><path d="M10 32L32 13l22 19v5H10z" fill="#e8f0ee"/><path d="M20 35h24v18H20z" fill="#ffcf5a"/><path d="M32 35v18M20 44h24" stroke="#10363b" stroke-width="3"/></svg>')
    for f in (home, estate, business, parents, why, pricing, about, meeting, contact):
        f()
    page('404', 'Page not found | Alice Seeger, Attorney', 'Page not found.', head('That page isn’t here.', 'It may have moved. <a href="index.html">Go to the home page</a> or <a href="contact.html">contact me</a>.'))
    for n, t in OLD.items():
        t = t if '.html' in t else t + '.html'
        (OUT / f'page{n}.html').write_text(f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="robots" content="noindex"><title>Page moved</title><meta http-equiv="refresh" content="0;url={t}"><a href="{t}">This page has moved</a></html>')
