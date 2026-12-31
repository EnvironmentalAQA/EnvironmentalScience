"""Going deeper: the mechanisms behind the physical environment notes (spec 3.2).

Each entry is (heading, html).  The notes themselves list what happens; these explain why
it happens, step by step, which is what the longer mark-scheme points and the levels-of-
response questions actually reward.
"""

DEEPER = {
# =====================================================================
"atm-energy": [
    ("Why the atmosphere is transparent to sunlight but not to the Earth's heat",
     "<p>Everything radiates, and the hotter it is the shorter the wavelength it radiates at. The Sun's surface is about "
     "5 500&nbsp;&deg;C, so most of its energy arrives as <b>short-wave</b> radiation - ultraviolet, visible light and near "
     "infrared. The Earth's surface is about 15&nbsp;&deg;C, so when it re-radiates that absorbed energy it does so as "
     "<b>long-wave infrared</b>.</p>"
     "<p>This difference in wavelength is the whole mechanism. A gas molecule absorbs radiation only at wavelengths that "
     "match the natural vibration frequencies of its bonds. Nitrogen and oxygen, the bulk of the atmosphere, are made of two "
     "identical atoms and have no way of absorbing infrared, so the atmosphere is largely transparent to sunlight on the way "
     "in. Molecules with three or more atoms - water vapour, carbon dioxide, methane, nitrous oxide - can bend and stretch in "
     "ways that do match infrared wavelengths, so they absorb the outgoing radiation and re-emit it in all directions, "
     "including back down.</p>"
     "<p class=\"step\">Short-wave in, absorbed at the surface, long-wave out, intercepted on the way. That asymmetry, not "
     "any trapping of air, is the greenhouse effect. It raises the mean surface temperature by about 33&nbsp;&deg;C; without "
     "it the Earth would average roughly &minus;18&nbsp;&deg;C and be frozen.</p>"),
    ("Albedo: why reflection matters more than it looks",
     "<p>Albedo is the proportion of <b>incoming short-wave</b> radiation that a surface reflects straight back, before it "
     "has been absorbed and turned into heat. Fresh snow reflects about 0.9 of it, thick cloud 0.6-0.8, grassland and forest "
     "0.1-0.2, and the open ocean as little as 0.06.</p>"
     "<p>The reason this is powerful is that albedo decides how much energy enters the system at all. Energy that is "
     "reflected never becomes heat, so it cannot be re-radiated as infrared, cannot be absorbed by greenhouse gases and "
     "cannot warm anything. A change in albedo therefore acts on the whole energy budget at once, whereas a change in "
     "greenhouse gases only alters how fast the absorbed energy escapes.</p>"
     "<p>That is also why ice-albedo feedback is so dangerous. Warming melts sea ice, exposing ocean with an albedo near "
     "0.06 in place of ice near 0.6. The same square metre now absorbs roughly ten times as much energy, which warms the "
     "water, which melts more ice. The change drives itself: a <b>positive feedback</b>.</p>"),
    ("How the three forms of oxygen hand ultraviolet energy on",
     "<p>Ultraviolet is dangerous because its photons carry enough energy to break chemical bonds, including those in DNA. "
     "The upper atmosphere removes it in a chain, and each step deals with a different part of the UV band.</p>"
     "<ol><li>In the thermosphere and upper stratosphere, the highest-energy UV (UV-C) splits oxygen molecules into two "
     "free oxygen atoms. The energy goes into breaking the bond, so that radiation never reaches us.</li>"
     "<li>A free oxygen atom collides with an intact oxygen molecule and joins it, making ozone, O<sub>3</sub>. The "
     "collision releases heat - which is why the stratosphere gets <i>warmer</i> with height, unlike the troposphere.</li>"
     "<li>Ozone absorbs the medium-energy UV-B that oxygen cannot, splitting back into O<sub>2</sub> and O. Those fragments "
     "recombine, and the cycle runs again.</li></ol>"
     "<p class=\"step\">Nothing is used up: the same oxygen atoms cycle indefinitely, and the UV energy is converted into "
     "heat each time round. Understanding it as a cycle rather than a one-off reaction is what makes the effect of chlorine "
     "obvious - a catalyst does not need to be used up either, so one chlorine atom can destroy ozone over and over.</p>"),
    ("Why air rises and falls where it does, and why deserts sit at 30&deg;",
     "<p>The equator receives sunlight close to vertical, so a given beam is concentrated on a small area and passes through "
     "less atmosphere. Towards the poles the same beam strikes at a shallow angle, spreading over a larger area and passing "
     "through more atmosphere, so less energy arrives per square metre. The tropics therefore gain more heat than they lose "
     "and the poles lose more than they gain; the circulation of air and water exists to move that surplus polewards.</p>"
     "<p>Warm equatorial air expands, becomes less dense and rises. As it rises the pressure on it falls, so it expands and "
     "cools, water vapour condenses and it rains - the reason equatorial regions are wet and hold rainforest. The now dry air "
     "spreads polewards at altitude, cools further, becomes denser and sinks at about 30&deg; latitude. Sinking air is "
     "compressed and warms, so its capacity to hold water vapour rises and it evaporates moisture from the ground instead of "
     "delivering any: hence the belt of hot deserts at that latitude. The air then returns to the equator at the surface as "
     "the trade winds, completing the Hadley cell.</p>"),
],
# =====================================================================
"climate-change": [
    ("Why a small percentage of a trace gas can matter so much",
     "<p>Carbon dioxide is about 0.04% of the atmosphere, which sounds negligible until you notice that the 99% made of "
     "nitrogen and oxygen does nothing at all to infrared. The whole greenhouse effect is carried by the trace gases plus "
     "water vapour, so a change in a trace gas is a change in the entire mechanism, not in 0.04% of it.</p>"
     "<p>How much a gas matters depends on three things multiplied together: how much of it is released, how long it stays "
     "in the atmosphere, and how strongly each molecule absorbs infrared. The last two are combined in its <b>global "
     "warming potential</b>, measured against the same mass of carbon dioxide over a set period, usually 100 years. Methane absorbs roughly 25 times "
     "as strongly per molecule but survives only about 12 years; CFCs are thousands of times stronger and last for over a "
     "century; carbon dioxide is weak per molecule but is released in enormous quantity and part of it remains for "
     "centuries.</p>"
     "<p class=\"step\">So a question asking which gas is 'worst' has no single answer - it depends whether you are asked "
     "about the next decade, where methane dominates, or the next century, where carbon dioxide does.</p>"),
    ("How we know about climates before thermometers",
     "<p>Direct instrumental records go back under two centuries, so earlier climates are reconstructed from <b>proxy "
     "data</b> - something measurable today that was controlled by the climate at the time it formed.</p>"
     "<ul><li><b>Ice cores:</b> each year's snowfall traps air bubbles, giving a direct sample of the ancient atmosphere, "
     "while the ratio of oxygen isotopes in the ice itself records the temperature when the water evaporated.</li>"
     "<li><b>Pollen</b> in dated peat and lake sediments shows which plants grew there, and the climate those species need "
     "today is taken as the climate then.</li>"
     "<li><b>Tree rings</b> are wide in warm wet years and narrow in cold dry ones, giving annual resolution.</li>"
     "<li><b>Ocean sediments</b> hold the shells of plankton whose isotope ratios and species composition track sea "
     "temperature.</li></ul>"
     "<p>The weakness is the same in every case: the proxy is an <i>indirect</i> measure that assumes the relationship "
     "between the organism and the climate has not changed, and the dating carries an error that widens the further back you "
     "go. That is why proxies are used together - agreement between independent proxies is the evidence, not any one "
     "record.</p>"),
    ("Tipping points: the difference between a change and a runaway",
     "<p>For most of human evolution the climate has been held steady by <b>negative feedback</b>: a change sets off a "
     "response that cancels it. Warming increases evaporation, which increases cloud cover, which raises albedo and cools "
     "the surface again.</p>"
     "<p>A <b>positive feedback</b> does the opposite - the response amplifies the original change. Warming thaws "
     "permafrost, which lets decomposers break down organic matter that has been frozen for thousands of years, which "
     "releases methane and carbon dioxide, which warms the air further. The same shape appears in ice-albedo loss, in "
     "methane hydrate release from the sea bed, in forest and peat fires, and in soil decomposition rates.</p>"
     "<p class=\"step\">A <b>tipping point</b> is where positive feedbacks become strong enough to overwhelm the negative "
     "ones. Past it the process continues on its own even if emissions stop, and the system settles into a new equilibrium "
     "rather than returning to the old one. This is why the argument for acting early is not just about cost: after a "
     "tipping point, reversing the cause no longer reverses the effect.</p>"),
    ("Why the effects are not simply 'everywhere gets warmer'",
     "<p>The energy added to the system is redistributed by the atmosphere and oceans, so the local consequence depends on "
     "where you are.</p>"
     "<p><b>Sea level</b> rises for two separate reasons that are easy to confuse. Thermal expansion means the existing "
     "water takes up more volume as it warms; melting <i>land</i> ice adds new water. Melting sea ice does neither - it is "
     "already floating and displaces its own mass, so its loss changes albedo, not sea level.</p>"
     "<p><b>Ocean acidification</b> is a chemical effect, not a thermal one: carbon dioxide dissolves to form carbonic acid, "
     "lowering pH and reducing the carbonate available to organisms that build shells and coral skeletons.</p>"
     "<p><b>Species distribution</b> shifts polewards and uphill as each species tracks its range of tolerance. Species "
     "already at the top of a mountain or the edge of a continent have nowhere to go, and species whose dispersal is slow, "
     "or whose route is blocked by farmland and cities, cannot move fast enough - which is why habitat corridors matter "
     "for climate as well as for genetics.</p>"),
],
# =====================================================================
"ozone": [
    ("Why one chlorine atom destroys so much ozone",
     "<p>CFCs were chosen for aerosols, refrigerants and foam blowing precisely because they are unreactive, non-flammable "
     "and non-toxic. That stability is why they are a problem: nothing in the troposphere breaks them down, so over years "
     "they drift intact into the stratosphere, where UV finally splits off a chlorine atom.</p>"
     "<p>That atom then acts as a <b>catalyst</b>. It reacts with ozone to give chlorine monoxide and oxygen; the chlorine "
     "monoxide then reacts with a free oxygen atom to give oxygen and <i>the chlorine atom back again</i>. Because it is "
     "regenerated at the end of every cycle, one atom can go round tens of thousands of times before it is finally removed "
     "in a stable compound.</p>"
     "<p class=\"step\">Two consequences follow directly. A tiny concentration of chlorine can destroy an enormous quantity "
     "of ozone, and stopping emissions does not give an immediate recovery - the CFCs already released are still on their "
     "way up, and the chlorine already there keeps cycling. Recovery is expected to take until the middle of this "
     "century.</p>"),
    ("Why the hole is over Antarctica, and why it appears in spring",
     "<p>Ozone is made in the tropics where UV is strongest, yet the losses are polar. Three Antarctic conditions combine to "
     "produce that.</p>"
     "<ol><li>The <b>polar vortex</b> is a ring of winds that isolates Antarctic air through the winter, so the air inside "
     "is not mixed with ozone-rich air from lower latitudes.</li>"
     "<li>Isolated and sunless, the air falls below about &minus;80&nbsp;&deg;C and <b>polar stratospheric clouds</b> of ice "
     "crystals form. Chlorine compounds that are normally locked up in unreactive reservoir molecules collect on the crystal "
     "surfaces and are converted into forms ready to release chlorine atoms.</li>"
     "<li>When the Sun returns in the southern spring, that accumulated chlorine is released all at once and destruction "
     "runs at full speed - which is why depletion peaks in September and October rather than in midsummer.</li></ol>"
     "<p>The Arctic has a weaker, less stable vortex and warmer winters, so it forms fewer stratospheric clouds and loses "
     "less ozone. The pattern is a reminder that a global pollutant can produce a sharply local effect.</p>"),
    ("Why depletion and climate change are different problems",
     "<p>These two are confused more than anything else on the specification, and the confusion is penalised.</p>"
     "<p><b>Ozone depletion</b> is about <i>UV coming in</i>. Less ozone in the stratosphere means more UV-B reaches the "
     "surface, causing skin cancer, cataracts, damage to DNA, reduced crop growth and harm to the phytoplankton at the base "
     "of marine food webs. It does not warm the surface.</p>"
     "<p><b>The enhanced greenhouse effect</b> is about <i>infrared going out</i>. More greenhouse gas means more of the "
     "Earth's own outgoing heat is absorbed and returned, so the surface warms. It does not let in more UV.</p>"
     "<p class=\"step\">They touch at two points only. CFCs happen to be both ozone depleters and very powerful greenhouse "
     "gases, and a cooler stratosphere - a consequence of a warmer troposphere - makes polar stratospheric clouds more "
     "likely and so can slow ozone recovery. Beyond that, keep the two mechanisms apart.</p>"),
],
# =====================================================================
"hydro-cycle": [
    ("What residence time really tells you",
     "<p>Residence time is the volume held in a store divided by the rate at which water flows through it, and it is worth "
     "more than the arithmetic suggests: it predicts how a store responds to change.</p>"
     "<p>The oceans hold a vast volume and turn over slowly, giving residence times of thousands of years. The atmosphere "
     "holds a tiny volume but cycles it in about nine days. So the atmosphere responds to a change almost immediately and "
     "recovers almost immediately; the oceans take millennia to do either.</p>"
     "<p class=\"step\">This is why pollution of a deep aquifer is close to permanent while the atmosphere clears within "
     "weeks of emissions stopping, and it is why the atmosphere - despite holding a negligible fraction of the world's "
     "water - carries most of the <i>flux</i>: a small store that cycles fast moves far more water in a year than a huge "
     "store that barely moves.</p>"),
    ("Why changing the land changes the river",
     "<p>Rain that reaches the ground has two routes. It can infiltrate, travelling slowly through soil and rock and "
     "arriving at the river over days or weeks, or it can run off the surface and arrive within hours. Almost every human "
     "impact on a catchment works by shifting the balance between those two routes.</p>"
     "<ul><li><b>Deforestation</b> removes interception, so raindrops hit the soil directly and compact it; it removes the "
     "root channels and organic matter that let water in; and it removes transpiration, which previously returned much of "
     "the water to the air.</li>"
     "<li><b>Urbanisation</b> replaces permeable ground with tarmac and roofs, and drains deliver that water to the river "
     "directly.</li>"
     "<li><b>Compaction</b> by heavy machinery or livestock closes the pores that water would enter.</li></ul>"
     "<p>The result in each case is the same hydrograph: a shorter lag time, a higher peak discharge and a steeper rising "
     "limb, so flooding becomes more likely downstream - while, between storms, the river runs lower than before because "
     "less water is stored in the ground to feed it. More floods <i>and</i> more droughts, from the same change.</p>"),
    ("Why aquifer depletion is so hard to reverse",
     "<p>An aquifer is not an underground lake; it is rock whose pore spaces hold water, and the water is part of what holds "
     "the rock's structure apart. Three consequences follow.</p>"
     "<p>First, recharge is limited by the rate at which water can percolate through the rock above, which may be far slower "
     "than a pump can take water out. An aquifer can be emptied in decades and take centuries to refill.</p>"
     "<p>Second, as the water is removed the overlying weight compresses the pore spaces. The ground subsides at the surface "
     "- and the lost pore volume does not come back, so the aquifer's storage capacity is permanently reduced even if it "
     "does rain again.</p>"
     "<p>Third, near a coast the freshwater in the rock is what keeps seawater out. Lower the freshwater level and seawater "
     "moves in to replace it, and once salt is in the rock, flushing it out takes far longer than it took to get there. "
     "<b>Fossil water</b>, recharged under a wetter climate thousands of years ago, has effectively no recharge at all, so "
     "any abstraction from it is mining a finite store.</p>"),
],
# =====================================================================
"hydro-management": [
    ("Why each stage of water treatment is in the order it is",
     "<p>Treatment is a sequence in which each stage removes what the next stage could not handle, and the order is the "
     "explanation.</p>"
     "<ol><li><b>Screening</b> takes out large debris that would damage pumps.</li>"
     "<li><b>Sedimentation</b> lets gravity drop the suspended solids that would otherwise clog the filters.</li>"
     "<li><b>Flocculation</b> is added where the particles are too small to settle: a coagulant makes clay and colloidal "
     "particles clump into flocs heavy enough to sink.</li>"
     "<li><b>Filtration</b> through sand removes what is left, including many bacteria caught in the biological film on the "
     "sand grains.</li>"
     "<li><b>Chlorination</b> comes last, because disinfectant used on dirty water would be consumed by reacting with the "
     "organic matter instead of the pathogens. A residual dose is left in so the water stays safe along the pipes.</li></ol>"
     "<p class=\"step\">The same logic explains sewage treatment: physical removal first, biological oxidation of dissolved "
     "organics second, nutrient stripping only where the receiving water needs it.</p>"),
    ("Why desalination is a last resort",
     "<p>Separating salt from water is unavoidably energy-expensive because the salt is dissolved, not suspended: it is "
     "mixed at the molecular scale, so no filter with ordinary pores can remove it. Either the water must be evaporated and "
     "recondensed - paying the full latent heat of vaporisation - or it must be forced through a membrane against osmosis, "
     "paying to overcome the osmotic pressure.</p>"
     "<p>So desalinated water costs several times what treated freshwater costs, and the cost is mostly energy, which for "
     "most producers means fossil fuels and the emissions that go with them. There is also a waste problem that is easy to "
     "forget: what is left is <b>brine</b>, roughly twice the salinity of seawater and often warm and dosed with "
     "anti-scaling chemicals. Discharged carelessly it sinks and kills the benthic community beneath the outfall.</p>"
     "<p class=\"step\">Hence the order of preference: reduce demand, cut leakage, re-use treated water, and only then "
     "desalinate. Conservation is almost always cheaper per cubic metre than new supply.</p>"),
],
# =====================================================================
"minerals": [
    ("Why ores exist at all: concentration by natural processes",
     "<p>The elements we mine are present throughout the crust, but almost everywhere at concentrations far too low to be "
     "worth extracting. An ore is simply a place where a natural process has concentrated one of them enough to pay, so "
     "every type of deposit is a story about a separating mechanism.</p>"
     "<ul><li><b>Hydrothermal deposition:</b> water heated by magma dissolves metals from a large volume of rock, then "
     "deposits them in veins as it cools or its chemistry changes - a solvent concentrating a solute.</li>"
     "<li><b>Alluvial (placer) deposits:</b> flowing water sorts particles by density, so dense grains of gold or tin settle "
     "where the current slackens while lighter material is carried on.</li>"
     "<li><b>Sedimentary and biological processes:</b> the banded iron formations were laid down when oxygen released by "
     "early photosynthesis precipitated dissolved iron out of the sea.</li>"
     "<li><b>Weathering:</b> prolonged tropical weathering leaches the soluble elements away and leaves the insoluble ones "
     "behind, which is how bauxite forms.</li></ul>"
     "<p class=\"step\">Reading a deposit this way makes exploration logical rather than arbitrary: you look for the "
     "conditions the process needed, not for the metal itself.</p>"),
    ("Cut-off grade, reserves and Lasky's principle together",
     "<p>These three ideas are one idea seen from different angles. The <b>cut-off grade</b> is the lowest concentration "
     "worth mining; <b>reserves</b> are the deposits above it; <b>Lasky's principle</b> is the observation that as grade "
     "falls, the tonnage available rises - roughly geometrically, so a small drop in the cut-off grade opens up a large new "
     "quantity of ore.</p>"
     "<p>So reserves are an economic category, not a geological one, and they move. A higher metal price, a cheaper "
     "extraction technology, a new transport link or a weaker environmental constraint all lower the cut-off grade and turn "
     "part of the resource base into reserves overnight, without a single new deposit being found.</p>"
     "<p class=\"step\">This is why 'we will run out in N years' claims are unreliable, and why the real constraint is "
     "usually not the quantity of ore but the <i>energy</i> needed to process it - lower grades mean more rock crushed, more "
     "waste and more emissions per tonne of metal. Scarcity shows up as rising environmental cost before it shows up as an "
     "empty mine.</p>"),
],
# =====================================================================
"biogeochem": [
    ("Why cycles have fast and slow parts, and why that matters",
     "<p>Every nutrient cycle contains reservoirs that differ enormously in how fast they exchange. In the carbon cycle, the "
     "atmosphere, living biomass and surface ocean swap carbon on a scale of years; limestone, deep ocean and fossil fuels "
     "hold far more but exchange over millions of years.</p>"
     "<p>That is precisely why burning fossil fuels is a problem while breathing is not. Respiration and decomposition "
     "return carbon that photosynthesis removed in the same season, so the fast cycle balances. Combustion moves carbon from "
     "a store that the fast cycle had no access to into the atmosphere, at a rate the slow processes cannot match. The total "
     "quantity of carbon has not changed; its <i>distribution</i> has, and the atmosphere is a small reservoir, so the "
     "addition shows up as a large proportional change.</p>"
     "<p class=\"step\">The same reasoning applies to the nitrogen cycle: the Haber process roughly doubled the rate at "
     "which inert atmospheric nitrogen enters the biologically active pool, and denitrification cannot keep pace, so the "
     "surplus accumulates as nitrate in water and as nitrous oxide in air.</p>"),
    ("The nitrogen cycle as a sequence of bacterial jobs",
     "<p>Nitrogen is useless to plants as N<sub>2</sub> because the triple bond is extremely strong. Almost every step of "
     "the cycle is a different group of bacteria doing one chemical job, and naming them is what earns the marks.</p>"
     "<ol><li><b>Nitrogen fixation:</b> <i>Rhizobium</i> in legume root nodules, and free-living soil bacteria, break the "
     "triple bond and make ammonium. Lightning and the Haber process do the same abiotically.</li>"
     "<li><b>Ammonification:</b> decomposers break proteins in dead matter and excreta down to ammonium.</li>"
     "<li><b>Nitrification:</b> two groups in turn oxidise ammonium to nitrite and nitrite to nitrate. Both are aerobic, "
     "which is why waterlogging and compaction reduce the nitrate a crop can take up.</li>"
     "<li><b>Denitrification:</b> anaerobic bacteria use nitrate instead of oxygen for respiration, returning nitrogen gas "
     "to the air - a loss from the soil, and the reason waterlogged fields are poor.</li></ol>"
     "<p>Plants absorb nitrate; it is highly soluble, so whatever the roots do not take is leached, which is the direct link "
     "between fertiliser use and eutrophication.</p>"),
],
# =====================================================================
"soils": [
    ("Why texture decides nearly everything else about a soil",
     "<p>Texture is the proportion of sand, silt and clay, and it governs the other properties because particle size "
     "controls both pore size and total surface area.</p>"
     "<p><b>Large particles leave large pores.</b> Sandy soils drain rapidly and stay well aerated, so roots and aerobic "
     "bacteria have oxygen - but water passes through before plants can use it and the soil dries out quickly.</p>"
     "<p><b>Small particles give huge surface area.</b> A gram of clay has an enormous total surface, and those surfaces "
     "carry a negative electrical charge. Positively charged nutrient ions - ammonium, potassium, calcium, magnesium - are "
     "held on them instead of being washed away, which is why clay soils are nutrient-rich and sandy soils leach. The same "
     "small pores hold water tightly by capillarity, so clay stores water but can waterlog, excluding air.</p>"
     "<p class=\"step\">A <b>loam</b> is roughly 40:40:20 sand:silt:clay and is ideal because it gets both halves: drainage "
     "and aeration from the sand, water and nutrient retention from the clay, with roots able to penetrate. That is the "
     "whole argument in one sentence, and it is worth three marks.</p>"),
    ("Why organic matter does more than supply nutrients",
     "<p>Humus - the dark colloidal residue of decomposition - is the single most useful thing in a soil, and nutrients are "
     "only part of why.</p>"
     "<ul><li>It is <b>sticky and colloidal</b>, so it binds individual particles into crumb <b>peds</b>. A crumb structure "
     "gives large pores between crumbs for drainage and air, and small pores within them for water - a sandy soil's "
     "advantages and a clay soil's at once.</li>"
     "<li>It <b>holds water</b> - many times its own mass - buffering the soil against drought.</li>"
     "<li>Like clay, it carries <b>charged surfaces</b> that retain nutrient ions against leaching.</li>"
     "<li>It <b>feeds the soil biota</b>, whose tunnels aerate the soil and whose activity releases nutrients steadily "
     "rather than in a soluble pulse.</li>"
     "<li>Because peds resist being broken apart by raindrops and wind, it directly reduces <b>erosion</b>.</li></ul>"
     "<p class=\"step\">This is why 'add organic matter' answers so many different questions - fertility, structure, water "
     "retention, erosion and biota are all downstream of it.</p>"),
    ("Erosion: the energy argument that unifies every control method",
     "<p>Erosion is the removal of soil particles by moving water or air, so it happens when the kinetic energy of the "
     "moving fluid is enough to overcome the forces holding the particles together. Every control method either reduces "
     "that energy or increases that resistance - and saying which is which turns a list into an explanation.</p>"
     "<p><b>Reducing the energy of the fluid:</b> contour ploughing and terracing stop water running straight downhill so "
     "it never accelerates; rows of stones slow it; windbreaks and hedges cut wind velocity, and because kinetic energy "
     "depends on the square of velocity, a modest reduction in speed removes a large fraction of the energy.</p>"
     "<p><b>Increasing resistance:</b> roots bind particles, organic matter cements them into peds, and a leaf canopy or "
     "mulch intercepts raindrops so their energy is spent on the leaf rather than on dislodging soil.</p>"
     "<p><b>Removing the opportunity:</b> no-till cultivation and long-term crops simply leave the soil undisturbed and "
     "covered, and multicropping ensures something is always growing.</p>"
     "<p class=\"step\">Accelerated erosion means erosion faster than soil formation, which is typically under "
     "1&nbsp;t&nbsp;ha<sup>-1</sup>&nbsp;yr<sup>-1</sup>. Compare the two rates and you can say whether a system is "
     "sustainable.</p>"),
],
}
