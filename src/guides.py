"""Buying guides. Bodies use {key} placeholders for dealer links (see layout.D)."""

GUIDES = [
dict(
slug="bad-credit-car-loans-nj",
title="How to get a car loan with bad credit in New Jersey",
short="Bad credit car loans in NJ",
desc="A step-by-step guide to financing a used car in New Jersey with bad or no credit: what lenders look at, how big a down payment helps, and how to avoid overpaying.",
lede="A low score does not lock you out of a car. It changes which lenders you talk to and what you bring with you. Here is how to walk in prepared.",
icon="credit", bg="#1d3a6e", mins=7,
body="""
<div class="tldr"><h2>The short version</h2><ul>
<li>Check your credit reports for free before you shop, and fix any mistakes.</li>
<li>Bring proof of income and residence. Lenders care about stability as much as your score.</li>
<li>Put down as much as you comfortably can. Even $1,000 to $2,000 can change the approval.</li>
<li>Pick a car whose price fits the loan, not a loan that stretches to fit the car.</li>
</ul></div>

<h2>What "bad credit" means to a lender</h2>
<p>Most auto lenders sort applicants into tiers by credit score. Scores below roughly 620 are usually treated as subprime, and below about 580 as deep subprime. Those tiers are not a yes or a no. They mainly decide the interest rate and how much proof the lender wants to see.</p>
<p>Lenders also weigh things your score does not show: how long you have been at your job, how long you have lived at your address, your monthly income compared with your other debts, and whether you have paid off a car loan before. A steady paycheck and two years at the same address can matter as much as twenty extra points.</p>

<h2>Step 1: Know your numbers before the dealer does</h2>
<p>You can pull your credit reports from all three bureaus for free at AnnualCreditReport.com, the site set up under federal law. Look for accounts that are not yours, late payments you did pay on time, and old debts that should have aged off. Disputing errors costs nothing and can raise your score within weeks.</p>
<p>Then work out a monthly payment you can actually carry. A common rule of thumb is to keep the car payment under about 10 to 15 percent of your take-home pay, and remember that insurance in New Jersey adds a real monthly cost on top.</p>

<h2>Step 2: Gather your paperwork</h2>
<p>Subprime lenders verify more. Having these ready speeds up the approval and shows you are serious:</p>
<ul>
<li>Your last two or three pay stubs, or bank statements and tax returns if you are self-employed</li>
<li>A recent utility bill or lease in your name, as proof of residence</li>
<li>Your New Jersey driver's license</li>
<li>A list of personal references (some lenders ask for five or six)</li>
<li>Proof of insurance, or the details of the policy you plan to buy</li>
</ul>

<h2>Step 3: Make the down payment work for you</h2>
<p>A down payment lowers the amount the lender is risking, and that is often what moves a "maybe" to a "yes". It also keeps you from owing more than the car is worth, which matters if you ever need to sell or trade in early. If you have a trade-in with equity, that counts too.</p>

<h2>Step 4: Shop the car and the loan together</h2>
<p>With bad credit, the cheapest path is usually a reliable, modestly priced car. A $7,000 sedan financed over 36 to 48 months costs far less in interest than a $20,000 SUV stretched over 72. Our <a href="../guides/best-used-cars-under-10000-nj.html">guide to the best used cars under $10,000</a> lists models that hold up well.</p>
<p>Dealers that work with many lenders can send one application to several of them at once. Credit scoring models generally count multiple auto loan inquiries made within a short window as a single inquiry, so comparing offers in the same couple of weeks does not hurt your score much.</p>
<p>When you get an offer, look at three numbers: the APR, the length of the loan in months, and the total amount you will pay. A lower monthly payment that comes from a longer term usually means paying more overall.</p>

<h2>Watch out for these</h2>
<ul>
<li><b>Payment-only selling.</b> If the conversation is only about the monthly number, ask for the price, APR and term in writing.</li>
<li><b>Add-ons rolled into the loan.</b> Service contracts, GAP coverage and other products can be useful, but they are optional. Read our take on <a href="../guides/extended-warranty-used-car-worth-it.html">whether an extended warranty is worth it</a>.</li>
<li><b>Yo-yo deals.</b> Do not hand over your trade-in or sign off on a deal marked "pending approval" without understanding what happens if the financing changes.</li>
</ul>

<h2>Rebuilding as you drive</h2>
<p>An auto loan paid on time every month is one of the fastest ways to rebuild credit. Set up automatic payments, and after 12 to 18 months of clean history, check whether you can refinance at a lower rate with a bank or credit union.</p>
{dealer}
<p class="note">This guide is general information, not financial advice. Loan terms depend on the lender and your full credit profile.</p>
""",
dealer=("Financing for every credit situation",
        "Exoticar Auto Group in Paterson works with a range of New Jersey lenders, including options for bad or no credit. You can apply online before you visit.",
        [("Apply for financing", "finance"), ("See cars for sale", "inv")]),
related=["nj-car-sales-tax-title-registration-fees", "best-used-cars-under-10000-nj", "extended-warranty-used-car-worth-it"],
),

dict(
slug="nj-car-sales-tax-title-registration-fees",
title="NJ car sales tax, title and registration fees: what you will really pay",
short="NJ taxes and MVC fees",
desc="New Jersey used car costs explained: the 6.625% sales tax, MVC title fees ($60, or $85 with a lien), registration fees by weight, and dealer doc fees. Includes a worked example.",
lede="The sticker price is only part of it. Here is every line that gets added when you buy a used car from a dealer in New Jersey, with the current state numbers.",
icon="receipt", bg="#0f6b5c", mins=6,
body="""
<div class="tldr"><h2>The short version</h2><ul>
<li>Sales tax: <b>6.625%</b> of the price after any trade-in credit.</li>
<li>Title transfer: <b>$60</b>, or <b>$85</b> if the car has a loan on it.</li>
<li>Registration for most used passenger cars: <b>$46.50</b> under 3,500 lb, <b>$71.50</b> over 3,500 lb.</li>
<li>Dealer documentation fee: not capped by state law, so ask for it up front.</li>
</ul>
<p style="margin:.6em 0 0">Want a quick total? Try our <a href="../tools/out-the-door-calculator.html">NJ out-the-door price calculator</a>.</p></div>

<h2>Sales tax: 6.625%</h2>
<p>New Jersey charges 6.625 percent sales tax on vehicles bought from a dealer, the same as the general state rate. The dealer collects it and sends it to the state, so it shows up on your bill of sale.</p>
<p>If you trade in a car, New Jersey taxes only the difference between the price of the car you are buying and the value of your trade. On a $9,000 car with a $3,000 trade, you pay tax on $6,000, which saves you about $199 in tax.</p>
<p>A few areas, such as parts of some Urban Enterprise Zones, have reduced rates on certain purchases, but vehicles generally do not qualify. Plan on the full 6.625 percent.</p>

<h2>Title fee: $60 or $85</h2>
<p>The New Jersey Motor Vehicle Commission charges <b>$60</b> to transfer a title into your name. If you finance the car, the lender is recorded on the title and the fee is <b>$85</b>. When you buy from a dealer, the dealer normally handles the paperwork and passes this fee through.</p>

<h2>Registration fee: based on age and weight</h2>
<p>For a typical used passenger car (anything older than two model years), the MVC's current schedule is:</p>
<div class="scroll"><table class="stack">
<thead><tr><th>Vehicle weight</th><th>Older than 2 years</th><th>Within 2 years</th></tr></thead>
<tbody>
<tr><td>Under 3,500 lb</td><td>$46.50</td><td>$59.00</td></tr>
<tr><td>Over 3,500 lb</td><td>$71.50</td><td>$84.00</td></tr>
</tbody></table></div>
<p>A compact sedan like a Honda Civic or Toyota Corolla usually falls under 3,500 lb. Most midsize SUVs and many midsize sedans with V6 engines land over it. Drivers 65 and older and people with disabilities pay $7 less. You will also pay for license plates if you are not transferring plates from another car.</p>

<h2>Dealer documentation fee</h2>
<p>Dealers charge a documentation fee for preparing the sale paperwork and processing the title and registration. New Jersey does not set a maximum, so the amount varies from dealer to dealer. It is a legitimate charge, but it should be disclosed clearly and included when you compare prices between dealers. Always ask for the "out-the-door" price.</p>

<h2>A worked example</h2>
<p>Say you buy a used sedan for <b>$8,000</b>, with a $400 doc fee, no trade-in, and a loan.</p>
<div class="scroll"><table>
<thead><tr><th>Line</th><th>Amount</th></tr></thead>
<tbody>
<tr><td>Vehicle price</td><td>$8,000.00</td></tr>
<tr><td>Doc fee (example)</td><td>$400.00</td></tr>
<tr><td>Sales tax, 6.625% of $8,400</td><td>$556.50</td></tr>
<tr><td>Title with lien</td><td>$85.00</td></tr>
<tr><td>Registration, under 3,500 lb</td><td>$46.50</td></tr>
<tr><th>Total before plates</th><th>$9,088.00</th></tr>
</tbody></table></div>
<p class="note">New Jersey generally taxes dealer documentation fees, which is why the example applies tax to the doc fee too. Your bill of sale is the final word.</p>

<h2>Other costs to budget for</h2>
<ul>
<li><b>Insurance.</b> New Jersey requires liability coverage, and your lender will require collision and comprehensive.</li>
<li><b>Inspection.</b> Most gasoline cars in New Jersey need an emissions inspection every two years once they are past the new-car period.</li>
<li><b>Temporary tags.</b> If you drive off before plates arrive, the dealer may issue temporary tags.</li>
</ul>
{dealer}
<p class="note">Fees are from the NJ MVC and NJ Division of Taxation as of December 2026. They can change, so confirm with the MVC before you buy.</p>
""",
dealer=("Get a clear out-the-door price",
        "Ask Exoticar Auto Group in Paterson for an itemized out-the-door quote on any car in stock, so you can compare apples to apples.",
        [("Browse inventory", "inv"), ("Contact the dealer", "contact")]),
related=["bad-credit-car-loans-nj", "nj-used-car-lemon-law", "used-car-inspection-checklist"],
),

dict(
slug="used-car-inspection-checklist",
title="The used car inspection checklist: 25 things to check before you buy",
short="Used car inspection checklist",
desc="A practical used car inspection checklist for New Jersey buyers: exterior, rust, tires, engine bay, interior electronics, test drive and paperwork. Print it or pull it up on your phone.",
lede="You do not need to be a mechanic to spot most problems. Bring this list, a flashlight and twenty minutes, and you will know whether a car deserves a closer look.",
icon="checklist", bg="#7a3e9d", mins=8,
body="""
<div class="tldr"><h2>Bring with you</h2><ul>
<li>A small flashlight (your phone works)</li>
<li>A paper towel to check fluids</li>
<li>A friend, so one of you can watch the lights while the other works the switches</li>
<li>The VIN, so you can run a history report beforehand</li>
</ul></div>

<h2>Before you go</h2>
<ol>
<li><b>Run the VIN.</b> A vehicle history report shows reported accidents, title brands (salvage, flood, rebuilt), past owners and odometer readings. It is not perfect, but it catches the big red flags.</li>
<li><b>Check for open recalls.</b> Enter the VIN at NHTSA's free recall lookup (nhtsa.gov/recalls). Open recalls are fixed free at a franchised dealer.</li>
<li><b>Look up the model's known issues.</b> Our <a href="../cars/">car reviews</a> list what to look for on popular used models.</li>
</ol>

<h2>Outside</h2>
<ol start="4">
<li><b>Walk around in daylight.</b> Look along the sides for ripples and mismatched paint, a sign of body repair.</li>
<li><b>Panel gaps.</b> The gaps around the hood, doors and trunk should be even on both sides.</li>
<li><b>Rust.</b> New Jersey salts its roads. Check the rocker panels under the doors, wheel arches, the bottom of the doors and, with the flashlight, the subframe and brake lines underneath. Surface rust is normal; flaking or holes are not.</li>
<li><b>Tires.</b> Matching brands and even wear are good signs. Wear on one edge often points to alignment or suspension trouble. The four-digit code on the sidewall is the week and year it was made; tires over six years old need replacing.</li>
<li><b>Glass and lights.</b> Look for windshield cracks and foggy or cloudy headlight lenses.</li>
</ol>

<h2>Under the hood (engine cold)</h2>
<ol start="9">
<li><b>Ask to see it start cold.</b> A warm engine can hide hard starting and noises.</li>
<li><b>Oil.</b> Pull the dipstick. Brown to black is normal; milky or foamy oil can mean a head gasket problem.</li>
<li><b>Coolant.</b> Should be clean and colored (green, orange, pink or blue), not rusty or oily.</li>
<li><b>Leaks.</b> Look for wet spots on the engine and on the ground underneath.</li>
<li><b>Belts and hoses.</b> No cracks, fraying or bulges.</li>
<li><b>Battery.</b> Heavy corrosion on the terminals, or a date over four or five years old, means a replacement is coming.</li>
</ol>

<h2>Inside</h2>
<ol start="15">
<li><b>Warning lights.</b> With the key on, every dash light should glow briefly, then go out once the engine runs. A check engine light that never turns on at all can mean the bulb was removed.</li>
<li><b>Smell.</b> A musty smell or damp carpet can mean a leak or flood damage. Lift a floor mat.</li>
<li><b>Electronics.</b> Test every window, lock, mirror, seat adjuster, the radio, the backup camera, and every USB port.</li>
<li><b>Heat and A/C.</b> Run both at full blast. The A/C should blow cold within a minute or two.</li>
<li><b>Wear vs. miles.</b> A worn-through driver's seat and shiny steering wheel on a car showing 40,000 miles do not add up.</li>
</ol>

<h2>The test drive</h2>
<ol start="20">
<li><b>Mix it up.</b> Drive on local streets and, if you can, a stretch of Route 80 or the Garden State Parkway to get up to highway speed.</li>
<li><b>Shifting.</b> Shifts should be smooth and prompt. Slipping, flaring revs or a shudder from a CVT are warning signs.</li>
<li><b>Brakes.</b> The car should stop straight, with no grinding, squealing or pulsing in the pedal.</li>
<li><b>Steering.</b> On a straight road the car should track straight. Clunks over bumps point to worn suspension parts.</li>
<li><b>Listen.</b> Turn the radio off. Humming that rises with speed often means a wheel bearing.</li>
</ol>

<h2>Paperwork</h2>
<ol start="25">
<li><b>Title and warranty.</b> Make sure the title is clean and the VIN matches the car (dash, door jamb and title). Ask what warranty comes with it. In New Jersey, many dealer-sold used cars come with a required minimum warranty; see our <a href="../guides/nj-used-car-lemon-law.html">NJ used car lemon law guide</a>.</li>
</ol>

<h2>Get a second opinion</h2>
<p>If you are serious about a car, a pre-purchase inspection by an independent mechanic usually costs around $100 to $200 and is the best money you will spend. A good dealer will let you do it.</p>
{dealer}
""",
dealer=("Inspected used cars in Paterson",
        "Every car at Exoticar Auto Group is inspected before it goes on the lot, and service contracts are available. Come see one in person and bring this checklist.",
        [("See cars for sale", "inv"), ("Get directions", "directions")]),
related=["nj-used-car-lemon-law", "best-used-cars-under-10000-nj", "nj-car-sales-tax-title-registration-fees"],
),

dict(
slug="nj-used-car-lemon-law",
title="New Jersey's used car lemon law, explained in plain English",
short="NJ used car lemon law",
desc="Which used cars New Jersey's Used Car Lemon Law covers, the minimum dealer warranty by mileage (90, 60 or 30 days), and what to do if your car keeps breaking down.",
lede="New Jersey is one of the few states with a lemon law for used cars. If you buy from a dealer, you may have more protection than you think.",
icon="shield", bg="#9c2a1a", mins=5,
body="""
<div class="tldr"><h2>The short version</h2><ul>
<li>It applies to used cars bought from a dealer for more than $3,000, seven model years old or newer, with 100,000 miles or less, and not a declared total loss.</li>
<li>The dealer must give a written warranty: 90 days/3,000 miles, 60 days/2,000 miles or 30 days/1,000 miles depending on the odometer.</li>
<li>If the same covered problem cannot be fixed after reasonable attempts, you may be entitled to a refund.</li>
</ul></div>

<h2>Which cars are covered</h2>
<p>According to the New Jersey Division of Consumer Affairs, the Used Car Lemon Law covers a used car that meets all of these conditions:</p>
<ul>
<li>Bought from a dealer (private sales are not covered)</li>
<li>Sold for more than $3,000</li>
<li>Seven years old or less</li>
<li>100,000 miles or less on the odometer</li>
<li>Not declared a total loss by an insurance company</li>
</ul>

<h2>The required dealer warranty</h2>
<p>For covered cars, state law (N.J.S.A. 56:8-69) requires the dealer to give a written warranty covering at least the following, whichever comes first:</p>
<div class="scroll"><table class="stack">
<thead><tr><th>Miles at purchase</th><th>Minimum warranty</th></tr></thead>
<tbody>
<tr><td>24,000 or fewer</td><td>90 days or 3,000 miles</td></tr>
<tr><td>24,001 to 59,999</td><td>60 days or 2,000 miles</td></tr>
<tr><td>60,000 to 100,000</td><td>30 days or 1,000 miles</td></tr>
</tbody></table></div>
<p>For cars at 60,000 miles or more, the law lets a buyer waive this warranty in writing, usually in exchange for a lower price. Read anything you sign carefully.</p>
<p>The warranty covers parts and labor for defects that substantially impair the use, value or safety of the car, such as the engine, transmission and brakes. It does not cover normal wear items.</p>

<h2>What to do if you get a lemon</h2>
<ol>
<li><b>Report the problem to the dealer in writing</b> while the warranty is still active, and keep copies of every repair order.</li>
<li><b>Give the dealer a reasonable chance to fix it.</b> The law presumes a reasonable number of attempts has been made after three tries for the same problem, or if the car is out of service for a total of 20 or more days.</li>
<li><b>File with the Lemon Law Unit.</b> If the problem is still not fixed, you can apply to the Division of Consumer Affairs' Lemon Law Unit for a hearing, using its used car complaint form.</li>
</ol>

<h2>What it does not cover</h2>
<ul>
<li>Cars bought from private sellers</li>
<li>Cars over seven years old, over 100,000 miles, or $3,000 and under</li>
<li>Problems caused by accidents, abuse or neglect after purchase</li>
</ul>
<p>For cars outside the law, a service contract can fill the gap. See our guide to <a href="../guides/extended-warranty-used-car-worth-it.html">extended warranties on used cars</a>.</p>
{dealer}
<p class="note">This is a summary for consumers, not legal advice. Check the NJ Division of Consumer Affairs for the current rules.</p>
""",
dealer=("Buy with peace of mind",
        "Exoticar Auto Group offers used car warranties and service contracts on its inventory in Paterson. Ask what coverage comes with the car you like.",
        [("Warranty options", "warranty"), ("See cars for sale", "inv")]),
related=["used-car-inspection-checklist", "extended-warranty-used-car-worth-it", "nj-car-sales-tax-title-registration-fees"],
),

dict(
slug="best-used-cars-under-10000-nj",
title="The best used cars under $10,000 for New Jersey drivers",
short="Best used cars under $10k",
desc="Reliable used cars you can find for under $10,000 in New Jersey: sedans, small SUVs and a few fun picks, with what to look for on each and why they suit North Jersey roads.",
lede="Ten thousand dollars still buys a solid daily driver if you choose well. These are the models we would shortlist, and why.",
icon="tag", bg="#c2410c", mins=7,
body="""
<p>Under $10,000, you are usually looking at cars between about 8 and 15 years old with 90,000 to 160,000 miles. At that age, how the car was maintained matters more than the badge, so always ask for records and use our <a href="../guides/used-car-inspection-checklist.html">inspection checklist</a>. That said, some models simply age better than others.</p>

<h2>Sedans</h2>
<h3>Toyota Camry (2007 to 2011)</h3>
<p>The default answer for a reason. Comfortable, easy to fix and cheap to run. Prefer the 2010 and 2011 four-cylinder, which got an updated 2.5-liter engine. <a href="../cars/toyota-camry-2007-2011.html">Read our full Camry review</a>.</p>
<h3>Honda Civic (2012 to 2015)</h3>
<p>Great on gas, holds value, and the coupe is genuinely fun. The 2013 refresh fixed most of the 2012's cheap-feeling interior. <a href="../cars/honda-civic-2012-2015.html">Read our Civic review</a>.</p>
<h3>Nissan Altima (2013 to 2018)</h3>
<p>Roomy and very comfortable on the highway, often priced below a Camry or Accord of the same age. The CVT is the thing to check. <a href="../cars/nissan-altima-2013-2018.html">Read our Altima review</a>.</p>
<h3>Lincoln MKZ (2013 to 2016)</h3>
<p>A near-luxury car for economy car money. Built on the same bones as the Ford Fusion, so parts are easy to find, and all-wheel drive versions are great in a Jersey winter.</p>

<h2>SUVs and 4x4s</h2>
<h3>Jeep Wrangler Unlimited (2007 to 2018)</h3>
<p>Wranglers hold their value like few other vehicles, so a high-mileage example can still cost close to $10,000. Four doors, real four-wheel drive, and a top that comes off for summer at the Shore. <a href="../cars/jeep-wrangler-unlimited-jk.html">Read our Wrangler review</a>.</p>
<h3>Ford EcoSport (2018 to 2022)</h3>
<p>A small crossover that is easy to park in tight city streets. Four-wheel drive versions use a 2.0-liter engine that suits highway driving better than the base three-cylinder.</p>

<h2>Something more premium</h2>
<h3>BMW X5 xDrive35i (2014 to 2018)</h3>
<p>Older luxury SUVs lose value fast, which means a well-equipped X5 can dip near this price with higher miles. Wonderful to drive, but budget for maintenance. <a href="../cars/bmw-x5-f15-2014-2018.html">Read our X5 review</a>.</p>
<h3>BMW 3 Series 328i xDrive (2012 to 2015)</h3>
<p>Sharp handling and all-wheel drive. Same advice as the X5: buy the best-documented one you can find.</p>

<h2>Our rules for buying under $10k</h2>
<ul>
<li><b>Maintenance records beat low miles.</b> A 140,000-mile car with regular oil changes is a better bet than a neglected 90,000-mile one.</li>
<li><b>Keep $1,000 aside.</b> Tires, brakes or a battery are common needs on any car at this price.</li>
<li><b>Know the total.</b> Add tax and MVC fees with our <a href="../tools/out-the-door-calculator.html">out-the-door calculator</a>.</li>
<li><b>Financing is possible.</b> Even at this price, many buyers finance. Here is <a href="../guides/bad-credit-car-loans-nj.html">how it works with bad credit</a>.</li>
</ul>
{dealer}
""",
dealer=("Used cars under $10,000 in Paterson",
        "Exoticar Auto Group keeps a rotating selection of affordable used cars, many of them models on this list. See what is on the lot today.",
        [("Cars under $10,000", "u10"), ("Price-reduced deals", "reduced"), ("Ask us to find a car", "finder")]),
related=["used-car-inspection-checklist", "bad-credit-car-loans-nj", "extended-warranty-used-car-worth-it"],
),

dict(
slug="extended-warranty-used-car-worth-it",
title="Is an extended warranty worth it on a used car?",
short="Are extended warranties worth it?",
desc="How used car service contracts work, what they cover, what they cost, and a simple way to decide if one makes sense for the car you are buying in New Jersey.",
lede="A service contract is a bet on future repair bills. Sometimes it is a smart one. Here is how to tell.",
icon="wrench", bg="#334155", mins=5,
body="""
<h2>First, what you are actually buying</h2>
<p>An "extended warranty" on a used car is almost always a <b>vehicle service contract</b>: an agreement to pay for certain repairs for a set time or number of miles. It is separate from the car's price and optional. The FTC is clear on this: a dealer cannot require you to buy one to get financing.</p>

<h2>Common coverage levels</h2>
<div class="scroll"><table class="stack">
<thead><tr><th>Level</th><th>Usually covers</th><th>Best for</th></tr></thead>
<tbody>
<tr><td>Powertrain</td><td>Engine, transmission, drive axles</td><td>Older, higher-mileage cars</td></tr>
<tr><td>Stated component</td><td>Powertrain plus a listed set of parts (A/C, steering, some electrical)</td><td>Most buyers</td></tr>
<tr><td>Exclusionary</td><td>Everything except a short list of excluded items</td><td>Complex cars with lots of electronics</td></tr>
</tbody></table></div>

<h2>When it tends to make sense</h2>
<ul>
<li><b>The car is expensive to fix.</b> European luxury models like a BMW X5 or 3 Series have pricier parts and labor. One repair can cost more than the contract.</li>
<li><b>You could not absorb a surprise $2,000 bill.</b> A contract turns an unpredictable cost into a predictable one.</li>
<li><b>You plan to keep the car for years.</b></li>
<li><b>The car is outside New Jersey's used car lemon law.</b> Cars over seven years old or 100,000 miles do not get the required dealer warranty. <a href="../guides/nj-used-car-lemon-law.html">See who is covered</a>.</li>
</ul>

<h2>When you might skip it</h2>
<ul>
<li>The car has a strong reliability record (a Camry or Civic, for example) and you have savings for repairs.</li>
<li>The car is still under the factory powertrain warranty.</li>
<li>The deductible and exclusions make the coverage thin.</li>
</ul>

<h2>Questions to ask before you sign</h2>
<ol>
<li>Who backs the contract, and who pays the repair shop?</li>
<li>What is the deductible, and is it per visit or per repair?</li>
<li>Can I use any licensed repair shop?</li>
<li>Is there a waiting period before coverage starts?</li>
<li>Can I cancel for a prorated refund?</li>
<li>Does it transfer if I sell the car?</li>
</ol>
<p>Ask for the actual contract, not a brochure, and read the exclusions section first.</p>
{dealer}
""",
dealer=("Warranty options in Paterson",
        "Exoticar Auto Group offers extended service contracts on its used cars. Ask about coverage and price on the car you are considering.",
        [("See warranty options", "warranty"), ("Browse inventory", "inv")]),
related=["nj-used-car-lemon-law", "used-car-inspection-checklist", "bad-credit-car-loans-nj"],
),
]
