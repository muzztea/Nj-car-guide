"""Queued buying guides (published on dates set in schedule.py)."""

def G(**k):
    k["section"] = "guides"
    return k

QUEUE_GUIDES = [
G(slug="tax-refund-car-buying-tips", title="Using your tax refund to buy a car: a smart plan for New Jersey buyers",
  short="Buying a car with your tax refund", icon="tag", bg="#0f6b5c", mins=5,
  desc="Tax refund season is the busiest time for used car shopping. How to turn your refund into a down payment that lowers your rate, your payment and your risk.",
  lede="February and March are when many New Jersey buyers finally have a down payment in hand. Here is how to make that refund work as hard as possible.",
  body="""
<h2>Why refund season matters</h2>
<p>For many families, the federal and state tax refund is the biggest lump of cash they see all year. That makes late winter the busiest time on used car lots, and it is also the best time to have your plan ready before you walk in.</p>
<h2>Use it as a down payment, not a cushion for a bigger car</h2>
<p>The best use of a refund is to make the loan smaller. A bigger down payment:</p>
<ul>
<li>can help you get approved, especially with <a href="../guides/bad-credit-car-loans-nj.html">bad or limited credit</a>,</li>
<li>lowers your monthly payment and the total interest you pay,</li>
<li>keeps you from owing more than the car is worth.</li>
</ul>
<p>The temptation is to use the extra cash to stretch into a more expensive car. Resist it. Pick the car first, then let the refund shrink the loan.</p>
<h2>Keep some of it back</h2>
<p>Hold back enough for the first insurance payment, New Jersey sales tax and MVC fees, and a small repair fund. Our <a href="../tools/out-the-door-calculator.html">out-the-door calculator</a> shows how much the tax and fees add.</p>
<h2>Do not wait for the money to arrive to shop</h2>
<p>You can get pre-approved and pick the car before the refund lands. Some dealers will even hold a car with a smaller deposit while you wait. Have your W-2s, recent pay stubs and proof of address ready; lenders often ask for the same documents you used to file.</p>
<h2>Watch the calendar</h2>
<p>Inventory moves quickly in February and March. If you see a car you like that fits your budget, do not sit on it for weeks. Equally, do not let the rush push you into skipping an <a href="../guides/used-car-inspection-checklist.html">inspection</a>.</p>
{dealer}
""",
  dealer=("Put your refund to work in Paterson", "Exoticar Auto Group can pre-approve you online now, so you're ready to buy the day your refund arrives.", [("Get pre-approved", "finance"), ("Cars under $10,000", "u10")]),
  related=["bad-credit-car-loans-nj", "how-much-car-can-i-afford", "best-used-cars-under-10000-nj"]),

G(slug="trading-in-your-car-nj", title="Trading in your car in New Jersey: how to get the most for it",
  short="Trading in your car in NJ", icon="receipt", bg="#1d3a6e", mins=6,
  desc="How trade-ins work in New Jersey, why the trade-in sales tax credit matters, how to estimate your car's value, and what to do if you still owe money on it.",
  lede="A trade-in is not just convenient in New Jersey. Because of how sales tax works here, it can be worth more than you think.",
  body="""
<div class="tldr"><h2>The short version</h2><ul>
<li>New Jersey charges sales tax only on the difference between the new car's price and your trade-in, so a trade can save you 6.625% of its value in tax.</li>
<li>Get a value estimate from more than one source before you go.</li>
<li>If you owe more than the car is worth, that "negative equity" gets added to your new loan.</li>
</ul></div>
<h2>The tax credit is real money</h2>
<p>If you buy a $12,000 car and trade in a car worth $4,000, you pay tax on $8,000, not $12,000. At 6.625%, that saves you $265. If you sold the old car privately instead, you would need to get $265 more than the dealer offered just to break even. See the full breakdown in our <a href="../guides/nj-car-sales-tax-title-registration-fees.html">NJ taxes and fees guide</a>.</p>
<h2>Know your number before you go</h2>
<p>Look up your car on two or three valuation sites, and be honest about condition. Pick the "trade-in" value, not "private party" or "retail". Then check what similar cars are listed for nearby. Your trade-in offer will usually land below retail, because the dealer has to recondition and resell it.</p>
<h2>Make your car easier to value</h2>
<ul>
<li>Clean it inside and out. It is cheap and it changes first impressions.</li>
<li>Bring both keys, the owner's manual and your service records.</li>
<li>Fix small, cheap things like a burned-out bulb. Skip big repairs; you rarely get that money back.</li>
</ul>
<h2>If you still owe money</h2>
<p>Bring your loan account number and a payoff amount from your lender. The dealer pays off the old loan as part of the deal. If your payoff is higher than the trade value, the difference is usually added to the new loan. That is common, but it makes the new loan bigger, so a larger down payment helps.</p>
<h2>Negotiate the two numbers separately</h2>
<p>Agree on the price of the car you are buying, then talk about the trade. Mixing them makes it hard to tell whether you are getting a fair deal on each. More on that in <a href="../guides/how-to-negotiate-used-car-price.html">how to negotiate a used car price</a>.</p>
{dealer}
""",
  dealer=("Trade up in Paterson", "Bring your current car to Exoticar Auto Group and put its value toward something on the lot. Financing is available for every credit situation.", [("Browse inventory", "inv"), ("Contact the dealer", "contact")]),
  related=["nj-car-sales-tax-title-registration-fees", "how-to-negotiate-used-car-price", "bad-credit-car-loans-nj"]),

G(slug="how-to-negotiate-used-car-price", title="How to negotiate a used car price without the stress",
  short="How to negotiate a used car price", icon="tag", bg="#7a3e9d", mins=6,
  desc="A calm, practical way to negotiate a used car: research the market, focus on the out-the-door price, use inspection findings, and know when to walk away.",
  lede="Negotiating is not about being tough. It is about knowing the numbers better than the person across the desk expects you to.",
  body="""
<h2>1. Research what the car is really worth</h2>
<p>Search for the same year, model and similar mileage within about 50 miles of Paterson. Note the asking prices and how long the listings have been up. That range is your reality check, far more useful than a single online value.</p>
<h2>2. Negotiate the out-the-door price</h2>
<p>The out-the-door price includes the car, the dealer's doc fee, New Jersey sales tax and MVC fees. It is the only number that lets you compare two dealers fairly. Ask for it in writing. You can check it with our <a href="../tools/out-the-door-calculator.html">out-the-door calculator</a>.</p>
<h2>3. Do not start with the monthly payment</h2>
<p>If you say "I can do $300 a month", almost any car can be made to fit by stretching the loan. Agree on the price first, then talk about financing.</p>
<h2>4. Use facts, not feelings</h2>
<p>Good reasons to ask for a lower price: tires that need replacing soon, worn brakes found on the <a href="../guides/used-car-inspection-checklist.html">inspection</a>, a comparable car listed for less, or a missing second key. "I just want it cheaper" is weak; "the tires are six years old, so I'll need to spend $600" is strong.</p>
<h2>5. Be friendly and be ready to leave</h2>
<p>Most used car prices have some room, but not unlimited room, especially on lower-priced cars where margins are thin. Make a fair offer based on your research, explain why, and be genuinely willing to walk away. Often the best deals come from a follow-up call a day later.</p>
<h2>6. Read before you sign</h2>
<p>Check that the price, trade-in value, APR, term and any add-ons on the contract match what you agreed. Optional products like service contracts should be listed separately; you can decline them. Our guide to <a href="../guides/extended-warranty-used-car-worth-it.html">extended warranties</a> helps you decide.</p>
{dealer}
""",
  dealer=("Straightforward pricing in Paterson", "Exoticar Auto Group lists price-reduced deals online, so you can see the numbers before you visit.", [("Price-reduced deals", "reduced"), ("Browse inventory", "inv")]),
  related=["trading-in-your-car-nj", "nj-car-sales-tax-title-registration-fees", "used-car-inspection-checklist"]),

G(slug="how-to-read-a-vehicle-history-report", title="How to read a vehicle history report (and what it will not tell you)",
  short="Reading a vehicle history report", icon="checklist", bg="#334155", mins=5,
  desc="What to look for in a used car's vehicle history report: title brands, accidents, odometer readings, owners and service records, plus the gaps every report has.",
  lede="A history report is a great first filter. It is not a substitute for looking at the car. Here is how to read one in five minutes.",
  body="""
<h2>Start with the title section</h2>
<p>This is the most important part. Look for brands such as <b>salvage</b>, <b>rebuilt</b>, <b>flood</b>, <b>junk</b> or <b>lemon buyback</b>. A branded title means the car was seriously damaged or had repeated defects. Such cars can be cheaper, but they are harder to insure, finance and resell. In New Jersey, a car previously declared a total loss is also excluded from the <a href="../guides/nj-used-car-lemon-law.html">used car lemon law</a>.</p>
<h2>Accidents and damage</h2>
<p>Reports often grade damage as minor, moderate or severe, and may mention airbag deployment. A minor fender-bender is not a deal-breaker if it was repaired well. Airbag deployment or structural damage deserves a careful professional inspection.</p>
<h2>Odometer readings</h2>
<p>Readings should climb steadily over time. A reading that goes down, or a long gap followed by a big jump, can signal a rollback or a broken odometer.</p>
<h2>Owners and where it lived</h2>
<p>One or two long-term owners is usually a good sign. Look at the states the car was registered in: time spent in coastal or flood-prone areas after a major storm is worth asking about, and northern cars like ours in New Jersey see road salt. Rental or fleet history is not automatically bad, but it means many different drivers.</p>
<h2>Service records</h2>
<p>Regular oil changes and scheduled maintenance showing up on the report are a big plus. Many independent shops do not report, though, so ask the seller for paper records too.</p>
<h2>What reports miss</h2>
<ul>
<li>Accidents that were never reported to insurance or police</li>
<li>Repairs paid in cash</li>
<li>Current mechanical condition</li>
</ul>
<p>That is why you still need an <a href="../guides/used-car-inspection-checklist.html">inspection</a> and a test drive, and why you should check open recalls for free at nhtsa.gov/recalls.</p>
{dealer}
""",
  dealer=("Ask about any car's history", "Exoticar Auto Group in Paterson can answer questions about the history of any vehicle in stock. See what is available today.", [("Browse inventory", "inv"), ("Contact the dealer", "contact")]),
  related=["used-car-inspection-checklist", "nj-used-car-lemon-law", "how-to-spot-a-flood-damaged-car"]),

G(slug="how-much-car-can-i-afford", title="How much car can I afford? A simple budget for New Jersey drivers",
  short="How much car can I afford?", icon="calc", bg="#c2410c", mins=5,
  desc="A simple way to set a car budget: the monthly payment rule of thumb, insurance and fuel costs in New Jersey, and why loan length matters as much as price.",
  lede="The right budget is not the biggest loan a lender will approve. It is the payment you can make every month without stress, plus everything else a car costs.",
  body="""
<h2>Start with take-home pay</h2>
<p>A common guideline is to keep your car payment around 10 to 15 percent of your monthly take-home pay, and your total car costs (payment, insurance, fuel and maintenance) under about 20 percent. If you take home $3,200 a month, that suggests a payment of roughly $320 to $480, with all car costs under about $640.</p>
<h2>Add the costs people forget</h2>
<ul>
<li><b>Insurance.</b> New Jersey premiums are among the higher ones in the country. Get a quote on the specific car before you buy; a sporty coupe can cost far more to insure than a sedan.</li>
<li><b>Fuel.</b> Estimate your weekly miles and use the car's real-world MPG.</li>
<li><b>Maintenance and repairs.</b> Older and luxury cars need more. Budget at least $50 to $100 a month, more for European brands.</li>
<li><b>Tolls and parking</b> if you commute on the Turnpike or into the city.</li>
</ul>
<h2>Loan length changes everything</h2>
<p>A longer loan lowers the payment but raises the total cost and keeps you underwater longer. On an older used car, try to keep the loan no longer than you expect to keep the car, ideally 48 months or less. Play with the numbers in our <a href="../tools/out-the-door-calculator.html">out-the-door calculator</a>.</p>
<h2>Work backward to a price</h2>
<p>Decide your payment, your down payment and the term, and the calculator shows roughly what car price fits. Then shop in that range. If it points under $10,000, our <a href="../guides/best-used-cars-under-10000-nj.html">best used cars under $10,000</a> list is a good place to start.</p>
{dealer}
""",
  dealer=("Shop within your budget", "Exoticar Auto Group sorts its Paterson inventory by price, so it's easy to see what fits.", [("Cars under $10,000", "u10"), ("Cars under $15,000", "u15"), ("Get pre-approved", "finance")]),
  related=["best-used-cars-under-10000-nj", "bad-credit-car-loans-nj", "tax-refund-car-buying-tips"]),

G(slug="private-seller-vs-dealer-nj", title="Buying from a private seller vs. a dealer in New Jersey",
  short="Private seller vs. dealer", icon="shield", bg="#9c2a1a", mins=5,
  desc="The real trade-offs between buying a used car privately and from a dealer in New Jersey: price, paperwork, warranty and lemon law protection, financing and risk.",
  lede="A private sale can save money. A dealer can save headaches. Here is what you gain and give up with each in New Jersey.",
  body="""
<h2>Price</h2>
<p>Private sellers often ask less, because they have no overhead and no reconditioning costs. But the gap narrows once you account for what a dealer includes: inspection, paperwork, sometimes a warranty.</p>
<h2>Legal protection</h2>
<p>This is the biggest difference in New Jersey. Cars bought from a dealer can be covered by the state's <a href="../guides/nj-used-car-lemon-law.html">used car lemon law</a>, including a required minimum warranty for eligible cars. Private sales are generally "as is" with no such protection.</p>
<h2>Paperwork</h2>
<p>In a private sale, you and the seller handle the title transfer, and you take care of registration and sales tax at the MVC yourself. A dealer does the title and registration for you and collects the tax at the time of sale.</p>
<h2>Financing</h2>
<p>Dealers can send one application to several lenders, including ones that work with <a href="../guides/bad-credit-car-loans-nj.html">bad credit</a>. Financing a private sale usually means getting a loan from your own bank or credit union before you buy.</p>
<h2>Trade-ins</h2>
<p>A private seller will not take your old car. A dealer will, and New Jersey only charges sales tax on the difference, which can be a real saving. See <a href="../guides/trading-in-your-car-nj.html">trading in your car in NJ</a>.</p>
<h2>Risk</h2>
<p>Scams such as title washing, curbstoning (unlicensed dealers posing as private sellers) and odometer fraud are more common in private sales. Always check the title matches the seller's ID and the VIN on the car, and read the <a href="../guides/how-to-read-a-vehicle-history-report.html">history report</a>.</p>
{dealer}
""",
  dealer=("Buy from a licensed NJ dealer", "Exoticar Auto Group in Paterson handles title and registration for you, offers warranties and accepts trade-ins.", [("Browse inventory", "inv"), ("Warranty options", "warranty")]),
  related=["nj-used-car-lemon-law", "trading-in-your-car-nj", "how-to-read-a-vehicle-history-report"]),

G(slug="gap-insurance-explained", title="GAP insurance explained: do you need it on a used car?",
  short="GAP insurance explained", icon="shield", bg="#1d3a6e", mins=4,
  desc="What GAP coverage does, when it is worth buying on a used car loan, where to buy it, and how to cancel it for a refund if you pay the loan off early.",
  lede="If your car is totaled or stolen, insurance pays what the car is worth, not what you owe. GAP covers the difference.",
  body="""
<h2>How the gap happens</h2>
<p>Cars lose value quickly, and loans pay down slowly at first. If you put little money down, roll in <a href="../guides/trading-in-your-car-nj.html">negative equity from a trade-in</a> or take a long loan, you can owe more than the car is worth for a year or more. If the car is totaled, your insurer pays its actual cash value, and you are still responsible for the rest of the loan.</p>
<h2>When GAP makes sense</h2>
<ul>
<li>Your down payment was less than about 20 percent</li>
<li>Your loan is 60 months or longer</li>
<li>You rolled a previous loan balance into this one</li>
</ul>
<h2>When you can skip it</h2>
<ul>
<li>You made a large down payment</li>
<li>The loan is short and the car is inexpensive</li>
<li>You could cover a shortfall from savings</li>
</ul>
<h2>Where to buy it</h2>
<p>GAP is offered by dealers, and often by auto insurers and credit unions too. Compare prices. It is always optional and cannot be required to approve your loan.</p>
<h2>Cancel it when you no longer need it</h2>
<p>Once you owe less than the car is worth, or when you pay off or refinance the loan, ask about canceling. Many GAP products refund the unused portion.</p>
{dealer}
""",
  dealer=("Questions about financing?", "Exoticar Auto Group's finance team in Paterson can walk you through loan options and optional coverage.", [("Apply for financing", "finance"), ("Contact the dealer", "contact")]),
  related=["bad-credit-car-loans-nj", "extended-warranty-used-car-worth-it", "how-much-car-can-i-afford"]),

G(slug="first-car-no-credit-history", title="Buying your first car with no credit history",
  short="First car with no credit", icon="credit", bg="#3f6212", mins=5,
  desc="No credit is not bad credit. How first-time buyers in New Jersey can get approved for a car loan: proof of income, down payment, co-signers and first-time buyer programs.",
  lede="Lenders cannot judge a credit history you do not have yet. So you show them other proof that you will pay.",
  body="""
<h2>No credit is not the same as bad credit</h2>
<p>A "thin file" just means there is not much data. Many lenders have first-time buyer programs designed for students, recent graduates and people new to the country.</p>
<h2>What lenders look for instead</h2>
<ul>
<li><b>Steady income:</b> recent pay stubs, ideally six months or more at the same job</li>
<li><b>Stable address:</b> a lease or utility bills in your name</li>
<li><b>A down payment:</b> 10 to 20 percent makes a big difference</li>
<li><b>A reasonable car:</b> a modest price relative to your income</li>
</ul>
<h2>Consider a co-signer carefully</h2>
<p>A parent or relative with good credit can co-sign to help you qualify or get a lower rate. Make sure they understand they are fully responsible if you miss payments, and that the loan appears on their credit too.</p>
<h2>Build credit before you shop</h2>
<p>Even a few months helps. A secured credit card used lightly and paid in full each month can start a credit history quickly. Being added as an authorized user on a family member's long-standing card can help too.</p>
<h2>Choose a car that is cheap to own</h2>
<p>Insurance for new drivers in New Jersey can be expensive. A reliable sedan like a <a href="../cars/toyota-corolla-2014-2019.html">Toyota Corolla</a> or <a href="../cars/honda-civic-2012-2015.html">Honda Civic</a> is cheaper to insure and run than a sporty coupe or a luxury SUV.</p>
{dealer}
""",
  dealer=("First-time buyers welcome", "Exoticar Auto Group in Paterson works with lenders that offer options for buyers with no credit history.", [("Apply for financing", "finance"), ("Cars under $10,000", "u10")]),
  related=["bad-credit-car-loans-nj", "how-much-car-can-i-afford", "best-used-cars-under-10000-nj"]),

G(slug="how-to-spot-a-flood-damaged-car", title="How to spot a flood-damaged used car",
  short="Spotting a flood-damaged car", icon="checklist", bg="#0f6b5c", mins=5,
  desc="After big storms, flood cars get cleaned up and resold. The signs of water damage to look and smell for, and how to check a car's title and history.",
  lede="New Jersey knows floods. After every major storm, water-damaged cars find their way back onto the market. Here is how to keep one out of your driveway.",
  body="""
<h2>Why flood cars are a problem</h2>
<p>Water, especially salt water, gets into wiring, computers, sensors and bearings. Problems can show up months later and keep coming back. A flood car may run fine on the test drive.</p>
<h2>Use your nose first</h2>
<p>A musty, mildew smell, or a heavy air freshener smell covering something up, is a classic sign.</p>
<h2>Look in the places that are hard to clean</h2>
<ul>
<li>Under the carpets and floor mats: dampness, stains or new carpet in an older car</li>
<li>The spare tire well in the trunk: rust, silt or a water line</li>
<li>Seat mounting bolts and seat tracks: rust that should not be there</li>
<li>Inside the headlights and taillights: fogging or a water line</li>
<li>Under the dashboard: mud, silt or corrosion on wiring connectors</li>
</ul>
<h2>Test the electronics</h2>
<p>Try every window, lock, light, gauge, speaker and screen. Flickering or intermittent faults are a warning.</p>
<h2>Check the title and history</h2>
<p>A flood brand on the title is the clearest sign, but cars are sometimes moved across states to "wash" the title. Read the <a href="../guides/how-to-read-a-vehicle-history-report.html">history report</a> for registrations in storm-hit areas, and you can also check the VIN against the free NICB VINCheck service, which flags cars reported as total losses by participating insurers.</p>
<h2>When in doubt, get it inspected</h2>
<p>A mechanic can spot corrosion you cannot. Use our <a href="../guides/used-car-inspection-checklist.html">inspection checklist</a> and do not skip the professional look on any car that raises questions.</p>
{dealer}
""",
  dealer=("Inspected cars in Paterson", "Every car at Exoticar Auto Group is inspected before it goes on the lot. Come see for yourself.", [("Browse inventory", "inv"), ("Get directions", "directions")]),
  related=["how-to-read-a-vehicle-history-report", "used-car-inspection-checklist", "nj-used-car-lemon-law"]),

G(slug="nj-car-inspection-guide", title="New Jersey car inspections: when you need one and how to pass",
  short="NJ car inspection guide", icon="checklist", bg="#7a3e9d", mins=5,
  desc="How New Jersey vehicle inspections work: the five-year rule for new cars, every-two-years inspections, state vs private facilities, and tips to pass the first time.",
  lede="New Jersey's inspection is mostly about emissions, and most cars pass easily if you prepare. Here is what to expect.",
  body="""
<h2>How often</h2>
<p>According to the NJ MVC, passenger vehicles need an inspection every two years. New vehicles get their first inspection after five years. Your inspection sticker on the windshield shows the month and year you are due.</p>
<h2>Where to go</h2>
<p>You can use a state-run inspection center, which does not charge for the inspection, or a licensed private inspection facility (often a repair shop), which charges a fee but may be more convenient. The MVC's website lists locations and wait times.</p>
<h2>What gets checked</h2>
<p>For most gasoline cars, the main test reads the car's onboard diagnostics (OBD) system through the port under the dashboard, looking for emissions-related faults. A gas cap check is part of it as well.</p>
<h2>Tips to pass the first time</h2>
<ul>
<li><b>No check engine light.</b> If it is on, get the code read and fixed first; it is the most common reason for failing.</li>
<li><b>Drive before you go.</b> If the battery was recently disconnected or a repair cleared the codes, the car needs normal driving (often a few days) for its monitors to be "ready".</li>
<li><b>Tighten the gas cap</b> and replace it if the seal is cracked.</li>
<li><b>Bring your documents:</b> license, registration and insurance card.</li>
</ul>
<h2>If you fail</h2>
<p>You will get a report showing what failed and a deadline to fix it and come back for a re-inspection.</p>
<h2>Buying a used car?</h2>
<p>Ask when the car's next inspection is due, and check that there are no warning lights on the dashboard during your <a href="../guides/used-car-inspection-checklist.html">pre-purchase inspection</a>.</p>
{dealer}
""",
  dealer=("Shop used cars in Paterson", "Exoticar Auto Group inspects every car before it goes on sale. Browse current inventory online.", [("Browse inventory", "inv"), ("Warranty options", "warranty")]),
  related=["used-car-inspection-checklist", "nj-car-sales-tax-title-registration-fees", "winter-car-care-new-jersey"]),

G(slug="after-you-buy-registration-temp-tags-nj", title="Just bought a used car in New Jersey? Your first-week checklist",
  short="After you buy: first-week checklist", icon="receipt", bg="#334155", mins=4,
  desc="What to do after buying a used car in New Jersey: insurance, temporary tags, registration and plates, title, inspection date, recalls and the first oil change.",
  lede="Congratulations on the new ride. A few quick steps in the first week will save you trouble later.",
  body="""
<ol>
<li><b>Insurance before you drive away.</b> New Jersey requires it, and a lender will require full coverage. Keep your insurance card in the car.</li>
<li><b>Temporary tags.</b> If your plates are not ready, the dealer may issue temporary tags. Note the expiration date printed on them and follow up if your registration has not arrived in time.</li>
<li><b>Registration and plates.</b> When you buy from a dealer, they normally process the title and registration with the MVC. If you bought privately, you need to visit the MVC yourself with the signed title, proof of insurance and ID, and pay the sales tax there. Fees are in our <a href="../guides/nj-car-sales-tax-title-registration-fees.html">NJ taxes and fees guide</a>.</li>
<li><b>Title.</b> If you financed, the lender holds the title until the loan is paid off. Keep your paperwork in a safe place.</li>
<li><b>Check the inspection date</b> on the windshield sticker and put it in your calendar. See our <a href="../guides/nj-car-inspection-guide.html">NJ inspection guide</a>.</li>
<li><b>Look up recalls</b> using your VIN at nhtsa.gov/recalls. Repairs for open recalls are free at a franchised dealer for that brand.</li>
<li><b>Start a maintenance record.</b> Note the mileage and plan your first oil change. Keeping receipts helps resale value.</li>
<li><b>Set up automatic loan payments</b> so you never miss one. On-time payments are one of the best ways to build credit.</li>
</ol>
{dealer}
""",
  dealer=("Bought from us?", "Exoticar Auto Group handles title and registration for cars sold at our Paterson lot. Reach out with any questions.", [("Contact the dealer", "contact"), ("Warranty options", "warranty")]),
  related=["nj-car-sales-tax-title-registration-fees", "nj-car-inspection-guide", "bad-credit-car-loans-nj"]),

G(slug="winter-car-care-new-jersey", title="Getting your car ready for a New Jersey winter",
  short="Winter car care for NJ", icon="wrench", bg="#1d3a6e", mins=5,
  desc="A New Jersey winter car checklist: battery, tires, wipers, coolant, undercarriage washes against road salt, and what to keep in the trunk.",
  lede="Cold mornings, nor'easters and a season of road salt are hard on any car. An hour of prep in November pays off all winter.",
  body="""
<h2>Battery</h2>
<p>Cold weather cuts a battery's power just as the engine needs more to start. If yours is over four or five years old, have it tested; most parts stores do it free.</p>
<h2>Tires</h2>
<p>Check tread with a quarter: if you can see the top of Washington's head, consider replacing them before the snow comes. Check pressure monthly, since it drops in the cold. All-wheel-drive owners, remember good tires matter more than drive type for stopping.</p>
<h2>Wipers and washer fluid</h2>
<p>Replace streaky wipers and fill up with winter washer fluid rated well below freezing.</p>
<h2>Coolant</h2>
<p>Make sure the coolant is at the right level and mix. A shop can test its freeze protection quickly.</p>
<h2>Fight the salt</h2>
<p>New Jersey roads are heavily salted, and salt causes the rust that shortens car lives here. Wash the car, including the undercarriage, every couple of weeks in winter and after big storms. A coat of wax in the fall helps the paint.</p>
<h2>Keep in the trunk</h2>
<ul>
<li>Ice scraper and snow brush</li>
<li>Phone charger, flashlight and blanket</li>
<li>Small shovel and a bag of sand or cat litter for traction</li>
<li>Jumper cables or a portable jump starter</li>
</ul>
<h2>Clear the whole car</h2>
<p>New Jersey law requires drivers to remove snow and ice from their vehicle, including the roof, before driving, and fines can apply if it flies off and hits someone.</p>
<h2>Thinking about a winter-ready car?</h2>
<p>All-wheel-drive and 4x4 options like the <a href="../cars/honda-cr-v-2012-2016.html">Honda CR-V</a>, <a href="../cars/jeep-wrangler-unlimited-jk.html">Jeep Wrangler</a> and <a href="../cars/bmw-x5-f15-2014-2018.html">BMW X5</a> are popular here for a reason.</p>
{dealer}
""",
  dealer=("Winter-ready cars in Paterson", "Exoticar Auto Group stocks all-wheel-drive and 4x4 vehicles for North Jersey winters.", [("Browse inventory", "inv"), ("Find a car for me", "finder")]),
  related=["nj-car-inspection-guide", "used-car-inspection-checklist", "jeep-wrangler-unlimited-jk"]),

G(slug="buying-a-used-hybrid", title="Buying a used hybrid: what to know about batteries, savings and reliability",
  short="Buying a used hybrid", icon="calc", bg="#3f6212", mins=5,
  desc="Is a used hybrid a good buy? How hybrid batteries age, how to check one, what fuel savings look like for New Jersey commuters, and which used hybrids hold up best.",
  lede="Used hybrids can save serious money on gas. The question everyone asks is the battery. Here is the honest answer.",
  body="""
<h2>How long do hybrid batteries last?</h2>
<p>Many hybrid batteries last well beyond 150,000 miles, and some go much longer. Heat is harder on them than cold, and cars that sat unused for long periods can suffer. Federal rules require hybrid batteries to carry a long manufacturer warranty when new, typically 8 years/100,000 miles, and some states require longer, so a newer used hybrid may still be covered. Check the details for the exact car.</p>
<h2>How to check the battery</h2>
<ul>
<li>Watch the battery gauge on the test drive: it should charge and discharge smoothly, not swing from full to empty quickly.</li>
<li>Listen for the battery cooling fan running constantly, and check that its intake vent (often near the rear seat) is not clogged with dust or pet hair.</li>
<li>Ask a hybrid-savvy mechanic to run a battery health check during the <a href="../guides/used-car-inspection-checklist.html">pre-purchase inspection</a>.</li>
</ul>
<h2>Do the savings add up?</h2>
<p>For stop-and-go driving, like Paterson streets or rush hour on Route 46, hybrids shine. If you drive mostly at steady highway speeds, the gap with a regular efficient car is smaller. Compare the price difference with your expected yearly fuel savings.</p>
<h2>Good used hybrids to consider</h2>
<p>Toyota's hybrids (Prius, Camry Hybrid, RAV4 Hybrid) have the strongest long-term reputation. The Camry Hybrid from the 2007 to 2011 generation covered in our <a href="../cars/toyota-camry-2007-2011.html">Camry review</a> can be a bargain, if the battery checks out.</p>
<h2>Repair costs</h2>
<p>If a battery does need replacing, refurbished and aftermarket options cost much less than new dealer parts. Factor that possibility into the price you pay.</p>
{dealer}
""",
  dealer=("Fuel-efficient cars in Paterson", "Exoticar Auto Group has economical used cars for North Jersey commuters. See what's in stock.", [("Browse inventory", "inv"), ("Find a car for me", "finder")]),
  related=["toyota-camry-2007-2011", "how-much-car-can-i-afford", "used-car-inspection-checklist"]),

G(slug="car-loan-terms-glossary", title="Car loan terms explained: a plain-English glossary",
  short="Car loan terms glossary", icon="receipt", bg="#9c2a1a", mins=5,
  desc="APR, term, principal, negative equity, LTV, pre-approval and more: the car financing terms you'll hear at the dealership, explained simply.",
  lede="Financing paperwork is full of jargon. Here is what each term actually means for your wallet.",
  body="""
<dl class="spec" style="font-size:17px;gap:14px 18px">
<dt>APR</dt><dd style="font-weight:400">Annual percentage rate: the yearly cost of borrowing, including interest and certain fees. The number to compare between offers.</dd>
<dt>Term</dt><dd style="font-weight:400">How many months you have to repay, such as 36, 48, 60 or 72. Longer terms mean lower payments but more total interest.</dd>
<dt>Principal</dt><dd style="font-weight:400">The amount you borrow: the out-the-door price minus your down payment and trade-in.</dd>
<dt>Down payment</dt><dd style="font-weight:400">Cash you pay up front. It lowers the principal and can improve your approval.</dd>
<dt>Pre-approval</dt><dd style="font-weight:400">A lender's conditional offer before you pick a car, so you know your budget.</dd>
<dt>Subprime</dt><dd style="font-weight:400">Lending to borrowers with lower credit scores, usually at higher rates. See <a href="../guides/bad-credit-car-loans-nj.html">bad credit car loans in NJ</a>.</dd>
<dt>Negative equity</dt><dd style="font-weight:400">Owing more on a car than it is worth. Sometimes called being "upside down".</dd>
<dt>LTV</dt><dd style="font-weight:400">Loan-to-value: the loan amount compared with the car's value. Lenders set limits on it.</dd>
<dt>Lien</dt><dd style="font-weight:400">The lender's legal claim on the car until the loan is paid. In NJ the title fee is $85 with a lien instead of $60.</dd>
<dt>Co-signer</dt><dd style="font-weight:400">A second person who agrees to repay if you don't, helping you qualify.</dd>
<dt>GAP</dt><dd style="font-weight:400">Optional coverage for the difference between what you owe and what insurance pays if the car is totaled. See <a href="../guides/gap-insurance-explained.html">GAP insurance explained</a>.</dd>
<dt>Service contract</dt><dd style="font-weight:400">An optional plan that pays for certain repairs. See <a href="../guides/extended-warranty-used-car-worth-it.html">are extended warranties worth it?</a></dd>
<dt>Doc fee</dt><dd style="font-weight:400">The dealer's charge for paperwork. Not capped in New Jersey; include it when comparing prices.</dd>
<dt>Out-the-door price</dt><dd style="font-weight:400">The total you pay: car, fees, tax and MVC charges. Try our <a href="../tools/out-the-door-calculator.html">calculator</a>.</dd>
</dl>
{dealer}
""",
  dealer=("Financing made simple", "Exoticar Auto Group's finance team explains every line before you sign. Apply online in minutes.", [("Apply for financing", "finance"), ("Browse inventory", "inv")]),
  related=["bad-credit-car-loans-nj", "gap-insurance-explained", "how-much-car-can-i-afford"]),

G(slug="first-car-for-a-teen-driver-nj", title="Choosing a first car for a teen driver in New Jersey",
  short="First car for a teen driver", icon="shield", bg="#c2410c", mins=5,
  desc="How to pick a safe, affordable used car for a new driver in New Jersey: safety features to look for, cars to avoid, insurance costs and NJ's graduated license rules.",
  lede="For a new driver, the best first car is safe, boring and cheap to insure. Here is how to find one.",
  body="""
<h2>New Jersey's graduated license, briefly</h2>
<p>New Jersey uses a graduated driver license (GDL) system with a permit stage and a probationary stage before a full license, along with limits on passengers and late-night driving and a requirement to display red GDL decals on the plates. Check the NJ MVC for the current rules for your teen's stage.</p>
<h2>Safety first</h2>
<ul>
<li><b>Electronic stability control.</b> It helps prevent skids and became standard on new cars from the 2012 model year. Make it a must-have.</li>
<li><b>Side and curtain airbags.</b></li>
<li><b>Good crash test scores</b> from IIHS and NHTSA for the exact model year.</li>
<li><b>Midsize over tiny.</b> Bigger, heavier cars generally protect occupants better in a crash. Avoid high-horsepower cars that encourage speeding.</li>
</ul>
<h2>Insurance is the hidden cost</h2>
<p>Adding a teen to a policy in New Jersey can be expensive. Get quotes before you buy: a four-door sedan usually costs far less to insure than a coupe or a sporty car. Ask about good student and driver training discounts.</p>
<h2>Good first-car candidates</h2>
<p>Midsize and compact sedans with strong reliability records fit well: the <a href="../cars/toyota-camry-2007-2011.html">Toyota Camry</a>, <a href="../cars/honda-accord-2013-2017.html">Honda Accord</a>, <a href="../cars/toyota-corolla-2014-2019.html">Toyota Corolla</a> and <a href="../cars/honda-civic-2012-2015.html">Honda Civic sedan</a>. Small SUVs like the <a href="../cars/honda-cr-v-2012-2016.html">Honda CR-V</a> work too.</p>
<h2>Do not skip the inspection</h2>
<p>Tires and brakes matter most for a new driver. Use our <a href="../guides/used-car-inspection-checklist.html">inspection checklist</a> and replace anything worn before handing over the keys.</p>
{dealer}
""",
  dealer=("Safe, affordable first cars", "Exoticar Auto Group in Paterson has reliable sedans at budget-friendly prices. We can help you find the right one.", [("Cars under $10,000", "u10"), ("Find a car for me", "finder")]),
  related=["best-used-cars-under-10000-nj", "how-much-car-can-i-afford", "used-car-inspection-checklist"]),

G(slug="nj-car-insurance-requirements", title="New Jersey car insurance requirements: Basic vs Standard policy explained",
  short="NJ car insurance requirements", icon="shield", bg="#1d3a6e", mins=6,
  desc="What car insurance New Jersey requires, the difference between the Basic and Standard policy, PIP and the right to sue, what lenders require, and penalties for driving uninsured.",
  lede="You cannot register or drive a car in New Jersey without insurance. Here is what the law requires and how to choose coverage that actually protects you.",
  body="""
<h2>Insurance comes before the keys</h2>
<p>New Jersey requires every registered vehicle to carry auto insurance, and you need proof of coverage to register a car at the MVC. If you are buying a used car, line up a policy before you pick it up so you can drive it home legally. Most insurers can start coverage the same day once you have the VIN.</p>
<h2>Two policy types: Basic and Standard</h2>
<p>New Jersey is unusual in offering two kinds of auto policy. The NJ Department of Banking and Insurance (DOBI) describes them like this:</p>
<h3>Basic Policy</h3>
<ul>
<li>Personal injury protection (PIP): $15,000 per person, per accident, with up to $250,000 for certain serious injuries.</li>
<li>Property damage liability: $5,000 per accident.</li>
<li>Bodily injury liability: not included, though $10,000 for all persons per accident is available as an option.</li>
<li>No uninsured or underinsured motorist coverage.</li>
</ul>
<p>The Basic Policy is cheaper, but DOBI warns that without bodily injury liability you could be personally responsible if you injure someone, your insurer will not provide a lawyer if you are sued, and your assets and wages could be at risk. It mainly suits people with few assets and few family responsibilities.</p>
<h3>Standard Policy</h3>
<p>Per DOBI's current consumer guide, the lowest limits on a Standard Policy are:</p>
<ul>
<li>Bodily injury liability: $35,000 per person and $70,000 per accident.</li>
<li>Property damage liability: $25,000 per accident.</li>
<li>PIP: as low as $15,000, and up to $250,000 or more.</li>
<li>Uninsured and underinsured motorist coverage, available up to your liability limits.</li>
</ul>
<p>These minimums have risen in recent years, so confirm the current numbers on DOBI's website or with your agent.</p>
<h2>PIP and your health insurance</h2>
<p>PIP pays medical bills for you and your passengers after a crash, no matter who caused it. On a Standard Policy you can choose a higher or lower PIP limit, and in some cases you can make your own health insurance the primary payer to lower your premium. DOBI notes that Medicare and Medicaid cannot be used that way, so check with your health plan before choosing that option.</p>
<h2>The right to sue</h2>
<p>New Jersey policies ask you to choose a lawsuit option. The Limited Right to Sue (also called Limitation on Lawsuit) costs less but restricts when you can sue for pain and suffering after a crash; unlimited costs more. If you leave the choice blank on your coverage selection form, the limited option applies by law. Read the definitions on your form carefully before signing.</p>
<h2>What your lender will require</h2>
<p>The state minimums protect other people, not your car. If you finance a car, your lender will almost always require collision and comprehensive coverage, usually with a maximum deductible, until the loan is paid off. If you owe more than the car is worth, also look at <a href="../guides/gap-insurance-explained.html">GAP insurance</a>.</p>
<h2>Penalties for driving uninsured</h2>
<p>Under New Jersey law, a first offense for driving without insurance can bring a fine of $300 to $1,000, community service, and a license suspension of up to a year, which a court can reduce if you show proof of insurance. Penalties are steeper for repeat offenses. It is never worth the risk.</p>
<h2>Shopping tips</h2>
<ul>
<li>Get quotes on the exact car before you buy. A sports car or luxury model can cost far more to insure than a sedan.</li>
<li>Compare the same limits and deductibles across companies.</li>
<li>Ask about discounts for bundling, good students, safety features and defensive driving courses.</li>
<li>Have your declarations page ready at the dealership; you will need it to register. See our <a href="../guides/after-you-buy-registration-temp-tags-nj.html">first-week checklist</a>.</li>
</ul>
<p>DOBI also lists a Special Policy for certain Medicaid recipients at $365 a year. It has limited coverage, so check eligibility and what it pays for on DOBI's site.</p>
{dealer}
""",
  dealer=("Buying your next car?", "Exoticar Auto Group in Paterson can walk you through financing, warranty and paperwork so you drive away covered.", [("Apply for financing", "finance"), ("Browse inventory", "inv")]),
  related=["gap-insurance-explained", "after-you-buy-registration-temp-tags-nj", "how-much-car-can-i-afford"]),

G(slug="ftc-buyers-guide-window-sticker", title="The Buyers Guide sticker: what it says before you buy used",
  short="The Buyers Guide window sticker", icon="tag", bg="#0f6b5c", mins=5,
  desc="How to read the FTC Buyers Guide on a used car at a dealer: as is vs. warranty, the percentage the dealer pays, service contracts, and what it means in New Jersey.",
  lede="That form in the window of a used car is not an ad. It tells you who pays if something breaks, and it becomes part of your contract.",
  body="""
<h2>What the Buyers Guide is</h2>
<p>The Federal Trade Commission's Used Car Rule applies to dealers who sell more than five used vehicles in a 12-month period. They must post a Buyers Guide on each used car before it is displayed for sale or shown to a customer. It has to be in plain view with both sides visible, for example hung from the mirror or attached to a side window. A form tucked in the glove box does not count.</p>
<p>Private sellers do not have to provide one, which is one of the differences covered in <a href="../guides/private-seller-vs-dealer-nj.html">private seller vs. dealer</a>.</p>
<h2>Start with the warranty boxes</h2>
<p>The most important part of the form is which box is checked.</p>
<ul>
<li><b>As Is - No Dealer Warranty.</b> The dealer is not promising to pay for any repairs after the sale. If the transmission fails next week, the bill is yours unless another warranty, service contract or law covers it.</li>
<li><b>Implied Warranties Only.</b> Used in states that limit as-is sales. The dealer makes no specific written promises, but basic unwritten protections still apply, such as the promise that a car will do what a car is supposed to do.</li>
<li><b>Warranty.</b> The dealer is offering a written warranty. The form should tell you whether it is full or limited, what share of parts and labor the dealer pays, which systems are covered, and for how long.</li>
</ul>
<p>Read the percentages closely. If a limited warranty pays 50 percent of parts and labor, a covered $1,200 repair would still cost you $600. Ask whether there is also a deductible and where the repair has to be done.</p>
<h2>How this fits with New Jersey law</h2>
<p>New Jersey's Used Car Lemon Law requires dealers to give a minimum written warranty on many used cars. Broadly, it covers cars sold by a dealer for more than $3,000 that are seven model years old or newer, have 100,000 miles or less and have not been declared a total loss. If a car you are looking at seems to meet those tests but the as-is box is checked, ask the dealer to explain why before you go further. Older, cheaper or higher-mileage cars often fall outside the law, so an as-is sale is common for them. Our <a href="../guides/nj-used-car-lemon-law.html">NJ used car lemon law guide</a> has the full rules and warranty lengths.</p>
<h2>Service contracts are separate</h2>
<p>The form also has a box showing whether a service contract is available. A service contract, often called an extended warranty, costs extra and is not the same as a dealer warranty. There is one useful detail to know: according to the FTC, if you buy a service contract from the dealer within 90 days of buying the car, the dealer cannot eliminate implied warranties on the systems that contract covers.</p>
<h2>Turn the form over</h2>
<p>The Buyers Guide lists the major systems of a car and some of the serious problems that can occur in each. Use it as a reminder of what your mechanic should look at. It also gives the dealership's name and address and tells you whom to contact with a complaint after the sale.</p>
<h2>Get promises in writing</h2>
<p>If a salesperson says the dealer will replace the tires or fix the air conditioning, ask for it to be written on the Buyers Guide. The FTC warns that spoken promises are hard to enforce. The sales contract must state that the information on the window form is part of the contract and overrides anything in the contract that conflicts with it, so what is written there matters.</p>
<h2>A five-step check before you sign</h2>
<ol>
<li>Find the Buyers Guide on the car and take a photo of both sides.</li>
<li>Check which warranty box is marked, and read the coverage, percentage and length.</li>
<li>Ask for an independent inspection. The FTC recommends one even when you have a history report. Bring our <a href="../guides/used-car-inspection-checklist.html">inspection checklist</a> along.</li>
<li>If you negotiated any change in coverage, make sure the final form shows it.</li>
<li>Take the original or a copy home. The dealer must give you one, and it must reflect the final terms.</li>
</ol>
<p>If the sale is conducted in Spanish, the dealer must post the Buyers Guide in Spanish, so ask for that version if you need it.</p>
{dealer}
<p class="note">This is general information, not legal advice. See the FTC's used car pages at consumer.ftc.gov and the NJ Division of Consumer Affairs for current rules.</p>
""",
  dealer=("Ask us what is covered", "At Exoticar Auto Group in Paterson, you can ask what warranty or service contract options go with any car you are considering.", [("Warranty options", "warranty"), ("Browse inventory", "inv")]),
  related=["nj-used-car-lemon-law", "extended-warranty-used-car-worth-it", "private-seller-vs-dealer-nj"]),

G(slug="salvage-rebuilt-title-cars-nj", title="Salvage and rebuilt title cars in New Jersey: worth it?",
  short="Salvage and rebuilt titles in NJ", icon="receipt", bg="#7a3e9d", mins=6,
  desc="What a salvage title means in New Jersey, the MVC inspection a repaired car must pass, the $200 fee, and the insurance, loan and resale risks to weigh first.",
  lede="A branded title can make a nice car look like a steal. Sometimes it is. Here is how the process works in New Jersey and what to check before you take the risk.",
  body="""
<h2>What makes a car salvage</h2>
<p>The NJ Motor Vehicle Commission (MVC) describes a salvage vehicle as one that has been wrecked, destroyed or damaged so badly that the insurance company considers it uneconomical to repair. State rules also treat a car reported stolen as a salvage vehicle, even though some stolen cars come back with little damage. The title usually shows the word "salvage" across it.</p>
<p>The label is about money as much as damage. An older car with a low value can be totaled by a repair that would be routine on a newer one. That is why two salvage cars can be in very different condition, and why the reason behind the title matters.</p>
<h2>Salvage is not the same as rebuilt</h2>
<ul>
<li><b>Salvage title:</b> the car has not completed the state's process for returning to the road. In New Jersey it cannot get a normal registration in this condition. The rules allow a temporary registration so it can get to its inspection.</li>
<li><b>Repaired and inspected:</b> people usually call this a rebuilt title. After a damaged salvage car is repaired and passes the state's salvage inspection, New Jersey can issue a certificate of ownership that can be used to register it, but that document still carries a salvage designation.</li>
</ul>
<p>In other words, repairs do not wipe the history clean. Be wary of anyone who says the brand will simply go away.</p>
<h2>What New Jersey requires after repairs</h2>
<p>According to the MVC's current salvage inspection form, the owner needs:</p>
<ul>
<li>A New Jersey salvage title</li>
<li>Color photos of the car before and after repairs</li>
<li>Bills of sale for major replacement parts, including the VIN of the donor car for used parts where it is available</li>
<li>A $200 inspection fee for a car, which is non-refundable</li>
</ul>
<p>The paperwork is emailed to an inspection site and approved before an appointment is made. The form lists sites in Secaucus, Eatontown and Winslow. Secaucus is the closest of the three to Paterson. Fees and steps can change, so check the MVC's salvage page first.</p>
<p>One point surprises many buyers: state rules describe this inspection as a check of the vehicle's identification number and the origin of its major parts. It helps catch stolen cars and stolen parts. Do not treat it as proof that the repairs were done well.</p>
<h2>The hidden costs</h2>
<ul>
<li><b>Insurance.</b> Some companies will not write collision or comprehensive coverage on a branded title, or may pay less after a loss. Call with the VIN and get an answer before you buy.</li>
<li><b>Financing.</b> Many lenders avoid branded titles. If you need a loan, ask first.</li>
<li><b>Resale.</b> The brand that lowers your price will also lower the next buyer's offer.</li>
<li><b>Legal protection.</b> New Jersey's <a href="../guides/nj-used-car-lemon-law.html">Used Car Lemon Law</a> does not cover a car that has been declared a total loss.</li>
</ul>
<h2>If you are still interested</h2>
<ol>
<li><b>See the actual title,</b> not a photo or a promise that it is on the way. The name on it should match the seller's ID.</li>
<li><b>Find out why it was branded.</b> Theft, a collision and a flood carry very different risks. Flood damage can keep causing electrical trouble for years, so read <a href="../guides/how-to-spot-a-flood-damaged-car.html">how to spot a flood-damaged car</a>.</li>
<li><b>Ask for the paper trail:</b> the before photos, parts receipts, repair invoices and any insurance estimate. A careful rebuilder should have them, because the state asks for much of the same.</li>
<li><b>Run a history report</b> and compare it with the seller's story. Watch for a brand from another state that is missing from the current title.</li>
<li><b>Pay for an independent inspection</b> on a lift, ideally at a body shop. Ask about frame straightness, weld quality, airbags and warning lights.</li>
<li><b>Get insurance and loan answers in writing</b> before you hand over a deposit.</li>
</ol>
<h2>So, is it worth it?</h2>
<p>For most people buying one car to get to work, no. A clean-title car that is a little older or has more miles is usually easier to insure, finance and sell. A repaired salvage car can make sense for a cash buyer who knows cars, has full repair records and plans to keep it for a long time. If the seller cannot explain the damage or show you receipts, walk away.</p>
{dealer}
<p class="note">General information, not legal advice. Confirm current requirements at nj.gov/mvc or with the MVC's Special Title Unit.</p>
""",
  dealer=("Compare your options first", "Before taking a chance on a branded title, see what affordable used cars Exoticar Auto Group has in Paterson. Ask to see the history of any car you like.", [("Cars under $10,000", "u10"), ("Find a car for me", "finder")]),
  related=["how-to-read-a-vehicle-history-report", "how-to-spot-a-flood-damaged-car", "nj-used-car-lemon-law"]),
]
