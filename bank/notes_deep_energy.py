"""Going deeper: the mechanisms behind the energy resources notes (spec 3.3)."""

DEEPER = {
# =====================================================================
"energy-features": [
    ("Energy density, and why it decides what a fuel can be used for",
     "<p>Energy density is the energy carried per unit mass or volume, and it explains most of the choices made about "
     "fuels without any further argument.</p>"
     "<p>A fuel that carries a lot of energy in a small mass can be <b>carried with the machine that burns it</b>. That is "
     "why aviation and shipping still run on liquid hydrocarbons: a battery storing the same energy as a jet's fuel load "
     "would weigh more than the aircraft. It is also why high energy density allows <b>high-temperature processes</b> - "
     "smelting iron ore, making cement, raising high-pressure steam - because the energy can be released fast enough in one "
     "place to reach those temperatures.</p>"
     "<p>Low energy-density resources are not inferior, they are suited to different jobs. Solar and wind arrive spread "
     "thinly over a large area, so they are collected over a large area and used where they are collected or converted "
     "straight to electricity. The practical consequence is land take: generating a given output needs a far larger "
     "footprint than a fossil station of the same capacity.</p>"
     "<p class=\"step\">So when a question asks why a resource suits a particular use, answer in terms of energy density, "
     "whether it can be stored, and whether supply can be controlled - not in terms of 'green' or 'dirty'.</p>"),
    ("Why the useful comparison is EROEI, not cost",
     "<p>Every energy resource costs energy to obtain: building the rig or the turbine, mining and refining the fuel, "
     "transporting it, and dismantling the plant afterwards. <b>Energy return on energy invested</b> is the energy the "
     "resource delivers divided by the energy spent getting it.</p>"
     "<p>This matters because it sets a hard physical limit that money does not. If a resource returns only slightly more "
     "energy than it consumes, no price or subsidy can make it a net source of energy for society - it becomes a way of "
     "converting one form of energy into another, not of supplying any.</p>"
     "<p class=\"step\">It also explains a pattern across the specification: the best deposits of everything are used "
     "first. Easy oil gave very high returns; deep-water oil, tar sands and oil shale give far lower ones. The same holds "
     "for ores, where falling grades mean more rock crushed per tonne of metal. Depletion shows itself as a falling energy "
     "return long before anything physically runs out.</p>"),
],
# =====================================================================
"fossil-nuclear": [
    ("Why fossil fuels are unevenly distributed, and what follows from it",
     "<p>Fossil fuels formed where dead organic matter accumulated faster than decomposers could break it down, which needs "
     "<b>anaerobic</b> conditions - swamps, deltas and stagnant sea floors - followed by burial under sediment and the right "
     "combination of heat and pressure over millions of years. Those conditions existed in particular places at particular "
     "times, which is why the deposits are concentrated rather than spread evenly.</p>"
     "<p>Two consequences run through the whole topic. First, the resource is <b>non-renewable</b> on any human timescale: "
     "formation takes millions of years, and the rate of use is millions of times the rate of formation. Second, the uneven "
     "distribution makes energy a matter of international politics - importing countries depend on a few exporters, which "
     "shapes trade, alliances and conflict, and makes security of supply an argument for renewables that has nothing to do "
     "with the climate.</p>"),
    ("How a nuclear reactor is controlled, and why it can fail",
     "<p>Fission releases neutrons as well as energy. If each fission causes on average exactly one further fission, the "
     "chain reaction is steady; below one it dies out, above one it accelerates. Everything in a reactor exists to hold "
     "that number at one.</p>"
     "<ul><li>The <b>moderator</b> - graphite or water - slows the fast neutrons, because slow neutrons are far more likely "
     "to be captured by uranium-235 and cause another fission.</li>"
     "<li>The <b>control rods</b> of boron or cadmium absorb neutrons; pushing them in reduces the number available and "
     "slows the reaction.</li>"
     "<li>The <b>coolant</b> carries the heat away to raise steam, and also stops the fuel melting.</li></ul>"
     "<p class=\"step\">The critical point is that fission products keep generating heat after the chain reaction is shut "
     "down. If cooling is lost - as at Fukushima, where the tsunami destroyed the backup generators - that decay heat alone "
     "can melt the core. This is why nuclear safety is mostly about guaranteeing cooling, and why the waste stays "
     "dangerously hot for decades after it leaves the reactor.</p>"),
    ("Why nuclear power is low-carbon but not zero-carbon, and not cheap",
     "<p>Fission itself releases no carbon dioxide, which is the basis of the low-carbon claim, and the claim is broadly "
     "right: per unit of electricity, emissions are comparable with wind. But they are not zero, because mining and milling "
     "the ore, enriching the uranium, building a very large concrete and steel structure, and dismantling it afterwards all "
     "use energy that today mostly comes from fossil fuels.</p>"
     "<p>The cost argument is separate and often misunderstood. The fuel is cheap and the stations run at high capacity, so "
     "the electricity looks inexpensive - until you include the costs that fall outside the operating account: "
     "<b>decommissioning</b> a radioactive structure over decades, <b>storing waste</b> for the hundreds of thousands of "
     "years some isotopes remain hazardous, and the insurance liability for an accident, which in practice governments "
     "carry.</p>"
     "<p class=\"step\">A good answer separates the three: emissions, money, and risk. They point in different directions, "
     "which is exactly why the debate persists.</p>"),
],
# =====================================================================
"renewables": [
    ("Why renewables are intermittent, and what intermittency actually costs",
     "<p>Almost every renewable resource is a form of solar energy arriving in real time: wind comes from uneven heating of "
     "the atmosphere, waves from wind, hydroelectricity from the hydrological cycle, biomass from photosynthesis. Because "
     "the supply is the flow rather than a store, output follows the weather and the time of day instead of following "
     "demand.</p>"
     "<p>The cost of this is not the electricity that is missed; it is that the grid must match supply to demand "
     "<i>second by second</i>, so something must cover the gap. That means some combination of storage, interconnectors to "
     "other regions, demand management, and dispatchable plant held in reserve - and reserve plant that runs only "
     "occasionally is expensive per unit generated.</p>"
     "<p class=\"step\">Two renewables escape this. <b>Tidal</b> power is driven by the Moon's gravity, so it is "
     "intermittent but perfectly <b>predictable</b> years ahead, which is far easier to plan around. "
     "<b>Geothermal</b> and <b>biomass</b> are effectively continuous and can supply base load. This is why a sensible grid "
     "uses a mixture rather than the single 'best' resource.</p>"),
    ("Why hydroelectricity is the most useful renewable and the most damaging",
     "<p>HEP converts the gravitational potential energy of stored water, and that storage is what makes it unusual: output "
     "can be increased within seconds by opening a valve, so it does what almost no other renewable can and follows demand. "
     "Pumped storage goes further, using surplus electricity to pump water uphill and acting as a battery for the whole "
     "grid.</p>"
     "<p>The same reservoir causes the damage. Flooding a valley destroys terrestrial habitat and displaces people; the dam "
     "blocks fish migration unless fish passes are built; sediment that used to fertilise the floodplain is trapped behind "
     "the dam, which starves the delta and shortens the reservoir's life; the flow downstream becomes regulated rather than "
     "seasonal, changing the ecology; and vegetation drowned by the filling decomposes anaerobically, releasing "
     "<b>methane</b> - so a new tropical reservoir can have significant emissions for years.</p>"
     "<p class=\"step\">The pattern is general: the features that make a resource controllable are usually the same "
     "features that make its impact large.</p>"),
],
# =====================================================================
"energy-storage": [
    ("Why storage is the hard part of a renewable grid",
     "<p>Electricity is a flow, not a substance, and it cannot be held in the wires. Supply and demand must therefore match "
     "continuously, and the mismatch a renewable grid has to cover works on three different timescales, each needing a "
     "different answer.</p>"
     "<ul><li><b>Seconds to minutes:</b> sudden changes in demand or a cloud over a solar farm. Covered by spinning "
     "reserve, batteries and the inertia of generators already turning.</li>"
     "<li><b>Hours:</b> the evening peak when solar output has gone. Covered by pumped storage, batteries, and shifting "
     "demand to other times.</li>"
     "<li><b>Days to seasons:</b> a still, overcast week, or winter demand met by summer sun. This is the genuinely "
     "difficult one, because batteries at that scale are impractical - hence interest in hydrogen, which can be made by "
     "electrolysis using surplus electricity and stored in bulk.</li></ul>"
     "<p class=\"step\">Every storage method loses energy in both directions, so round-trip efficiency matters: pumped "
     "storage returns roughly 75-80% of what it takes, hydrogen via electrolysis and a fuel cell far less. Storage is never "
     "free - it is a cost paid to make an intermittent supply usable.</p>"),
],
# =====================================================================
"energy-conservation": [
    ("Why conservation is usually cheaper than new supply",
     "<p>A unit of energy not used is worth more than a unit generated, because the generated unit must still be "
     "transmitted and converted, losing some of itself on the way, and because it carries the capital and environmental cost "
     "of the plant that made it. Insulation, by contrast, has no fuel cost, no emissions in use and no moving parts to "
     "maintain.</p>"
     "<p>There is also a multiplier worth stating in an answer. Reducing demand in the home reduces the generation needed, "
     "which reduces transmission losses, which reduces fuel burned, so the saving at the power station is larger than the "
     "saving at the meter.</p>"
     "<p class=\"step\">The limit is <b>diminishing returns</b>: the first 100&nbsp;mm of loft insulation saves far more "
     "than the second, because the first layer already carries most of the temperature difference. Beyond some thickness "
     "the embodied energy of making and fitting more insulation is never repaid - which is why there is an optimum rather "
     "than 'as much as possible'.</p>"),
    ("How CHP gets 80% out of a fuel when a power station gets 35%",
     "<p>Any heat engine is limited by thermodynamics: it can only convert part of the heat into work, and the rest must be "
     "rejected at a lower temperature. A large power station is built to maximise the electrical share, so it runs at high "
     "temperature and pressure and reaches about 35-40% - but the remaining 60% leaves as low-grade heat, and because the "
     "station is far from any user, it is dumped into a river or a cooling tower.</p>"
     "<p>Combined heat and power does not beat thermodynamics; it changes what counts as waste. The generator is put "
     "<i>in</i> the building, factory or district that needs heating, so the rejected heat is piped straight to radiators "
     "and hot water. Its electrical efficiency is lower than a big station's, because it is small and runs cooler, but "
     "70-80% of the fuel's energy ends up doing something useful.</p>"
     "<p class=\"step\">Two conditions follow directly, and they are the usual exam marks: there must be a year-round "
     "demand for the heat, and the user must be close enough that the heat is not lost in the pipes.</p>"),
],
}
