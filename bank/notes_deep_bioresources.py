"""Going deeper: the mechanisms behind the biological resources and sustainability notes (spec 3.5-3.6)."""

DEEPER = {
# =====================================================================
"agroecosystems": [
    ("What agriculture actually is, in ecological terms",
     "<p>Every farming technique on the specification is one of two things: moving an abiotic factor towards a crop's "
     "optimum, or removing a biotic factor that competes with it. Seeing agriculture that way makes the whole topic one "
     "idea instead of a list.</p>"
     "<p>A natural ecosystem settles at a community suited to the conditions, with energy shared among many species and "
     "nutrients cycled in place. An agroecosystem is held away from that: one species is favoured, its competitors "
     "(weeds), consumers (pests) and decomposers of its tissue (disease) are suppressed, and the harvest removes "
     "nutrients that would otherwise be recycled.</p>"
     "<p class=\"step\">Two consequences explain almost every impact later in the topic. The system is <b>inherently "
     "unstable</b> - it reverts the moment the inputs stop, because succession and the pests resume - so it must be "
     "maintained with continuous energy and materials. And because nutrients leave in the harvest, they must be replaced "
     "by fertiliser, which is where leaching and eutrophication begin.</p>"),
    ("Why integrated pest management beats spraying, in its own terms",
     "<p>IPM is not 'using fewer chemicals for environmental reasons'; it is a better way of controlling pests, and the "
     "environmental benefit follows.</p>"
     "<p>Routine spraying creates three problems: the pest evolves <b>resistance</b> under the selection pressure; the "
     "chemical kills the pest's natural <b>predators</b> too, and since predator populations recover more slowly than "
     "prey, the next pest outbreak can be worse than the first; and a pest that was never economically important can be "
     "released from its own predators and become one.</p>"
     "<p>IPM works instead from <b>monitoring</b> and an <b>economic threshold</b> - the pest density at which the damage "
     "is worth more than the treatment. Below it, nothing is sprayed. Cultural methods (rotation, resistant varieties, "
     "timing of sowing, beetle banks and field margins for predators) and biological control do the routine work, and a "
     "specific, non-persistent pesticide is the last resort.</p>"
     "<p class=\"step\">The result is lower cost, slower resistance and surviving predators, which is why it is "
     "economically as well as environmentally preferred.</p>"),
],
# =====================================================================
"food-species": [
    ("Why the trophic level you farm at matters more than anything else",
     "<p>Only about 10% of the energy at one trophic level is passed to the next; the rest is lost in respiration, in "
     "excretion and egestion, and in parts that are not eaten. That single figure governs the whole of agricultural "
     "energetics.</p>"
     "<p>Growing crops for people to eat directly makes us primary consumers, so we receive about ten times as much food "
     "energy per hectare as we would by feeding the same crop to livestock and eating those. This is why plant-based "
     "production feeds more people from the same land, and why energy ratios for beef and milk fall below 1 while wheat "
     "and rice are several to one.</p>"
     "<p class=\"step\">The counter-argument is just as important. Much land cannot grow crops - uplands, semi-arid "
     "rangeland - and ruminants with cellulose-digesting gut bacteria convert grass that humans cannot eat at all into "
     "food. Pigs and poultry convert food waste and by-products. So the conclusion is not 'livestock are wasteful' but "
     "'livestock are wasteful on land that could grow crops'.</p>"),
    ("GM: separating the genuine environmental concerns from the rest",
     "<p>Genetic modification transfers a single identified gene, often between species that could never interbreed, in "
     "one generation. Selective breeding can only recombine what is already in the species' gene pool, takes many "
     "generations, and brings unwanted genes along with the wanted one.</p>"
     "<p>The concerns worth marks are ecological and economic rather than vague:</p>"
     "<ul><li><b>Gene flow</b> by pollen to wild relatives or neighbouring crops - creating herbicide-tolerant weeds, or "
     "making a neighbour's organic certification impossible.</li>"
     "<li><b>Non-target effects</b> - a Bt toxin expressed throughout the plant is eaten by species other than the "
     "pest, including the pollinators and natural predators the farm depends on.</li>"
     "<li><b>Resistance</b> - the pest or weed evolves under exactly the selection pressure described for pesticides, so "
     "the benefit is temporary.</li>"
     "<li><b>Genetic uniformity</b> - a few patented varieties replacing many local ones narrows the crop's gene pool "
     "just when disease resistance depends on it.</li>"
     "<li><b>Economic dependence</b> - patented seed bought annually can indebt subsistence farmers.</li></ul>"
     "<p class=\"step\">'It is unnatural' earns nothing; naming the mechanism does.</p>"),
],
# =====================================================================
"agri-impacts": [
    ("Why intensive farming's impacts all trace back to simplification",
     "<p>Raising yield means removing everything that is not the crop, and most environmental impacts follow directly "
     "from that simplification rather than from any single chemical.</p>"
     "<ul><li><b>Hedgerow removal</b> for larger machinery destroys habitat and corridors, removes windbreaks so wind "
     "erosion rises, and removes the habitat of the pests' natural predators.</li>"
     "<li><b>Monoculture</b> gives a pest an unlimited food supply with no barriers, so outbreaks are larger and "
     "pesticide use rises.</li>"
     "<li><b>Bare soil</b> between crops exposes it to rain splash and wind, so erosion and leaching rise.</li>"
     "<li><b>Heavy machinery</b> compacts the soil, reducing infiltration and aeration, which increases runoff and slows "
     "the aerobic processes that release nutrients.</li>"
     "<li><b>Drainage</b> removes wetland habitat and speeds the delivery of nitrate to rivers.</li></ul>"
     "<p class=\"step\">This is why agri-environmental schemes work the way they do: restoring hedges, field margins, "
     "beetle banks and winter cover does not reduce the cropped area much, but it puts back the structural variety whose "
     "loss caused the damage.</p>"),
    ("Salinisation, and why irrigation can destroy the land it feeds",
     "<p>All irrigation water contains some dissolved salts. In a dry climate the water evaporates from the soil surface "
     "or is transpired by the crop, but the salts cannot evaporate - they stay. Each irrigation adds a little more.</p>"
     "<p>Worse, irrigation often raises the water table. Water then moves <b>upwards</b> through the soil by capillary "
     "action to replace what evaporates at the surface, carrying dissolved salt with it and depositing it exactly where "
     "the roots are, sometimes as a visible white crust.</p>"
     "<p>The salt harms the crop osmotically: a high solute concentration outside the root lowers the water potential "
     "gradient, so the plant cannot absorb water and wilts even in wet soil. Sodium also destroys soil structure.</p>"
     "<p class=\"step\">The controls follow from the mechanism: apply water precisely at the roots by drip irrigation so "
     "less evaporates, irrigate at night for the same reason, install drainage to keep the water table down, periodically "
     "flush with excess water to wash salts below the root zone, and grow salt-tolerant varieties.</p>"),
],
# =====================================================================
"fishing": [
    ("Why fisheries collapse even when everyone can see it coming",
     "<p>A fish population can be harvested indefinitely at its <b>maximum sustainable yield</b> - the surplus it "
     "produces each year. Take more and the breeding stock itself is eaten into, so next year's surplus is smaller, and "
     "the sustainable catch falls every year.</p>"
     "<p>Three things make overshooting the norm rather than the exception:</p>"
     "<ul><li>The resource is shared. If one fleet restrains itself, another takes the fish, so restraint costs the "
     "fisher and benefits a competitor - no individual has a reason to stop.</li>"
     "<li>Technology hides the decline. Sonar, larger nets and factory ships mean <b>catch per unit effort</b> can hold "
     "steady while the stock falls, so the catch figures look reassuring until the collapse.</li>"
     "<li>MSY is estimated from models with real uncertainty, and the political pressure on a quota always runs "
     "upwards.</li></ul>"
     "<p class=\"step\">Hence the standard measures and their weaknesses: <b>quotas</b> limit the catch but cause "
     "discards of over-quota and undersized fish, which are usually dead; <b>mesh size</b> lets juveniles escape to breed "
     "but does not limit the total; <b>closed seasons and areas</b> protect spawning but shift effort elsewhere. "
     "Combining them, with monitoring and enforcement, is what works.</p>"),
],
# =====================================================================
"aquaculture": [
    ("Why farming fish does not automatically take pressure off wild stocks",
     "<p>Most high-value farmed species - salmon, trout, prawns - are <b>carnivores</b>, and they are fed on fishmeal and "
     "fish oil made from wild-caught fish. So expanding the farm increases the catch of wild fish rather than reducing "
     "it, and because of the trophic loss at each transfer, it can take several tonnes of wild fish to produce one tonne "
     "of salmon.</p>"
     "<p>The net contribution to world food supply is therefore negative for those species, and positive mainly for the "
     "herbivorous and omnivorous ones - carp, tilapia, catfish - farmed in polyculture systems where different species "
     "feed at different levels of the same pond.</p>"
     "<p class=\"step\">The answer the industry is moving towards is to change the feed - plant protein, insect meal, "
     "algal oil - and to use <b>integrated multi-trophic aquaculture</b>, where seaweed and filter-feeding shellfish are "
     "grown alongside the cages and turn the farm's waste nutrients into a second crop. That is the circular-economy "
     "principle of 'waste from one process is raw material for the next' applied to fish.</p>"),
],
# =====================================================================
"forests": [
    ("Why deforestation affects the climate twice over",
     "<p>Forests matter to the climate in two distinct ways, and good answers separate them.</p>"
     "<p><b>Carbon:</b> a mature forest holds an enormous quantity of carbon in its biomass and soil. Clearing it "
     "releases that carbon - immediately if burned, over years if left to decompose - and removes the photosynthesis that "
     "was taking carbon dioxide out of the air. One act, two effects on the carbon balance.</p>"
     "<p><b>Water and albedo:</b> transpiration from a rainforest returns huge volumes of water to the atmosphere, much "
     "of which falls again as rain over the same region. Remove the trees and rainfall downwind falls, which can dry the "
     "remaining forest and make it fire-prone - a positive feedback. Replacing dark canopy with bare or cropped ground "
     "also changes albedo and the local energy balance.</p>"
     "<p class=\"step\">Add the non-climate effects - soil erosion and leaching once the nutrient store in the biomass is "
     "gone, flashier river flow and downstream flooding, and habitat and species loss - and you have a complete answer to "
     "almost any deforestation question.</p>"),
    ("What makes forestry sustainable rather than just slower",
     "<p>Sustainable exploitation means taking a yield that the forest replaces, while keeping the ecosystem able to "
     "function. In practice that comes down to a handful of rules, each with a reason.</p>"
     "<ul><li><b>Selective logging</b> rather than clear felling, so the canopy, microclimate, soil cover and most "
     "habitat remain.</li>"
     "<li><b>Seed trees left standing</b>, including large ones and trees upwind of each clearing, so gaps regenerate "
     "naturally with the same species rather than needing replanting.</li>"
     "<li><b>Small trees left</b> to become the next harvest, and the cycle length matched to the growth rate.</li>"
     "<li><b>Buffer zones along rivers</b> and planned, re-used extraction tracks, because the damage from machinery and "
     "sediment often exceeds the damage from felling.</li>"
     "<li><b>Local community benefit</b> - employment, ecotourism income, use of low-value offcuts - because protection "
     "that removes a community's livelihood produces illegal logging instead of conservation.</li>"
     "<li><b>Certification</b> such as FSC, with each log tagged so the chain of custody can be checked by the buyer, "
     "which is what makes the market reward the practice.</li></ul>"),
],
# =====================================================================
"dynamic-equilibria": [
    ("Dynamic equilibrium: stable does not mean unchanging",
     "<p>A system in dynamic equilibrium is constantly changing in detail while staying the same overall, because inputs "
     "and outputs balance. A lake at a steady level is still being fed and drained; a population at carrying capacity "
     "still has births and deaths; the atmosphere's composition is held steady by processes that are all running at "
     "once.</p>"
     "<p>What holds it steady is <b>negative feedback</b>: any deviation triggers a response in the opposite direction. "
     "More carbon dioxide increases photosynthesis, which removes carbon dioxide. Higher temperature increases "
     "evaporation and cloud cover, which raises albedo and cools. A population above carrying capacity meets more "
     "competition and disease, which reduces it.</p>"
     "<p class=\"step\">So 'stable' means <i>self-correcting</i>, not static - and a system can absorb a great deal of "
     "disturbance while looking unchanged, right up to the point where it cannot. That hidden loss of resilience is what "
     "makes tipping points so dangerous: the system gives little warning because it is still, visibly, in "
     "equilibrium.</p>"),
],
# =====================================================================
"natural-systems": [
    ("The five principles that make natural systems sustainable",
     "<p>Natural systems have run for billions of years without depleting their raw materials or poisoning themselves. "
     "The specification asks you to say why, and the answer is a short list that the circular economy then copies.</p>"
     "<ol><li><b>Renewable, low energy-density energy.</b> Nearly everything is driven by solar energy - the "
     "hydrological cycle, the carbon and nitrogen cycles, atmospheric and ocean circulation - which will not run "
     "out.</li>"
     "<li><b>Low temperatures.</b> Enzymes lower the activation energy of reactions, so processes like nitrogen fixation "
     "and decomposition happen at ambient temperature. Human equivalents - the Haber process, smelting, incineration - "
     "need high temperatures and therefore large energy inputs.</li>"
     "<li><b>Materials cycle.</b> The waste of one process is the raw material of the next, so nothing is depleted and "
     "nothing accumulates.</li>"
     "<li><b>Few, simple, abundant elements</b> are built into monomers and then into a huge range of polymers, so supply "
     "is never a constraint.</li>"
     "<li><b>Non-toxic, biodegradable wastes</b> that other organisms can process.</li></ol>"
     "<p class=\"step\">Human systems break all five: non-renewable energy, high temperatures, linear material flows, "
     "scarce and dispersed elements, and persistent toxic wastes. Each impact in the specification is a case of one of "
     "these being broken.</p>"),
],
# =====================================================================
"circular-economy": [
    ("Why 'recycle more' is not the circular economy",
     "<p>Recycling is the <i>last</i> of the circular-economy strategies, not the first, because by the time a product is "
     "waste most of the opportunity has gone. The energy of manufacture is lost, materials are mixed, and reprocessing "
     "itself costs energy.</p>"
     "<p>The circular economy acts at the <b>design</b> stage instead:</p>"
     "<ul><li><b>Design for extended use</b> - a product that lasts twice as long halves the material and energy demand, "
     "with no reprocessing at all.</li>"
     "<li><b>Design for repair</b> - replaceable parts, standard fixings, available spares.</li>"
     "<li><b>Design for disassembly</b> - materials that can be identified and separated are worth recovering; glued "
     "composites are not.</li>"
     "<li><b>Separate technical and biological materials</b> - metals and plastics go to reprocessing, biodegradable "
     "materials to composting or anaerobic digestion. Mixed together, neither route works.</li>"
     "<li><b>Renewable energy</b> throughout, and <b>optimum rather than maximum</b> production, so the system supports "
     "the processes it depends on.</li></ul>"
     "<p class=\"step\">Hence the point made in the sustainability chapter: the reason minerals are hard to re-use is "
     "that we <b>disperse</b> them through products and <b>mix</b> them in ways that cannot be separated. Both are design "
     "decisions, not laws of nature.</p>"),
    ("Ecological footprints, biocapacity and why affluence matters more than numbers",
     "<p>An <b>ecological footprint</b> is the area of productive land and water needed to supply one person's resources "
     "and absorb their wastes; <b>biocapacity</b> is the area actually available. Where the footprint exceeds "
     "biocapacity, the deficit is met by depleting stocks or by using someone else's land.</p>"
     "<p>Total impact is population multiplied by impact per person, and the second term varies far more than the first. "
     "A person in a wealthy country may have a footprint several times that of a person in a low-income one, through "
     "energy use, meat consumption, air travel and imported goods. So a small, affluent population can have a larger "
     "total impact than a large, poor one.</p>"
     "<p class=\"step\">The mechanism that hides this is <b>displacement</b>. Urban and wealthy populations are supplied "
     "from elsewhere, so the deforestation, mining and fishing that serve them happen out of sight and often in another "
     "country. Consumers see no sign that anything is being depleted, so there is no feedback to change behaviour - which "
     "is precisely the feedback a rural community dependent on local resources does get.</p>"),
],
}
