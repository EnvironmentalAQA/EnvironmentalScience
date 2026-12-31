"""Going deeper: the mechanisms behind the pollution notes (spec 3.4)."""

DEEPER = {
# =====================================================================
"pollutant-properties": [
    ("Why persistence, solubility and toxicity together decide the damage",
     "<p>A pollutant's effect is not a single property but the product of several, and most exam answers improve "
     "immediately if they are separated out.</p>"
     "<ul><li><b>Persistence</b> is how long it lasts before breaking down. A highly toxic substance that degrades in "
     "hours may do less damage than a mildly toxic one that lasts for decades, because the persistent one keeps "
     "accumulating.</li>"
     "<li><b>Solubility</b> decides where it goes. Water-soluble pollutants travel in rivers and groundwater, spread "
     "widely and are excreted by organisms. <b>Fat-soluble</b> ones cannot be excreted, so they are stored in fatty tissue "
     "- which is the precondition for bioaccumulation.</li>"
     "<li><b>Toxicity</b> is the harm per unit dose, usually compared as an LD<sub>50</sub>, the dose that kills half a "
     "test population.</li>"
     "<li><b>State and density</b> decide dispersal: a dense gas settles in valleys, a fine particulate stays airborne for "
     "days and travels between countries.</li></ul>"
     "<p class=\"step\">The worst combination is persistent, fat-soluble and toxic - which is exactly the description of "
     "the organochlorine pesticides such as DDT, and why they are the standard case study.</p>"),
    ("Bioaccumulation and biomagnification are not the same process",
     "<p><b>Bioaccumulation</b> happens inside one organism over time. A fat-soluble, persistent pollutant taken in faster "
     "than it can be excreted or broken down is stored in fatty tissue, so the concentration in that individual rises "
     "throughout its life.</p>"
     "<p><b>Biomagnification</b> happens along a food chain. A predator eats many prey animals, each carrying its "
     "accumulated load, and retains the pollutant while using up the prey's energy. So the predator ends up with the "
     "pollutant from all of them concentrated in a smaller mass of tissue, and the concentration rises at every trophic "
     "level.</p>"
     "<p class=\"step\">Two predictions follow and are often asked for. Top predators are hit hardest even where the "
     "concentration in the water is far below any harmful level - which is why peregrines and otters collapsed under DDT. "
     "And the effect need not be death: in birds, sub-lethal concentrations interfered with calcium metabolism, thinning "
     "eggshells so that eggs broke during incubation, and the population fell through breeding failure rather than "
     "poisoning.</p>"),
    ("Threshold levels, synergism and critical groups",
     "<p>Three ideas that make pollution control more complicated than setting one limit.</p>"
     "<p>A <b>threshold level</b> is the concentration below which no harm can be detected, and limits are usually set "
     "there. But a threshold measured for one pollutant on healthy adults may not protect everyone, and some pollutants - "
     "carcinogens in particular - may have no safe threshold at all.</p>"
     "<p><b>Synergism</b> is where two pollutants together cause more damage than the sum of their separate effects, so "
     "each can be below its own limit while the mixture is harmful. Regulating substances one at a time cannot catch "
     "this.</p>"
     "<p><b>Critical groups</b> are the people or species most exposed or most vulnerable - infants, the elderly, people "
     "with asthma, pregnant women, or a community that eats a lot of locally caught fish. A standard that protects the "
     "average person may not protect them, so limits are set by reference to the critical group, not the mean.</p>"),
],
# =====================================================================
"pollution-control": [
    ("Why critical pathway analysis comes before any control decision",
     "<p>Controlling a pollutant sensibly means knowing how it actually reaches the people or species at risk, and that "
     "route is often not the obvious one.</p>"
     "<p><b>Critical pathway analysis</b> traces the pollutant from its release, through the environment, to the "
     "receptor - which medium it travels in, what concentrates it on the way, and who finally receives the dose. The "
     "classic example is radioactive discharge to the sea: the dose to the public came not from swimming but from "
     "seaweed, which concentrated the isotope, being eaten as laverbread by a small local community. The <b>critical "
     "group</b> was identified from the pathway, and the discharge limit was then set for them.</p>"
     "<p class=\"step\">The pay-off is efficiency: once the pathway is known, the control can be applied at the cheapest "
     "effective point, and monitoring can be aimed at the step that matters instead of everywhere.</p>"),
    ("The control hierarchy, and why the 'end of pipe' is the worst place to act",
     "<p>Control options form a hierarchy, best first, and the ranking has a reason behind each step.</p>"
     "<ol><li><b>Do not produce it</b> - change the process or substitute a less harmful material. Nothing has to be "
     "treated, monitored or disposed of.</li>"
     "<li><b>Produce less</b> - greater efficiency means less waste per unit of product.</li>"
     "<li><b>Capture and re-use</b> - the pollutant becomes a feedstock, as gypsum from flue gas desulfurisation becomes "
     "plasterboard.</li>"
     "<li><b>Treat before release</b> - effective, but it costs energy and money forever and usually produces a "
     "concentrated residue that still needs disposal.</li>"
     "<li><b>Dilute and disperse</b> - the cheapest and the weakest, because the pollutant is still in the environment; it "
     "works only for substances that genuinely break down, and fails completely for persistent ones, which simply spread "
     "further before accumulating.</li></ol>"
     "<p class=\"step\">The <b>precautionary principle</b> sits above the hierarchy: where the consequences could be "
     "serious or irreversible, act before the proof is complete, because waiting for certainty may mean waiting until the "
     "damage cannot be undone.</p>"),
],
# =====================================================================
"air-pollution": [
    ("Why a temperature inversion turns ordinary emissions into a disaster",
     "<p>Normally air cools with height, so warm polluted air near the ground is less dense than the air above, rises, and "
     "carries its pollutants away to be diluted.</p>"
     "<p>An <b>inversion</b> reverses that: a layer of warmer air sits above cooler air at the surface, often on a still, "
     "clear winter night when the ground radiates its heat away, or where air sinks over a city in a basin. The cool "
     "surface air is now denser than the air above it, so it cannot rise. Emissions are trapped in a shallow layer and "
     "accumulate hour after hour.</p>"
     "<p class=\"step\">This is the mechanism behind both great smog disasters, which is why they look so different in "
     "chemistry but identical in meteorology. London 1952: coal smoke and sulfur dioxide trapped in cold damp air, "
     "about 4&nbsp;000 extra deaths in days and about 12&nbsp;000 in all. Los Angeles and Mexico City: traffic emissions trapped in a sunlit basin, "
     "producing photochemical smog instead. In both, the weather supplied the trap and the emissions supplied the "
     "load.</p>"),
    ("Why photochemical smog is a secondary pollutant problem",
     "<p>Nothing emits ground-level ozone. It is made in the air from things that are emitted, which is why its "
     "concentration peaks hours after the traffic does and often downwind of the city.</p>"
     "<ol><li>Morning traffic releases nitrogen monoxide and unburnt hydrocarbons (volatile organic compounds).</li>"
     "<li>The NO is oxidised to nitrogen dioxide, so NO<sub>2</sub> peaks after NO.</li>"
     "<li>Strong sunlight splits NO<sub>2</sub>, releasing a free oxygen atom, which joins an oxygen molecule to make "
     "<b>ozone</b>. The hydrocarbons keep the cycle running and produce <b>PANs</b> as well.</li></ol>"
     "<p>Hence the daily sequence - NO, then NO<sub>2</sub>, then ozone in the afternoon - which graph questions ask you "
     "to describe and explain. Ozone at this level is a lung irritant, damages leaf tissue and reduces crop yields, and is "
     "worst in sunny cities with heavy traffic and poor air exchange.</p>"
     "<p class=\"step\">Because it is secondary, you control it by controlling the precursors: catalytic converters, "
     "vapour recovery at petrol pumps and reduced traffic, not by removing ozone.</p>"),
    ("Acid rain: why the damage is often hundreds of miles away",
     "<p>Sulfur dioxide comes mainly from burning coal and oil containing sulfur; oxides of nitrogen form whenever "
     "anything is burned hot enough in air. In the atmosphere both are oxidised and dissolve in water droplets to give "
     "sulfuric and nitric acids, which fall as rain with a pH below 5.6.</p>"
     "<p>The oxidation takes time, often days, and in that time the prevailing wind carries the plume hundreds of "
     "kilometres - which is why tall chimneys, built to protect the area round a power station, made the problem "
     "international. British and German emissions acidified Scandinavian lakes.</p>"
     "<p>Why the damage is uneven is a separate point worth making: catchments on limestone <b>buffer</b> the acid, as the "
     "calcium carbonate neutralises it, while those on granite have no buffering and acidify quickly. In acidified water "
     "the fall in pH is not the main killer - it mobilises <b>aluminium</b> from the soil, which damages fish gills and "
     "causes death by suffocation.</p>"),
],
# =====================================================================
"water-pollution": [
    ("Why thermal pollution kills by removing oxygen",
     "<p>Warm water holds less dissolved oxygen than cold water - that is the whole basis of thermal pollution, and it "
     "works from both ends at once.</p>"
     "<p>Raising the temperature lowers the <b>solubility</b> of oxygen, so less is available. At the same time it raises "
     "the <b>metabolic rate</b> of every organism in the water, because their enzyme-controlled reactions speed up, so "
     "they need more oxygen than before. Supply falls as demand rises.</p>"
     "<p class=\"step\">Add the secondary effects and the picture is complete: decomposition speeds up, which uses still "
     "more oxygen; species with a narrow range of tolerance are replaced by tolerant ones, so diversity falls; life cycles "
     "triggered by temperature - spawning, emergence, migration - are thrown out of step with the food supply they "
     "evolved to match. Control is by cooling towers or ponds before discharge, which is why cooling towers exist on "
     "inland power stations.</p>"),
    ("Why an oil spill is treated differently at sea and on a shore",
     "<p>Crude oil floats, spreads into a thin film and weathers: the light fractions evaporate within days, leaving "
     "heavier residues that emulsify into 'chocolate mousse' and eventually tar balls.</p>"
     "<p>The damage comes through several routes, and naming the route matters. The surface film cuts gas exchange and "
     "light, so plankton productivity falls. Oil on feathers destroys their waterproofing and insulation, so seabirds die "
     "of cold or drown, and more again from swallowing oil while preening. Shellfish beds are smothered, and the light "
     "aromatic fractions are directly toxic.</p>"
     "<p class=\"step\">Hence the treatment choice. At sea, booms and skimmers remove oil physically, and dispersants may "
     "be used because dilution in a large volume is tolerable. On a shore, dispersants are often <i>worse</i> than the oil "
     "- at Torrey Canyon they killed more intertidal life than the spill - because they are toxic themselves and they "
     "drive the oil into the sediment where it persists. Steam cleaning destroys the community it cleans. Doing nothing, "
     "and letting bacteria degrade the oil, is sometimes the least damaging option.</p>"),
],
# =====================================================================
"pesticides": [
    ("Why pesticide resistance is inevitable, and what to do about it",
     "<p>Resistance is natural selection, not adaptation by individuals, and saying so correctly is usually worth a "
     "mark.</p>"
     "<ol><li>A pest population already contains <b>variation</b>; a few individuals happen to carry an allele that lets "
     "them survive the chemical.</li>"
     "<li>Spraying kills the susceptible majority. That is a <b>selection pressure</b>, and the survivors are "
     "disproportionately the resistant ones.</li>"
     "<li>They breed, and because insects have short generations and huge numbers of offspring, the resistant allele "
     "spreads through the population within a few seasons.</li>"
     "<li>The pesticide stops working, a higher dose or a new chemical is needed, and the cycle begins again - the "
     "'pesticide treadmill'.</li></ol>"
     "<p class=\"step\">So the countermeasures all aim at weakening the selection pressure: rotate between chemicals with "
     "different modes of action, use the minimum effective dose only when monitoring shows the pest is above the economic "
     "threshold, and combine chemicals with cultural and biological control so no one method is doing all the killing. "
     "Leaving untreated refuges keeps susceptible individuals in the gene pool to breed with resistant ones.</p>"),
    ("What makes a 'good' pesticide, and why the properties conflict",
     "<p>The ideal pesticide would be specific to the pest, highly toxic to it and harmless to everything else, active "
     "long enough to work and then degrade to non-toxic products, cheap, and not prone to resistance. No real chemical is "
     "all of these, and the trade-offs are the point.</p>"
     "<p><b>Specificity versus cost:</b> a broad-spectrum chemical controls many pests with one product, but also kills "
     "pollinators and the natural predators of the pest - so pest numbers can rebound higher than before.</p>"
     "<p><b>Persistence versus repeat application:</b> a persistent pesticide needs spraying less often and is cheaper per "
     "season, but it is still there long after the pest has gone, so it accumulates, enters food chains and leaves "
     "residues on the crop. A non-persistent one needs reapplying, costing more fuel and labour.</p>"
     "<p class=\"step\">This is why the organochlorines were replaced by organophosphates and pyrethroids: a deliberate "
     "trade of persistence and bioaccumulation for higher immediate toxicity and shorter life.</p>"),
],
# =====================================================================
"nutrient-pollution": [
    ("Eutrophication step by step - and the mistake almost everyone makes",
     "<p>The sequence must be given in order, and the oxygen must be removed by the right organisms.</p>"
     "<ol><li>Nitrate and phosphate enter the water from fertiliser leaching, sewage effluent or livestock slurry.</li>"
     "<li>Nutrients were the <b>limiting factor</b> for algal growth, so removing the limit causes a population explosion "
     "- an algal bloom.</li>"
     "<li>The bloom at the surface <b>blocks light</b>, so rooted plants below die.</li>"
     "<li>Algae are short-lived; the bloom and the dead plants produce a mass of <b>dead organic matter</b>.</li>"
     "<li><b>Aerobic decomposers</b> multiply on that food supply and use dissolved oxygen in respiration - this is the "
     "step that removes the oxygen.</li>"
     "<li>Deoxygenation kills fish and invertebrates; a high <b>BOD</b> is the measure of it. Anaerobic conditions follow, "
     "releasing hydrogen sulfide and methane.</li></ol>"
     "<p class=\"step\">The common error is 'the algae use up the oxygen'. Algae photosynthesise and produce oxygen by "
     "day; it is the <i>decomposers breaking down the dead algae</i> that cause the crash. Mentioning the decomposers "
     "explicitly is usually the difference between one mark and two.</p>"),
    ("Why sewage treatment is arranged as it is",
     "<p>Each stage removes what the last could not, and knowing which stage does what makes the exam questions "
     "straightforward.</p>"
     "<ul><li><b>Preliminary:</b> screens and grit channels remove rags, plastic and grit that would damage "
     "equipment.</li>"
     "<li><b>Primary:</b> settlement tanks let gravity remove suspended solids as sludge. This is purely physical and "
     "removes perhaps half the BOD.</li>"
     "<li><b>Secondary:</b> the dissolved organic matter is now the problem, and it is removed <b>biologically</b> - "
     "aerobic bacteria in trickling filters or activated sludge oxidise it, which is why the tanks are aerated. This is "
     "where most of the remaining BOD goes.</li>"
     "<li><b>Tertiary:</b> used where the receiving water is sensitive - nitrate and phosphate stripping, and "
     "disinfection. Without it the effluent is low in BOD but still nutrient-rich, and can cause eutrophication "
     "downstream.</li></ul>"
     "<p class=\"step\">The sludge removed is itself a resource: anaerobic digestion produces methane that can power the "
     "works, leaving a digestate usable as fertiliser.</p>"),
    ("Why indicator species and BOD tell you different things",
     "<p>A chemical test gives a snapshot; an ecological survey gives a history, and the best answers use both.</p>"
     "<p><b>BOD</b> measures how much oxygen decomposers consume in a sample over five days, so it shows the organic "
     "load <i>at the moment the sample was taken</i>. A pollution incident the week before, or one that happens the day "
     "after, is invisible.</p>"
     "<p><b>Indicator species</b> integrate conditions over time. Stonefly and mayfly nymphs need high dissolved oxygen "
     "and die when it falls; bloodworms and sludgeworms, with haemoglobin, survive very low oxygen; rat-tailed maggots "
     "breathe air through a tube and tolerate almost anaerobic water. Their presence or absence shows what the water has "
     "been like for weeks, and a single occasional discharge still shows up.</p>"
     "<p class=\"step\">The limitation is the mirror image: indicator species tell you that conditions were poor but not "
     "what the pollutant was or exactly when, and factors other than pollution - substrate, flow, season - affect them "
     "too.</p>"),
],
# =====================================================================
"heavy-metals": [
    ("Why heavy metals are a permanent problem",
     "<p>Organic pollutants can be broken down into simpler, harmless substances. Metals are <b>elements</b>, so nothing - "
     "no decomposer, no chemical treatment, no incinerator - can destroy them. Treatment can only move them or change "
     "their chemical form.</p>"
     "<p>Being non-biodegradable, they accumulate wherever they settle. In organisms they bind to proteins and are stored "
     "in tissue rather than excreted, so they bioaccumulate and biomagnify in exactly the way fat-soluble organic "
     "pollutants do, despite the different chemistry.</p>"
     "<p class=\"step\">Their toxicity has a common mechanism too: they bind to enzymes and denature them, which is why "
     "the symptoms are so varied and often neurological. <b>Lead</b> from petrol, pipes and paint damages the developing "
     "nervous system, so children are the critical group. <b>Mercury</b> discharged to Minamata Bay was converted by "
     "bacteria into fat-soluble methylmercury, biomagnified up the food chain into fish, and caused severe neurological "
     "damage in the people who ate them - the clearest case study of chemical form mattering as much as quantity.</p>"),
],
# =====================================================================
"solid-waste": [
    ("Why the waste hierarchy is in that order",
     "<p>Reduce, re-use, recycle, recover, dispose - the order follows from how much of the original energy and material "
     "each option keeps.</p>"
     "<ul><li><b>Reduce</b> avoids the extraction, manufacture and transport entirely, so it saves the most.</li>"
     "<li><b>Re-use</b> keeps the item in its manufactured form, so only cleaning and transport are spent.</li>"
     "<li><b>Recycle</b> destroys the form but keeps the material, saving the energy of extraction - which is why "
     "recycling aluminium saves about 95% of the energy of smelting it from bauxite, while recycling glass saves far less "
     "because melting sand was never the expensive part.</li>"
     "<li><b>Recover</b> keeps only the energy, by incineration with heat recovery or by digesting organic waste to "
     "methane.</li>"
     "<li><b>Dispose</b> keeps nothing.</li></ul>"
     "<p class=\"step\">Recycling is not automatically best: collecting, sorting and reprocessing use energy and produce "
     "emissions, and if a material is contaminated or mixed, that cost can exceed the saving. This is exactly why "
     "<b>design</b> matters - products made of separable, identifiable materials can be recycled cheaply, and that is the "
     "link to the circular economy.</p>"),
    ("Landfill: why it needs managing for decades after it closes",
     "<p>A modern landfill is not a hole full of rubbish; it is a sealed reactor that keeps working long after the last "
     "load arrives.</p>"
     "<p>Rain percolating through the waste dissolves soluble and toxic substances, producing <b>leachate</b> that would "
     "contaminate groundwater. That is why sites are lined with clay or plastic, and why leachate is collected and "
     "treated.</p>"
     "<p>Inside the compacted, capped waste, conditions become <b>anaerobic</b>, so decomposition produces "
     "<b>landfill gas</b> - roughly half methane, half carbon dioxide. Methane is explosive and a greenhouse gas about 25 "
     "times stronger per molecule than carbon dioxide, so it is collected through wells and burned, ideally to generate "
     "electricity, which converts it to the weaker gas and recovers some energy.</p>"
     "<p class=\"step\">Both processes continue for decades, which is the real argument against landfill: the cost and the "
     "monitoring outlive the operator, and the land is restricted long after the site looks like a grassy hill.</p>"),
],
# =====================================================================
"noise": [
    ("Why noise is measured on a decibel scale and weighted",
     "<p>The ear responds over an enormous range of intensities, so a linear scale would be unusable. The <b>decibel</b> "
     "scale is logarithmic: every 10&nbsp;dB is a tenfold increase in sound intensity, and sounds roughly twice as loud. "
     "So 90&nbsp;dB is not slightly worse than 80&nbsp;dB - it carries ten times the energy.</p>"
     "<p>The ear is also not equally sensitive at all frequencies; it responds most to the mid frequencies of speech and "
     "poorly to very low ones. Measurements are therefore <b>A-weighted</b> (dBA), adjusting each frequency to match "
     "human hearing, so the number reflects the nuisance rather than the physics.</p>"
     "<p class=\"step\">Effects run from annoyance and disturbed sleep, through raised stress and blood pressure, to "
     "permanent hearing loss from prolonged exposure. For wildlife the issue is usually <b>masking</b>: noise covers the "
     "calls used for mating, territory and warning, so animals abandon otherwise suitable habitat near roads - which is "
     "why noise appears as a habitat-fragmentation issue as well as a human health one.</p>"),
],
# =====================================================================
"radiation": [
    ("Why ionising radiation damages living tissue",
     "<p>'Ionising' is the whole mechanism. The radiation carries enough energy to knock electrons off atoms it passes, "
     "creating ions and highly reactive free radicals inside cells. Those react with whatever is nearby, including "
     "DNA.</p>"
     "<p>Two outcomes follow, and they behave quite differently. At high doses, so many cells are killed at once that "
     "tissues fail - radiation sickness, with an effect that scales with dose and a threshold below which it does not "
     "happen. At low doses the danger is a surviving cell whose DNA was altered: that may become a cancer years later, or, "
     "in a gamete, a heritable mutation. Here the <i>probability</i> rises with dose but there may be no safe threshold at "
     "all, which is why limits are set as low as reasonably achievable rather than at a 'safe' level.</p>"
     "<p class=\"step\">Hence the three standard protections - distance, shielding and time - and the two units: the "
     "<b>becquerel</b> measures how much a source decays, while the <b>sievert</b> measures the dose a person actually "
     "receives, which is what determines harm.</p>"),
    ("Half-life, and why 'short-lived' waste is not automatically safer",
     "<p>A half-life is the time for half the radioactive atoms present to decay, and it never changes: after two "
     "half-lives a quarter remains, after three an eighth, approaching zero but never reaching it. 'It will all be gone "
     "after two half-lives' is a standard and costly error.</p>"
     "<p>The subtlety is that half-life and hazard pull in opposite directions. A <b>short</b> half-life means the "
     "isotope decays quickly, so it is intensely radioactive while it lasts but is gone in months - dangerous now, "
     "manageable by storing it until it has decayed. A <b>long</b> half-life means low activity at any moment, but the "
     "hazard persists for thousands of years, so it must be isolated for longer than any human institution has ever "
     "lasted.</p>"
     "<p class=\"step\">This is why waste is separated by category: low-level waste is diluted or buried in shallow "
     "trenches, intermediate-level waste is set in concrete, and high-level waste is cooled in ponds for decades, then "
     "<b>vitrified</b> into glass and intended for deep geological disposal in stable rock.</p>"),
],
}
