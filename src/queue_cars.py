"""Queued car reviews (published on dates set in schedule.py)."""

def C(**k):
    k["section"] = "cars"
    return k

QUEUE_CARS = [
C(slug="toyota-corolla-2014-2019", title="Used Toyota Corolla 2014 to 2019 review: the easy choice",
  short="Toyota Corolla 2014 to 2019", kind="sedan", bg="#1d3a6e", mins=5,
  desc="Buying a used 2014 to 2019 Toyota Corolla? Engines and transmissions, the 2017 safety upgrade, what to inspect and why it's one of the cheapest cars to own in New Jersey.",
  lede="The 11th-generation Corolla will never thrill you. It will start every morning, sip gas and cost almost nothing to fix, which is exactly why people buy it.",
  specs=[("Years", "2014 to 2019"), ("Body", "Compact sedan"), ("Engine", "1.8L 4-cyl (132 to 140 hp)"), ("Transmission", "CVT; 4-speed auto on some 2014 to 2016 L; manual"), ("Typical MPG", "About 28 to 30 city, 36 to 40 highway"), ("Seats", "5")],
  good=["Outstanding reliability record", "Low running and insurance costs", "Roomy rear seat for the class", "Standard safety tech from 2017"],
  bad=["Slow acceleration", "Road noise at highway speeds", "Plain interior"],
  body="""
<h2>The 2017 update is worth seeking out</h2>
<p>From the 2017 model year, every Corolla came standard with Toyota Safety Sense-P: automatic emergency braking with pedestrian detection, lane departure alert, automatic high beams and adaptive cruise control. That is a lot of safety for a budget car, and a big reason to stretch for a 2017 to 2019 if you can, especially for a <a href="../guides/first-car-for-a-teen-driver-nj.html">teen driver</a>.</p>
<h2>Powertrain</h2>
<p>Most Corollas use a 1.8-liter four-cylinder and a CVT. The LE Eco trim tunes it for better mileage. Base L models from 2014 to 2016 used an older four-speed automatic, which is durable but less efficient. Change the CVT fluid on schedule, even though Toyota calls it long-life.</p>
<h2>What to inspect</h2>
<ul>
<li>Service records showing regular oil changes</li>
<li>Smooth, quiet CVT operation with no whine or hesitation</li>
<li>Rear brakes (some trims use drums) and tire wear</li>
<li>Rust and curb damage, common on city-driven commuter cars</li>
<li>Open recalls at nhtsa.gov/recalls</li>
</ul>
<h2>Who it is for</h2>
<p>Anyone who values low costs over excitement: commuters, students, first-time buyers and ride-share drivers. It pairs nicely with our advice on <a href="../guides/how-much-car-can-i-afford.html">how much car you can afford</a>.</p>
{dealer}
""",
  dealer=("Affordable Toyotas in Paterson", "Exoticar Auto Group stocks reliable compact sedans when they come in. Ask us to find a Corolla for you.", [("Find a car for me", "finder"), ("Cars under $10,000", "u10")]),
  related=["honda-civic-2012-2015", "toyota-camry-2007-2011"]),

C(slug="lincoln-mkz-2013-2016", title="Used Lincoln MKZ 2013 to 2016 review: affordable American luxury",
  short="Lincoln MKZ 2013 to 2016", kind="sedan", bg="#334155", mins=5,
  desc="A used Lincoln MKZ (2013 to 2016) can be a luxury bargain. Engines including the hybrid, AWD for NJ winters, the MyLincoln Touch system and what to inspect.",
  lede="The second-generation MKZ gives you a quiet, stylish luxury sedan for the price of a used economy car. Here is how to pick a good one.",
  specs=[("Years", "2013 to 2016"), ("Body", "Midsize luxury sedan"), ("Engines", "2.0L turbo 4-cyl, 3.7L V6, 2.0L hybrid"), ("Transmission", "6-speed automatic; CVT (hybrid)"), ("Drive", "FWD, available AWD"), ("Seats", "5")],
  good=["Quiet, comfortable ride", "Distinctive styling", "Available AWD for winter", "Excellent hybrid fuel economy"],
  bad=["MyLincoln Touch can be laggy", "Tight rear headroom", "Fast depreciation (good for buyers)"],
  body="""
<h2>Pick your powertrain</h2>
<ul>
<li><b>2.0L turbo four:</b> the most common, with a good mix of power and economy.</li>
<li><b>3.7L V6:</b> about 300 horsepower and often paired with all-wheel drive. Smooth and strong, thirstier.</li>
<li><b>Hybrid:</b> no extra cost when new, and impressive city mileage. Front-wheel drive only. See our tips on <a href="../guides/buying-a-used-hybrid.html">buying a used hybrid</a>.</li>
</ul>
<p>The MKZ shares its platform with the Ford Fusion, so many mechanical parts are easy and affordable to find.</p>
<h2>What to inspect</h2>
<ul>
<li><b>Infotainment.</b> Test the MyLincoln Touch screen and touch-sensitive controls; software updates fixed many glitches. 2016 models moved to the improved SYNC 3 system.</li>
<li><b>Push-button gear selector.</b> Make sure every gear engages promptly.</li>
<li><b>Coolant level</b> and any sign of coolant loss on turbo four-cylinder cars.</li>
<li><b>AWD system</b> on the test drive: no clunks or binding in tight turns.</li>
<li><b>Electronics</b> such as the panoramic roof, power trunk and parking sensors.</li>
</ul>
<h2>Who it is for</h2>
<p>Drivers who want comfort and a premium feel on a tight budget. It earned a spot on our <a href="../guides/best-used-cars-under-10000-nj.html">best used cars under $10,000</a> list.</p>
{dealer}
""",
  dealer=("Luxury for less in Paterson", "Exoticar Auto Group often stocks near-luxury sedans like the Lincoln MKZ at budget prices.", [("Browse inventory", "inv"), ("Price-reduced deals", "reduced")]),
  related=["bmw-3-series-f30-2012-2018", "nissan-altima-2013-2018"]),

C(slug="honda-accord-2013-2017", title="Used Honda Accord 2013 to 2017 review: still the benchmark",
  short="Honda Accord 2013 to 2017", kind="sedan", bg="#9c2a1a", mins=5,
  desc="Everything to know about a used 2013 to 2017 Honda Accord: four-cylinder CVT vs V6, the 2016 refresh, known issues to check, and who should buy one.",
  lede="The ninth-generation Accord does almost everything well: roomy, efficient, safe and genuinely pleasant to drive. A few checks will help you get a great one.",
  specs=[("Years", "2013 to 2017"), ("Body", "Midsize sedan or coupe"), ("Engines", "2.4L 4-cyl (185 hp), 3.5L V6 (278 hp), hybrid"), ("Transmission", "CVT (4-cyl), 6-speed auto (V6), manual"), ("Typical MPG", "About 27 city, 36 highway (4-cyl)"), ("Seats", "5")],
  good=["Spacious cabin and trunk", "Efficient four-cylinder", "Strong V6 option", "Good to drive for a family sedan"],
  bad=["Two-screen infotainment on some trims can be clunky", "Some road noise", "Early CVT software issues"],
  body="""
<h2>Four-cylinder or V6?</h2>
<p>The 2.4-liter four-cylinder with a CVT is the sensible pick, with strong fuel economy and plenty of power for daily driving. The 3.5-liter V6 with a six-speed automatic is quick and smooth, at a cost in fuel. Sport trims add bigger wheels and a firmer ride.</p>
<h2>The 2016 refresh</h2>
<p>For 2016, Honda updated the styling, added Apple CarPlay and Android Auto on many trims, and made the Honda Sensing safety suite (automatic emergency braking, adaptive cruise, lane keeping) more widely available.</p>
<h2>What to inspect</h2>
<ul>
<li><b>CVT behavior:</b> some early cars had a judder that Honda addressed with software updates and, on certain years, extended coverage. Ask a Honda dealer to check the VIN.</li>
<li><b>Cold-start rattle</b> for a second or two on the 2.4L, which can point to a worn VTC actuator.</li>
<li><b>Starter and battery</b> health, and any slow cranking.</li>
<li><b>Infotainment and backup camera</b> function.</li>
<li><b>A/C</b> blowing cold.</li>
</ul>
<h2>Who it is for</h2>
<p>Families, commuters and <a href="../guides/first-car-for-a-teen-driver-nj.html">new drivers</a> who want a well-rounded sedan that holds its value.</p>
{dealer}
""",
  dealer=("Reliable sedans in Paterson", "Exoticar Auto Group carries Hondas and other dependable midsize sedans, with financing for every credit level.", [("Browse inventory", "inv"), ("Apply for financing", "finance")]),
  related=["toyota-camry-2007-2011", "nissan-altima-2013-2018"]),

C(slug="honda-cr-v-2012-2016", title="Used Honda CR-V 2012 to 2016 review: the do-everything small SUV",
  short="Honda CR-V 2012 to 2016", kind="suv", bg="#3f6212", mins=5,
  desc="A used 2012 to 2016 Honda CR-V buyer's guide: why the 2015 update matters, AWD for New Jersey winters, the issues to check, and what it's like to live with.",
  lede="Practical, efficient and dependable, the fourth-generation CR-V is one of the most sensible used SUVs you can buy in New Jersey.",
  specs=[("Years", "2012 to 2016"), ("Body", "Compact SUV"), ("Engine", "2.4L 4-cyl (185 hp)"), ("Transmission", "5-speed auto (2012 to 2014), CVT (2015 to 2016)"), ("Drive", "FWD or AWD"), ("Seats", "5")],
  good=["Huge, easy-to-load cargo area", "Good fuel economy for an SUV", "Available AWD", "Strong reliability and resale"],
  bad=["Engine noise when pushed", "Some 2015 models vibrate at idle", "Basic infotainment"],
  body="""
<h2>2012 to 2014 vs 2015 to 2016</h2>
<p>The 2015 refresh brought a more efficient direct-injection engine, a CVT, a quieter cabin, better crash protection and more features. Some 2015 models had a vibration at idle that Honda addressed with software updates. Earlier models with the five-speed automatic are simple and durable.</p>
<h2>All-wheel drive</h2>
<p>The CR-V's AWD system sends power to the rear wheels when the fronts slip. Combined with good tires, it handles North Jersey snow well. Front-wheel-drive versions are cheaper and slightly more efficient.</p>
<h2>What to inspect</h2>
<ul>
<li><b>Cold-start rattle</b> on 2012 to 2014 models, a known VTC actuator issue.</li>
<li><b>Vibration at idle</b> in Drive on 2015 and 2016 models; ask if the software update was done.</li>
<li><b>A/C performance</b>; compressor failures were reported on some cars.</li>
<li><b>Rear differential fluid</b> service history on AWD models; a groan in tight turns means it is overdue.</li>
<li><b>Rust</b> around the rear wheel arches and tailgate.</li>
</ul>
<h2>Who it is for</h2>
<p>Small families, dog owners and anyone who needs space without big-SUV fuel bills. Read our <a href="../guides/winter-car-care-new-jersey.html">winter car care tips</a> once you have one.</p>
{dealer}
""",
  dealer=("Find an SUV in Paterson", "Exoticar Auto Group carries compact SUVs and crossovers. Browse current inventory or ask us to find one.", [("Browse inventory", "inv"), ("Find a car for me", "finder")]),
  related=["ford-ecosport-2018-2022", "jeep-wrangler-unlimited-jk"]),

C(slug="bmw-3-series-f30-2012-2018", title="Used BMW 3 Series (F30, 2012 to 2018) review: the sport sedan, used",
  short="BMW 3 Series 2012 to 2018", kind="sedan", bg="#0f6b5c", mins=6,
  desc="Buying a used F30 BMW 3 Series? 328i vs 330i vs 335i/340i engines, the N20 timing chain issue, oil leaks, xDrive for winter and maintenance costs.",
  lede="The F30 3 Series is a joy to drive and now costs a fraction of its original price. Choose the right engine and service history and it can be a great used buy.",
  specs=[("Years", "2012 to 2018 (F30)"), ("Body", "Compact luxury sedan"), ("Engines", "2.0L turbo 4-cyl, 3.0L turbo 6-cyl"), ("Transmission", "8-speed automatic, manual"), ("Drive", "RWD or xDrive AWD"), ("Seats", "5")],
  good=["Excellent handling and steering", "Efficient turbo engines", "xDrive AWD for winter", "Huge used selection"],
  bad=["Higher repair costs", "Oil leaks with age", "Run-flat tires ride firmly"],
  body="""
<h2>Engines, simply</h2>
<ul>
<li><b>328i (2012 to 2015):</b> 2.0-liter turbo four (N20). Quick and efficient, but see the timing chain note below.</li>
<li><b>330i (2016 to 2018):</b> updated 2.0-liter turbo four (B46/B48) with a better reliability reputation.</li>
<li><b>335i (2012 to 2015):</b> 3.0-liter turbo six (N55), smooth and strong.</li>
<li><b>340i (2016 to 2018):</b> 3.0-liter turbo six (B58), widely regarded as one of BMW's best modern engines.</li>
</ul>
<h2>The N20 timing chain</h2>
<p>Some 2012 to 2015 four-cylinder engines suffered from premature wear of the timing chain guides. Listen for a whine or rattle from the front of the engine, and ask whether the chain and guides have been replaced. Records showing this work are a plus.</p>
<h2>Other things to inspect</h2>
<ul>
<li>Oil filter housing gasket and valve cover gasket leaks</li>
<li>Electric water pump and thermostat history</li>
<li>Coolant reservoir and hoses for cracks</li>
<li>iDrive, parking sensors and all electronics</li>
<li>Tire age and wear, since run-flats are pricey</li>
</ul>
<h2>Ownership costs</h2>
<p>Like the <a href="../cars/bmw-x5-f15-2014-2018.html">X5</a>, a 3 Series costs more to maintain than a Japanese sedan. Change the oil more often than the factory interval, and consider a <a href="../guides/extended-warranty-used-car-worth-it.html">service contract</a> on an out-of-warranty car.</p>
{dealer}
""",
  dealer=("Used BMWs in Paterson", "Exoticar Auto Group regularly stocks BMW sedans and SUVs, with warranty options available.", [("Browse inventory", "inv"), ("Warranty options", "warranty")]),
  related=["bmw-x5-f15-2014-2018", "lincoln-mkz-2013-2016"]),

C(slug="ford-ecosport-2018-2022", title="Used Ford EcoSport 2018 to 2022 review: a city-sized crossover",
  short="Ford EcoSport 2018 to 2022", kind="suv", bg="#c2410c", mins=4,
  desc="Is a used Ford EcoSport a good buy? The 1.0L vs 2.0L 4WD engines, practicality, what to inspect and who it suits in New Jersey.",
  lede="Small enough to park anywhere in Paterson, tall enough to see over traffic, and often priced well below rivals. Here is what to know.",
  specs=[("Years", "2018 to 2022 (US)"), ("Body", "Subcompact crossover"), ("Engines", "1.0L turbo 3-cyl (FWD), 2.0L 4-cyl (4WD)"), ("Transmission", "6-speed automatic"), ("Drive", "FWD or 4WD"), ("Seats", "5")],
  good=["Easy to park and maneuver", "Available 4WD", "High seating position", "Often priced below rivals"],
  bad=["Modest power, especially the 1.0L", "Side-hinged rear door", "Firm ride and so-so fuel economy"],
  body="""
<h2>Which engine?</h2>
<p>Front-wheel-drive EcoSports use a 1.0-liter turbocharged three-cylinder, which is fine around town but strains on the highway. Four-wheel-drive models get a 2.0-liter four-cylinder with more power, a better choice if you drive Route 80 or the Parkway regularly or want winter traction.</p>
<h2>Practicality</h2>
<p>The rear door swings open to the side rather than lifting up, which takes some room behind the car when parked. The cargo area is small but usable, and the rear seats fold for bigger loads. SYNC 3 infotainment with Apple CarPlay and Android Auto is available on many trims.</p>
<h2>What to inspect</h2>
<ul>
<li>Smooth shifts from the six-speed automatic</li>
<li>4WD engagement on 2.0L models</li>
<li>Coolant level and any leaks</li>
<li>SYNC 3 screen responsiveness and backup camera</li>
<li>Open recalls at nhtsa.gov/recalls</li>
</ul>
<h2>Who it is for</h2>
<p>City drivers who want a crossover's height and hatchback flexibility in a small, affordable package. For more space, compare with the <a href="../cars/honda-cr-v-2012-2016.html">Honda CR-V</a>.</p>
{dealer}
""",
  dealer=("Compact crossovers in Paterson", "Exoticar Auto Group carries affordable crossovers like the EcoSport. See today's inventory.", [("Browse inventory", "inv"), ("Cars under $10,000", "u10")]),
  related=["honda-cr-v-2012-2016", "jeep-wrangler-unlimited-jk"]),

C(slug="suzuki-sx4-2007-2013", title="Used Suzuki SX4 2007 to 2013 review: a cheap all-wheel-drive hatchback",
  short="Suzuki SX4 2007 to 2013", kind="suv", bg="#3f6212", mins=5,
  desc="Is a used Suzuki SX4 a smart budget buy? AWD Crossover vs Sport sedan, the 2010 engine and CVT update, parts after Suzuki left the US, and what to inspect.",
  lede="The SX4 is one of the few small, cheap cars you could get with all-wheel drive. It is a bargain for New Jersey winters, as long as you understand what you are buying.",
  specs=[("Years", "2007 to 2013 (US)"), ("Body", "5-door hatchback (Crossover, SportBack), 4-door sedan"), ("Engine", "2.0L 4-cyl (150 hp from 2010)"), ("Transmission", "5-speed manual or 4-speed auto (2007 to 2009); 6-speed manual or CVT (2010 on)"), ("Drive", "FWD; AWD on the Crossover"), ("Seats", "5")],
  good=["Affordable all-wheel drive", "Small and easy to park", "Tall, airy cabin with good visibility", "Simple, proven 2.0-liter engine"],
  bad=["Suzuki no longer sells cars in the US", "Noisy on the highway", "Small cargo area behind the rear seat"],
  body="""
<h2>Which SX4 is which</h2>
<p>The SX4 came to the US for 2007 as a five-door hatchback that Suzuki called the Crossover, with all-wheel drive standard that first year. A front-wheel-drive Sport sedan joined for 2008, and a lower, sportier SportBack hatchback arrived for 2010. If winter traction is the reason you are shopping, focus on the Crossover, since the sedan and SportBack are front-wheel drive.</p>
<p>The AWD system lets the driver choose between front-wheel drive for better fuel economy, an automatic mode that sends power to the rear when the fronts slip, and a lock mode for deep snow at low speed. On an icy morning in North Jersey that flexibility is genuinely useful in a car this small.</p>
<h2>2007 to 2009 vs 2010 and later</h2>
<p>Every SX4 uses a 2.0-liter four-cylinder. For 2010 Suzuki made it more powerful (150 horsepower) and swapped the old 5-speed manual and 4-speed automatic for a 6-speed manual and a CVT automatic. The later cars feel a little livelier and are more relaxed at highway speed, so a 2010 or newer model is worth a modest premium. Earlier cars with the conventional automatic are simpler, which some owners prefer as these cars age.</p>
<h2>The Suzuki question</h2>
<p>American Suzuki stopped selling cars in the US after the 2013 model year, so there are no Suzuki car showrooms anymore. Routine parts such as filters, brakes, belts and suspension pieces are still easy to find, and any general mechanic can service the engine. Body panels and some trim and electronic parts can take longer to track down. Factor that into your decision, and keep the number of an independent shop that knows these cars.</p>
<h2>What to inspect</h2>
<ul>
<li><b>Rust.</b> These cars are now well over a decade old and many have lived through years of salted New Jersey roads. Check the rocker panels, rear wheel arches and underside.</li>
<li><b>AWD operation.</b> Try each mode in an empty lot. Listen for clunks or binding when turning sharply in lock mode.</li>
<li><b>Transmission.</b> Shifts should be smooth on the automatic; on a CVT, watch for shuddering or a whining noise.</li>
<li><b>Oil and coolant leaks</b> around the engine, and a check engine light that stays on.</li>
<li><b>Suspension noises</b> over Paterson potholes, a common sign of worn struts or links.</li>
<li><b>Open recalls.</b> Enter the VIN at nhtsa.gov/recalls before you buy.</li>
</ul>
<p>As with any older car, a pre-purchase inspection and our <a href="../guides/used-car-inspection-checklist.html">used car inspection checklist</a> are worth the time.</p>
<h2>Who it suits</h2>
<p>The SX4 fits a commuter or student who wants all-wheel drive on a tight budget and does not need much cargo room. If you want a bigger, more mainstream small SUV with more parts support, compare it with the <a href="../cars/honda-cr-v-2012-2016.html">Honda CR-V</a>. For a newer subcompact crossover, see our <a href="../cars/ford-ecosport-2018-2022.html">Ford EcoSport review</a>.</p>
{dealer}
""",
  dealer=("Affordable AWD in Paterson", "Exoticar Auto Group carries budget-friendly used cars and can help with financing for all credit types.", [("Cars under $10,000", "u10"), ("Apply for financing", "finance")]),
  related=["honda-cr-v-2012-2016", "ford-ecosport-2018-2022", "winter-car-care-new-jersey"]),

C(slug="pontiac-solstice-2006-2009", title="Used Pontiac Solstice review: an affordable two-seat roadster",
  short="Pontiac Solstice 2006 to 2009", kind="coupe", bg="#9c2a1a", mins=5,
  desc="Thinking about a used Pontiac Solstice? Base 2.4L vs turbo GXP, the tiny trunk, the soft top, the 2014 ignition switch recall, parts and what to check before buying in NJ.",
  lede="Few cars this cheap look this good with the top down. The Solstice is a weekend toy that can also commute, if you can live with its compromises.",
  specs=[("Years", "2006 to 2009 (plus a few early 2010s)"), ("Body", "2-seat convertible; hardtop coupe for 2009"), ("Engines", "2.4L 4-cyl (base), 2.0L turbo 4-cyl (GXP, from 2007)"), ("Power", "About 177 hp base, 260 hp GXP"), ("Transmission", "5-speed manual or 5-speed automatic"), ("Drive", "Rear-wheel drive")],
  good=["Striking design that still turns heads", "Rear-wheel drive and fun handling", "Strong turbo GXP engine", "Low purchase price for a roadster"],
  bad=["Almost no trunk space with the top down", "Fiddly manual soft top", "Pontiac brand is gone; some parts are scarce"],
  body="""
<h2>A quick history</h2>
<p>The Solstice launched for 2006 as a two-seat convertible built on GM's Kappa platform, which it shared with the Saturn Sky. The base car uses a 2.4-liter Ecotec four-cylinder. For 2007 Pontiac added the GXP with a 2.0-liter turbocharged four, raising output from about 177 to 260 horsepower. A hardtop coupe joined for 2009. GM shut down Pontiac soon after, so production ended around the 2010 model year.</p>
<h2>Base or GXP?</h2>
<p>The base car is the one you will see most often at budget prices. It is not fast by today's standards, but it is light, rear-wheel drive and enjoyable on back roads in Passaic and Morris counties. The GXP is genuinely quick and usually costs more. Both came with a manual or an automatic; the manual suits the car's character, while the automatic is easier in Route 4 traffic.</p>
<h2>Living with one</h2>
<p>Be honest about practicality. The trunk is small with the top up and nearly disappears with it down, because the folded roof takes the space. There are only two seats and little interior storage. Raising and lowering the soft top is a manual job that takes some practice. In a New Jersey winter, a rear-wheel-drive roadster on summer-style tires is a poor fit, so many owners keep a Solstice as a second car, or fit dedicated winter tires.</p>
<h2>Recalls first</h2>
<p>The Solstice was among the GM models included in the widely reported 2014 ignition switch recall. Before you buy any example, enter the VIN at nhtsa.gov/recalls and confirm that every open recall, including that one, has been completed.</p>
<h2>What to inspect</h2>
<ul>
<li><b>The soft top.</b> Look for tears, a cloudy or cracked rear window and worn seals. Check the carpet and trunk for water stains or a musty smell.</li>
<li><b>Drains and floors.</b> Clogged drains can let water collect inside the body; lift the floor mats.</li>
<li><b>Rust</b> underneath, especially on cars driven through salted winters.</li>
<li><b>Clutch and shifter feel</b> on manual cars, and smooth shifts on automatics.</li>
<li><b>Signs of hard driving or accident repair</b>, common on sporty cars. Read the history report carefully; see <a href="../guides/how-to-read-a-vehicle-history-report.html">how to read a vehicle history report</a>.</li>
<li><b>Tires</b> for uneven wear that could point to alignment or suspension problems.</li>
</ul>
<h2>Parts and running costs</h2>
<p>Mechanical parts are shared with other GM models and are generally available, and any mechanic who knows the Ecotec engine can service it. Model-specific body panels and trim pieces are harder to find. Get an insurance quote before you buy, since two-seat convertibles can cost more to insure than a sedan.</p>
<h2>Who it suits</h2>
<p>Someone who wants open-top fun on a budget and has another car for snow, groceries and passengers. If you need one car that does everything, a practical compact like the <a href="../cars/honda-civic-2012-2015.html">Honda Civic</a> is the sensible choice.</p>
{dealer}
""",
  dealer=("Fun cars on a budget", "Exoticar Auto Group in Paterson stocks a changing mix of affordable used cars, from commuters to weekend cars.", [("Browse inventory", "inv"), ("Find a car for me", "finder")]),
  related=["honda-civic-2012-2015", "how-to-read-a-vehicle-history-report", "used-car-inspection-checklist"]),

C(slug="toyota-rav4-2013-2018", title="Used Toyota RAV4 2013 to 2018 review: what to check",
  short="Toyota RAV4 2013 to 2018", kind="suv", bg="#334155", mins=6,
  desc="A used Toyota RAV4 buyer's guide for 2013 to 2018: gas vs. hybrid, AWD, which years have standard safety tech, the battery recall and what to inspect in NJ.",
  lede="The fourth-generation RAV4 is roomy, simple and easy to live with. The trick is choosing the right year and making sure one important recall has been handled.",
  specs=[("Years", "2013 to 2018"), ("Body", "5-seat compact SUV"), ("Engines", "2.5L 4-cyl (176 hp); hybrid from 2016 (194 hp combined)"), ("Transmission", "6-speed automatic (gas)"), ("Drive", "FWD or AWD; AWD standard on hybrid"), ("Cargo", "38.4 cu. ft. behind rear seats, 73.4 folded (gas)")],
  good=["Large, square cargo area", "Straightforward gas engine and 6-speed automatic", "Hybrid rated at 32 mpg combined", "Standard driver-assist features from 2017"],
  bad=["Gas engine is adequate, not quick", "Road noise at highway speed", "Popular, so bargains are harder to find"],
  body="""
<h2>What changed for this generation</h2>
<p>Toyota redesigned the RAV4 for 2013. The old side-opening rear door gave way to a normal liftgate, the optional V6 was dropped, and a six-speed automatic replaced the four-speed. Every gas model uses a 2.5-liter four-cylinder rated at 176 horsepower. It is not exciting, but it is enough for school runs, Route 80 and a week's groceries.</p>
<h2>Which years to look for</h2>
<ul>
<li><b>2013 to 2015:</b> usually the most affordable. The main grades at launch were LE, XLE and Limited. Active safety features are limited, so do not assume a car has blind spot monitoring.</li>
<li><b>2016:</b> updated styling and the first RAV4 Hybrid.</li>
<li><b>2017 and 2018:</b> Toyota Safety Sense P became standard on every grade. It includes a pre-collision system with pedestrian detection, lane departure alert with steering assist, automatic high beams and radar cruise control. If your budget reaches these years, they are the ones to favor for a family.</li>
</ul>
<h2>Gas or hybrid?</h2>
<p>For 2018, Toyota listed EPA ratings of 26 mpg combined for the front-wheel-drive LE and XLE, 25 for the same grades with AWD, and 32 for the hybrid. The hybrid's advantage is largest in stop-and-go traffic, where it is rated at 34 mpg city compared with 22 or 23 for gas models. It gives up a little cargo space, at 35.6 cubic feet behind the rear seats.</p>
<p>If most of your driving is around Paterson, Clifton and Passaic, the hybrid makes sense when the price gap is modest. For mostly highway miles, the gas car may be the better value. Read <a href="../guides/buying-a-used-hybrid.html">buying a used hybrid</a> before choosing one, especially the part about battery health.</p>
<h2>All-wheel drive in a New Jersey winter</h2>
<p>Plenty of used RAV4s are front-wheel drive, so check rather than assume. Gas AWD models run mainly on the front wheels and can send up to half the power to the rear. A lock button holds a 50/50 split at low speed, which helps when you are pulling out of an unplowed street. Hybrids use an electric motor to drive the rear wheels. In every case, good tires matter more than the badge on the back.</p>
<h2>Check this recall first</h2>
<p>Toyota recalled about 1.85 million RAV4s from 2013 to 2018 under NHTSA campaign 23V-734. Some replacement 12-volt batteries have a smaller top than the original type. If one was not secured correctly, it can shift and touch the metal hold-down bracket, causing a short circuit and possibly a fire.</p>
<p>Enter the VIN at nhtsa.gov/recalls to see whether the recall is still open. Recall repairs are done by a Toyota dealer at no charge. While you are under the hood, confirm that the battery sits firmly and does not move. Certain 2014 and 2015 cars were also recalled for a power steering fault, and the same VIN search will show that.</p>
<h2>What to inspect</h2>
<ul>
<li><b>Battery and hold-down,</b> as described above.</li>
<li><b>Rust underneath.</b> Look at the subframes, brake lines and exhaust on any car that has seen many salted winters.</li>
<li><b>AWD parts.</b> Listen for humming or clunking from the rear, and look for fluid leaks around the rear differential.</li>
<li><b>Transmission.</b> It should shift smoothly both cold and fully warmed up.</li>
<li><b>Tires.</b> All four should match and be evenly worn, particularly with AWD.</li>
<li><b>Suspension and wheel noise.</b> Drive over rough pavement and at highway speed with the radio off.</li>
<li><b>Cargo floor.</b> Lift it and check around the spare tire for water or signs of crash repair.</li>
</ul>
<p>Our <a href="../guides/used-car-inspection-checklist.html">used car inspection checklist</a> covers the rest.</p>
<h2>RAV4 or CR-V?</h2>
<p>The closest rival is the <a href="../cars/honda-cr-v-2012-2016.html">Honda CR-V</a>, and it is a close call. Drive both. Buy the one with better service records, a cleaner underside and a completed recall list, even if it is not the badge you first had in mind.</p>
{dealer}
""",
  dealer=("Looking for a small SUV?", "Tell Exoticar Auto Group in Paterson what you want and your budget, and we can help you find it. Financing is available for all credit types.", [("Find a car for me", "finder"), ("Cars under $15,000", "u15")]),
  related=["honda-cr-v-2012-2016", "buying-a-used-hybrid", "winter-car-care-new-jersey"]),
]
