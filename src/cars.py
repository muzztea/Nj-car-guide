"""Used car model reviews."""

CARS = [
dict(
slug="toyota-camry-2007-2011",
title="Used Toyota Camry 2007 to 2011 review: what to know before you buy",
short="Toyota Camry 2007 to 2011",
desc="Buying a used 2007 to 2011 Toyota Camry? Engines, the 2.4L oil consumption issue, trims, what to inspect and what a fair price looks like in New Jersey.",
lede="The sixth-generation Camry is about as close to a sure thing as a used car gets. Pick the right engine and year and it will keep going well past 200,000 miles.",
kind="sedan", bg="#1d3a6e", mins=6,
specs=[("Years", "2007 to 2011"), ("Body", "Midsize sedan"), ("Engines", "2.4L / 2.5L 4-cyl, 3.5L V6"), ("Drive", "Front-wheel drive"), ("Typical MPG", "Low 20s city, 30+ highway (4-cyl)"), ("Seats", "5")],
good=["Smooth, quiet and comfortable ride", "Cheap parts and easy repairs", "Roomy back seat and big trunk", "Strong resale value"],
bad=["Bland to drive", "2007 to 2009 2.4L can burn oil", "Dashboards on some cars got sticky in heat"],
body="""
<h2>Which engine to pick</h2>
<p>From 2007 to 2009, the four-cylinder Camry used a 2.4-liter engine (known as the 2AZ-FE). Some of these developed excessive oil consumption as they aged, and Toyota ran a warranty enhancement program for affected engines. Many have been repaired, but check the oil level on any 2.4 and ask whether the work was done.</p>
<p>For 2010 and 2011, Toyota switched to a 2.5-liter four-cylinder with a six-speed automatic. It is a bit more powerful, a little more efficient, and does not share the oil consumption reputation. If you can stretch to a 2010 or 2011, do.</p>
<p>The 3.5-liter V6 is quick (around 268 horsepower) and very durable, though it uses more fuel and its water pump is a known wear item.</p>

<h2>Trims at a glance</h2>
<ul>
<li><b>CE / Base:</b> the essentials.</li>
<li><b>LE:</b> the most common trim, with power seat and nicer interior touches.</li>
<li><b>SE:</b> sport-tuned suspension, bigger wheels and a sharper look. A nice choice if you want a Camry that feels a little tighter.</li>
<li><b>XLE:</b> leather, sunroof and more features, often with the V6.</li>
<li><b>Hybrid:</b> excellent fuel economy; check the hybrid battery's health.</li>
</ul>

<h2>What to inspect on a Camry this age</h2>
<ul>
<li><b>Oil level and consumption</b> on 2007 to 2009 four-cylinders.</li>
<li><b>Dashboard surface.</b> Some cars developed a sticky or melting dash; Toyota offered replacements under a warranty program on many vehicles.</li>
<li><b>Water pump</b> on the V6: look for coolant crust near the pump.</li>
<li><b>Transmission shifts</b> should be smooth; ask when the fluid was last changed.</li>
<li><b>Rust</b> on the rear subframe and rocker panels, common on cars that lived through New Jersey winters.</li>
<li><b>Open recalls</b>, including the airbag and floor mat recalls from this era. Check the VIN at nhtsa.gov/recalls.</li>
</ul>

<h2>Who it is for</h2>
<p>Commuters, first-time buyers and families who want a car that just works. With high miles, these Camrys are often priced in the $5,000 to $8,000 range, which makes them one of the best values among our <a href="../guides/best-used-cars-under-10000-nj.html">used cars under $10,000</a>.</p>
{dealer}
""",
dealer=("Looking for a used Camry?",
        "Exoticar Auto Group in Paterson stocks affordable Toyota sedans, including Camrys, when they come in. Check current inventory or ask the team to find one for you.",
        [("Browse inventory", "inv"), ("Find a car for me", "finder")]),
related=["honda-civic-2012-2015", "nissan-altima-2013-2018"],
),

dict(
slug="bmw-x5-f15-2014-2018",
title="Used BMW X5 xDrive35i (2014 to 2018) review: luxury for less, if you buy right",
short="BMW X5 2014 to 2018",
desc="The F15 BMW X5 xDrive35i as a used buy: the N55 turbo six, the oil leaks to check, what maintenance costs, and how to find a good one in New Jersey.",
lede="The third-generation X5 is a superb luxury SUV that has lost most of its original price. The trick is buying one that has been looked after.",
kind="suv", bg="#334155", mins=6,
specs=[("Years", "2014 to 2018 (F15)"), ("Body", "Midsize luxury SUV"), ("Engine", "3.0L turbo inline-6 (300 hp)"), ("Transmission", "8-speed automatic"), ("Drive", "xDrive all-wheel drive"), ("Seats", "5, optional 7")],
good=["Silky turbo six and smooth 8-speed", "Excellent all-wheel drive for winter", "High-quality, quiet cabin", "Big discount from new"],
bad=["Higher repair and parts costs", "Oil leaks are common with age", "Run-flat tires ride firm and cost more"],
body="""
<h2>The powertrain</h2>
<p>The xDrive35i uses BMW's 3.0-liter turbocharged inline-six (the N55), rated at 300 horsepower, paired with an eight-speed ZF automatic that is one of the best transmissions of its era. It is smooth, quick and reasonably efficient for the size. All-wheel drive is standard on xDrive models and makes the X5 a confident winter vehicle.</p>

<h2>Known issues to check</h2>
<ul>
<li><b>Oil filter housing gasket</b> and <b>valve cover gasket</b> leaks. Both are common on the N55 as it ages. Look for oil residue around the top and front of the engine and a burning smell after a drive.</li>
<li><b>Oil pan gasket</b> leaks on higher-mileage cars.</li>
<li><b>Electric water pump and thermostat.</b> These can fail without much warning; ask if they have been replaced.</li>
<li><b>Rear air suspension</b> (on cars that have it): the rear should sit level and not sag after parking overnight.</li>
<li><b>Electronics.</b> Test the iDrive screen, parking sensors, cameras and power tailgate.</li>
<li><b>Service history.</b> BMW's long factory oil change interval was easy on owners' wallets but hard on engines. Cars with more frequent oil changes (every 5,000 to 7,500 miles) are the better bet.</li>
</ul>

<h2>Budgeting for ownership</h2>
<p>Expect parts and labor to cost more than for a Toyota or Honda. Many owners set aside $1,000 to $2,000 a year for maintenance and repairs on an out-of-warranty X5. That is exactly the case where a <a href="../guides/extended-warranty-used-car-worth-it.html">service contract can make sense</a>.</p>

<h2>Who it is for</h2>
<p>Drivers who want real luxury and all-weather confidence and are prepared for German car upkeep. Get a pre-purchase inspection, ideally from a BMW specialist, and walk away from any car without records.</p>
{dealer}
""",
dealer=("Shopping for a used BMW?",
        "Exoticar Auto Group in Paterson regularly carries BMW SUVs and sedans, with warranty options available. See what is in stock now.",
        [("Browse inventory", "inv"), ("Warranty options", "warranty")]),
related=["jeep-wrangler-unlimited-jk", "toyota-camry-2007-2011"],
),

dict(
slug="jeep-wrangler-unlimited-jk",
title="Used Jeep Wrangler Unlimited JK (2007 to 2018) buyer's guide",
short="Jeep Wrangler Unlimited JK",
desc="Everything to check on a used Jeep Wrangler Unlimited JK: 3.8L vs 3.6L Pentastar, death wobble, rust, leaks and modifications, plus why JKs hold their value in New Jersey.",
lede="The four-door JK turned the Wrangler into a vehicle people could live with every day. It still holds its value better than almost anything on the road.",
kind="jeep", bg="#3f6212", mins=7,
specs=[("Years", "2007 to 2018 (JK)"), ("Body", "4-door SUV, removable top"), ("Engines", "3.8L V6 (2007 to 2011), 3.6L V6 (2012 to 2018)"), ("Drive", "Part-time 4x4"), ("Trims", "Sport, Sahara, Rubicon"), ("Seats", "5")],
good=["Real off-road ability", "Top and doors come off", "Outstanding resale value", "Huge aftermarket"],
bad=["Noisy and bouncy on the highway", "Mediocre fuel economy", "Leaks and rust are common"],
body="""
<h2>Pick a 2012 or newer if you can</h2>
<p>Early JKs (2007 to 2011) used a 3.8-liter V6 that is durable but underpowered, especially with the old four-speed automatic. From 2012, Jeep fitted the 3.6-liter Pentastar V6 with about 285 horsepower, and from 2012 a five-speed automatic. It transforms the Wrangler on the highway.</p>
<p>Some 2011 to 2013 Pentastar engines had a left cylinder head problem (a ticking sound and misfires) that Chrysler addressed with an extended warranty. Ask about it, and listen for ticking at idle.</p>

<h2>Trims</h2>
<ul>
<li><b>Sport:</b> the basic, rugged one. Often the best value.</li>
<li><b>Sahara:</b> more comfort: body-colored fenders, nicer interior, often the hard top. The most popular trim for daily drivers.</li>
<li><b>Rubicon:</b> heavy-duty axles, locking differentials and a 4:1 transfer case for serious off-roading.</li>
</ul>

<h2>What to inspect</h2>
<ul>
<li><b>"Death wobble."</b> A violent shake in the steering after hitting a bump at speed, usually caused by worn track bar, ball joints or tie rod parts, and made worse by big tires and lift kits. Drive it over rough pavement at 45 to 60 mph.</li>
<li><b>Frame and body rust.</b> Check the frame rails, the control arm mounts, the door hinges and the bottom of the tailgate.</li>
<li><b>Water leaks.</b> Look for damp carpet or water stains around the front "freedom" panels and door seals.</li>
<li><b>Modifications.</b> Lifts and big tires are fun, but they stress parts. Ask who did the work and whether the speedometer was recalibrated.</li>
<li><b>4x4 system.</b> Shift into 4-High and 4-Low on the test drive; it should engage without grinding.</li>
<li><b>Off-road history.</b> Dents on the skid plates and rock rails tell you how it has been used.</li>
</ul>

<h2>Why Wranglers cost what they do</h2>
<p>Demand stays high, especially in spring and summer when everyone wants to take the top off and head down the Parkway to the Shore. That keeps prices firm even at high mileage. The flip side: you will get more of your money back when you sell.</p>
{dealer}
""",
dealer=("Find a Wrangler in North Jersey",
        "Exoticar Auto Group in Paterson carries Jeeps and other 4x4s when they come in, and financing is available. Check today's inventory.",
        [("Browse inventory", "inv"), ("Apply for financing", "finance")]),
related=["bmw-x5-f15-2014-2018", "honda-civic-2012-2015"],
),

dict(
slug="honda-civic-2012-2015",
title="Used Honda Civic 2012 to 2015 review: sedan and coupe",
short="Honda Civic 2012 to 2015",
desc="A used car review of the ninth-generation Honda Civic (2012 to 2015): why the 2013 update matters, transmission choices, common issues like A/C, and who should buy one.",
lede="The ninth-generation Civic got off to a rocky start, but Honda fixed it quickly. A 2013 to 2015 model is one of the smartest small cars you can buy used.",
kind="coupe", bg="#9c2a1a", mins=5,
specs=[("Years", "2012 to 2015"), ("Body", "Compact sedan or coupe"), ("Engine", "1.8L 4-cyl (143 hp); Si 2.4L"), ("Transmission", "5-speed auto, CVT from 2014, manual"), ("Typical MPG", "About 30 city, 39 highway"), ("Seats", "5")],
good=["Excellent fuel economy", "Very reliable powertrain", "Holds value well", "Coupe is fun and stylish"],
bad=["2012 interior feels cheap", "Road noise on the highway", "A/C problems are common"],
body="""
<h2>Why the year matters</h2>
<p>The 2012 Civic was criticized for a cheap interior and dull handling. Honda responded with an unusually fast refresh for 2013: better materials, a quieter cabin, sharper steering and a standard rearview camera. If you can, start your search at 2013.</p>
<p>For 2014, the sedan and coupe switched from a five-speed automatic to a CVT, which improved fuel economy. Honda's CVT from this era has a good track record when the fluid is changed on schedule.</p>

<h2>Coupe vs sedan</h2>
<p>The sedan is more practical, with easier access to the back seat. The coupe trades that for a sportier look and feel, and it is popular with younger drivers. The Civic Si (2.4 liters, manual only) is the enthusiast's pick and commands a premium.</p>

<h2>What to inspect</h2>
<ul>
<li><b>Air conditioning.</b> A/C compressor and condenser failures are a well-known Civic issue in this generation. Run the A/C on the test drive and make sure it blows cold.</li>
<li><b>Engine mounts.</b> Excess vibration at idle in Drive points to worn mounts.</li>
<li><b>Transmission fluid</b> records, especially on 2014 and 2015 CVTs.</li>
<li><b>Paint and clear coat</b> on the roof and hood.</li>
<li><b>Open recalls</b>, including Takata airbag replacements on some model years.</li>
</ul>

<h2>Who it is for</h2>
<p>Students, commuters and anyone who wants a cheap-to-run car that will hold its value. It is one of our top picks in <a href="../guides/best-used-cars-under-10000-nj.html">the best used cars under $10,000</a>.</p>
{dealer}
""",
dealer=("Affordable Hondas in Paterson",
        "Exoticar Auto Group stocks reliable compact cars, including Civics, at budget-friendly prices. See what is on the lot.",
        [("Cars under $10,000", "u10"), ("Browse inventory", "inv")]),
related=["toyota-camry-2007-2011", "nissan-altima-2013-2018"],
),

dict(
slug="nissan-altima-2013-2018",
title="Used Nissan Altima 2013 to 2018 review: comfort, value and the CVT question",
short="Nissan Altima 2013 to 2018",
desc="Should you buy a used 2013 to 2018 Nissan Altima? We cover the 2.5 and 3.5 engines, the CVT and how to test it, the 2016 refresh, SR trim, and value for New Jersey buyers.",
lede="The fifth-generation Altima is roomy, comfortable and often cheaper than its rivals. Most of the risk sits in one component, and you can check it.",
kind="sedan", bg="#0f6b5c", mins=5,
specs=[("Years", "2013 to 2018"), ("Body", "Midsize sedan"), ("Engines", "2.5L 4-cyl (182 hp), 3.5L V6"), ("Transmission", "CVT"), ("Typical MPG", "About 27 city, 38 highway (2.5)"), ("Seats", "5")],
good=["Very comfortable seats", "Great highway fuel economy", "Lower prices than Camry or Accord", "Spacious cabin and trunk"],
bad=["CVT reliability concerns", "Interior plastics feel basic", "Not exciting to drive"],
body="""
<h2>The CVT is the key question</h2>
<p>Every fifth-generation Altima uses a continuously variable transmission. Many owners never have trouble, but CVT shudder, whining and failures have been reported, especially on earlier model years and cars that missed fluid changes. Nissan extended warranty coverage on CVTs in a number of its models over the years, so it is worth asking a Nissan dealer to check the VIN.</p>
<p><b>How to test it:</b> accelerate gently from a stop and listen for whining; then accelerate moderately between 20 and 40 mph and feel for a shudder or surge. Ask for proof the CVT fluid was changed (Nissan's severe-service schedule is about every 25,000 to 30,000 miles).</p>

<h2>2016 refresh and trims</h2>
<p>The 2016 update brought a sharper front end, a quieter cabin, better fuel economy and improved CVT tuning. The <b>SR</b> trim, introduced for 2016, adds sport suspension and paddle shifters, and is the one to get if you want a bit more feel. <b>SV</b> and <b>SL</b> add comfort and tech features.</p>

<h2>Other things to inspect</h2>
<ul>
<li>Warning lights for the tire pressure system and the brake system.</li>
<li>Front suspension clunks over bumps.</li>
<li>Steering lock or "key not detected" messages on push-button start cars.</li>
<li>Rust on the rear subframe in older cars.</li>
</ul>

<h2>Who it is for</h2>
<p>Highway commuters who want comfort and space on a budget. A well-documented 2016 to 2018 is the sweet spot. Pair it with a <a href="../guides/extended-warranty-used-car-worth-it.html">powertrain service contract</a> for extra peace of mind.</p>
{dealer}
""",
dealer=("Midsize sedans in Paterson",
        "Exoticar Auto Group often has Altimas and other midsize sedans in stock, with financing for all credit levels.",
        [("Browse inventory", "inv"), ("Apply for financing", "finance")]),
related=["toyota-camry-2007-2011", "honda-civic-2012-2015"],
),
]
