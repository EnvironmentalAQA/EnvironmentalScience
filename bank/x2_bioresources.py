"""Extra questions: biological resources (3.5).  One new 9-mark levels question per subtopic (two for
manipulation of food species, including one on genetic manipulation) plus questions of other types.
Content kept to the AQA 7447 specification wording."""
from gen.model import Q, P, Table, Chart

QUESTIONS = [
    # ---------------- agroecosystems 3.5.1.1 ----------------
    Q("AGR-21", "agroecosystems", "3.5.1.1, 3.5.1.5", "306-320",
      parts=[
          P("State what is meant by a barrier crop.", 1,
            ms=["A crop (or strip of plants) grown around / between the main crop to block the spread of pests or disease (eg a tall crop that stops pests reaching it)"]),
          P("Evaluate the use of cultural methods of pest control as alternatives to chemical pesticides.", 9, level=True,
            ms=["Pests: predators, competitors and pathogens - insects, fungi, weeds, bacteria; pesticides cause problems through toxicity, persistence, poor specificity, resistance and harm to pollinators",
                "Crop rotation / cultivation management: breaks the life cycle of pests specific to one crop; weeding and mulching suppress weeds",
                "Barrier crops and companion crops / polyculture: block or confuse pests, attract pests away or attract natural enemies",
                "Predator habitats: beetle banks, hedgerows, field margins support predators such as ground beetles and ladybirds",
                "Biological control: introduced predators / pathogens (eg Encarsia wasp for whitefly in greenhouses, myxomatosis); can fail or attack non-target species (cane toad)",
                "Sterile male technique (screwworm, fruit flies) and pheromone traps (monitoring and mass trapping / mating disruption) - highly specific",
                "Genetic resistance: crop varieties bred (or GM) to resist pests",
                "Evaluation: more specific, less pollution, no residues, cheaper long term, but slower, often less effective at high pest densities, more labour / knowledge, may reduce yields; integrated control combines them with minimal targeted pesticide use; justified conclusion"]),
      ]),

    Q("AGR-22", "agroecosystems", "3.5.1.1", "306-320",
      intro="Table 1 shows food conversion ratios (FCRs) for four livestock species.",
      figures=[Table(["Species", "FCR (kg feed per kg live mass gain)"], [["Farmed salmon", "1.2"], ["Broiler chicken", "1.8"], ["Pig", "3.0"], ["Beef cattle", "8.0"]])],
      parts=[
          P("Calculate the mass of feed needed to produce 500 kg of broiler chicken.", 1, calc=True, unit="kg", ms=["500 x 1.8 = 900 kg"]),
          P("Suggest why salmon and chickens have lower FCRs than beef cattle.", 2,
            ms=["Salmon are ectotherms so use little food energy to keep warm; fish are supported by water so use less energy for movement / support", "Chickens are bred to grow rapidly and kept with little movement; cattle are large, slow-growing and digest cellulose inefficiently / lose energy as methane"]),
          P("Explain how controlling the movement and temperature of livestock reduces food chain energy losses.", 2,
            ms=["Restricting movement (housing, small pens) reduces energy used in muscle contraction / respiration", "Keeping animals warm reduces the food energy used for thermoregulation, so more is converted to growth"]),
          P("Explain why the use of antibiotics as growth promoters is a cause for concern.", 2,
            ms=["Regular low doses select for antibiotic-resistant bacteria", "Resistant strains may spread to humans, making infections harder to treat"]),
          P("Describe <b>two</b> ways in which farmers can protect pollinators of flowering crops.", 2, items=2,
            ms=["Controlled use of pesticides that harm bees (eg avoid spraying during flowering / use selective pesticides / restrictions on neonicotinoids)", "Introduction of beehives to flowering crops", "Provide wildflower margins / habitats for wild pollinators"]),
          P("State <b>one</b> reason why soil detritivores and decomposers are important in agroecosystems.", 1,
            ms=["They break down dead organic matter, releasing nutrients (nutrient supply) and improving soil structure"]),
      ]),

    # ---------------- manipulation of food species & energetics 3.5.1.2 ----------------
    Q("FS-21", "food-species", "3.5.1.2", "321-327",
      intro="Table 1 shows data from a study comparing a genetically modified (GM) Bt cotton variety with a conventional variety grown in the same region.",
      figures=[Table(["Feature", "Conventional cotton", "Bt cotton"], [["Insecticide sprays per season", "12", "3"], ["Mean yield / tonnes per hectare", "1.4", "1.9"], ["Cost of seed / &pound; per hectare", "20", "60"]])],
      parts=[
          P("Calculate the percentage increase in yield of the Bt cotton compared with the conventional cotton.", 2, calc=True, unit="%",
            ms=["(1.9 - 1.4) / 1.4 x 100", "= 36% (accept 35.7%)"]),
          P("Explain how the Bt gene reduces the need for insecticide sprays.", 2,
            ms=["A gene from the bacterium Bacillus thuringiensis was transferred into the cotton so the plant produces a toxin (Bt toxin) in its tissues", "Insect pests (eg bollworms) that eat the plant are killed, so fewer sprays are needed"]),
          P("Suggest <b>two</b> reasons why the increase in profit for farmers may be smaller than the increase in yield suggests.", 2, items=2,
            ms=["Seed costs three times as much / must be bought every season from the patent-holding company", "Secondary pests not affected by Bt toxin may still need spraying", "Pests may evolve resistance to Bt toxin over time", "Higher yields may lower prices"]),
          P("Evaluate the use of genetic engineering (GM / transgenics) to increase agricultural productivity, compared with the other methods of genetic manipulation of food species.", 9, level=True,
            ms=["Selective breeding: individuals with desired features chosen as parents over many generations (eg high-yield wheat, dairy cattle); slow, limited to variation within the species / closely related species that can interbreed; unwanted linked characteristics; loss of genetic diversity / inbreeding",
                "Cross-breeding and hybrid vigour (eg Zebu x European cattle); artificial insemination and embryo transfer spread desired genes rapidly",
                "Asexual reproduction / vegetative propagation / cloning: offspring genetically identical, so desirable features preserved (bananas, potatoes, apple grafting; cloned livestock); but no new variation and whole crop vulnerable to the same disease (eg banana Panama disease)",
                "Genetic engineering: single genes transferred between unrelated species, faster and more precise than breeding; eg Bt crops (pest resistance, fewer insecticide sprays), herbicide-resistant soya, golden rice (vitamin A), drought / salt tolerance, faster-growing GM salmon",
                "Advantages of GM: increased yields and food security; reduced pesticide use; nutritional improvement; crops for marginal land",
                "Concerns: genetic contamination - gene transfer by pollen to wild relatives / non-GM and organic crops; antibiotic-resistance marker genes; possible allergies; effects on non-target species; herbicide-resistant weeds and increased herbicide use; pest resistance to Bt",
                "Social / economic: patented seed must be bought each year, cost to poor farmers, control by large companies, reduced seed saving and crop diversity; public opposition and regulation (precautionary principle in the EU)",
                "Evaluation: all methods reduce genetic diversity to some extent and depend on wild relatives as gene sources; GM most powerful but most controversial; benefits depend on trait and context; justified conclusion"]),
      ]),

    Q("FS-22", "food-species", "3.5.1.2", "321-327",
      parts=[
          P("State what is meant by an energy subsidy in agriculture.", 1,
            ms=["Energy input other than sunlight (eg fuel for machinery, fertiliser and pesticide manufacture, transport, processing) used to increase productivity"]),
          P("Evaluate the advantages and disadvantages of increasing agricultural productivity by growing monocultures at high crop and stocking densities.", 9, level=True,
            ms=["Monocultures: one crop over a large area allows specialised machinery, uniform sowing / harvesting / spraying, economies of scale, high yields of the most profitable crop; intensive systems have high productivity per hectare",
                "Stocking / crop density: high densities maximise use of light and land and output per hectare; but increase competition between plants, so optimum density chosen",
                "Disadvantages of monocultures: easy spread of pests and disease (abundant food, host specificity) so more pesticides; same nutrient demands deplete soils; low biodiversity and loss of habitats / pollinators / predators; soils left bare at times, increasing erosion",
                "High livestock densities: disease spread, need for antibiotics, waste / pollution, welfare concerns, overgrazing",
                "Energetics: intensive systems have high productivity but low energy efficiency / energy ratio because of large energy subsidies (machinery, fertilisers, pesticides, transport, processing); extensive systems have lower productivity per hectare but higher energy ratios",
                "Sustainability: reliance on fossil fuels and inorganic fertilisers; low-diversity agroecosystems are unstable (contrast diverse natural systems); alternatives - crop rotation, polyculture, integrated control",
                "Justified conclusion balancing food production against environmental costs"]),
      ]),

    Q("FS-23", "food-species", "3.5.1.2", "321-324",
      parts=[
          P("Which method of genetic manipulation produces offspring that are genetically identical to the parent? Tick <b>one</b> box.", 1,
            mcq=["Cross-breeding", "Selective breeding", "Transgenics", "Vegetative propagation"], ms=["Vegetative propagation"]),
          P("Explain why selective breeding can reduce the genetic diversity of a crop or livestock breed.", 2,
            ms=["Only individuals with the desired characteristics are used as parents, so other alleles are lost from the gene pool", "Breeding from a few related individuals causes inbreeding, increasing the risk of genetic disease / reduced vigour"]),
          P("Explain what is meant by genetic contamination as an environmental impact of agriculture.", 2,
            ms=["Genes from crops (especially GM genes, eg herbicide resistance) spread by pollen into wild relatives or non-GM crops", "Wild populations lose their distinct genetic characteristics / herbicide-resistant weeds could develop"]),
      ]),

    # ---------------- impacts, social/economic/political factors, sustainability 3.5.1.3-3.5.1.5 ----------------
    Q("AGI-21", "agri-impacts", "3.5.1.4", "328-337",
      parts=[
          P("Give <b>one</b> example of a religious factor that influences consumer choice of food.", 1,
            ms=["Eg pork not eaten by Muslims or Jews; beef not eaten by Hindus; vegetarianism in some religions; halal / kosher requirements"]),
          P("Discuss how social, cultural, economic and political factors influence agricultural production and its environmental impacts.", 9, level=True,
            ms=["Consumer choice - social (convenience foods, out-of-season produce, food miles), cultural (traditional diets, meat consumption rising with affluence), religious and ethical factors (vegetarianism, animal welfare, organic and fairtrade food)",
                "Economic factors - subsidies, guaranteed prices and quotas encouraged increased production in post-war Europe, leading to hedge removal, wetland drainage, ploughing of grassland and surpluses (food mountains)",
                "Quotas (eg milk) and set-aside reduced over-production; agri-environment schemes now pay for conservation features",
                "Political factors - trade controls (tariffs, import restrictions), economic controls, subsidies; food security policies; international trade means LEDCs grow cash crops for export, sometimes on land cleared from forest",
                "Environmental consequences: intensification increases fertiliser and pesticide pollution and habitat loss; meat demand increases land and water use and methane emissions; ethical choices can reduce impacts",
                "Evaluation: policy changes can rapidly change farming practices; consumer influence limited by price and information; justified conclusion on which factors are most influential"]),
      ]),

    Q("AGI-22", "agri-impacts", "3.5.1.3, 3.5.1.5", "328-337",
      parts=[
          P("Which agricultural activity is the main source of methane? Tick <b>one</b> box.", 1,
            mcq=["Applying nitrate fertiliser", "Keeping cattle and other ruminants", "Ploughing grassland", "Spraying insecticides"], ms=["Keeping cattle and other ruminants"]),
          P("Explain how low tillage techniques reduce energy inputs and increase sustainability.", 2,
            ms=["Less ploughing means less fuel used by machinery", "Soil structure, organic matter and soil biota are conserved, reducing erosion and CO2 release"]),
          P("Explain how unsustainable irrigation can change the hydrological cycle.", 2,
            ms=["Abstraction from rivers / aquifers faster than replenishment lowers water tables / river flows", "Increases evaporation from fields, and may cause salinisation; less water reaches downstream areas (eg Aral Sea)"]),
      ]),

    # ---------------- marine productivity & fishing 3.5.2.1-3.5.2.2 ----------------
    Q("FISH-21", "fishing", "3.5.2.2", "338-351",
      intro="Table 1 shows data for a demersal fish stock.",
      figures=[Table(["Year", "Total catch / thousand tonnes", "Fishing effort / thousand vessel-days", "Mean age of fish caught / years"],
                     [["2000", "48", "1.2", "5.1"], ["2010", "40", "1.6", "3.8"], ["2020", "30", "1.5", "2.6"]])],
      parts=[
          P("Calculate the catch per unit effort (CPUE) in 2000 and in 2020, and the percentage change.", 3, calc=True, unit="%",
            ms=["2000: 48 / 1.2 = 40 tonnes per vessel-day", "2020: 30 / 1.5 = 20 tonnes per vessel-day", "Percentage change = -50% (a 50% decrease)"]),
          P("Explain why a fall in the mean age of the catch suggests the stock is being overfished.", 3,
            ms=["Older / larger fish are being removed faster than they are replaced", "Many fish are caught before they reach maturity / have bred, so recruitment falls", "Older fish produce more eggs (higher fecundity), so breeding success falls further"]),
          P("Evaluate the methods used to estimate fish populations and the Maximum Sustainable Yield, and explain why fisheries management based on these estimates has often failed to prevent overfishing.", 9, level=True,
            ms=["MSY is the largest catch that can be taken without reducing the population: depends on the relationship between biomass, recruitment, growth, natural mortality and catch",
                "Sampling the commercial catch: catch size, catch per unit fishing effort, mean fish size and mean age (otoliths / scales) - cheap and large data sets but biased by fishing methods, technology improvements (better sonar) keep CPUE high while stocks fall, misreporting and discards",
                "Research data: breeding success - egg / larvae density and survival; research vessel surveys - independent of commercial bias but expensive and limited",
                "Uncertainty: fish cannot be seen or counted directly; natural fluctuations in recruitment (eg El Ni&ntilde;o), migration, food web interactions; time lag between data collection and quota setting",
                "Failures: quotas set above scientific advice for economic / political reasons; illegal / unreported catches; by-catch and discards not counted; MSY of single species ignores food web effects; k-selected species (orange roughy, cod) recover slowly",
                "Improvements: precautionary quotas below MSY, no-take zones, minimum and maximum catch sizes, restricted effort, monitoring with satellites / observers",
                "Justified conclusion"]),
      ]),

    Q("FISH-22", "fishing", "3.5.2.1-3.5.2.2", "338-351",
      parts=[
          P("Which of the following explains why areas of upwelling have high marine productivity? Tick <b>one</b> box.", 1,
            mcq=["Water temperatures are higher", "Nutrient-rich water is brought up into the photic zone", "There is more light in deep water", "Salinity is lower"], ms=["Nutrient-rich water is brought up into the photic zone"]),
          P("Explain how acoustic deterrent devices ('dolphin pingers') reduce by-catch.", 2,
            ms=["They emit sounds that warn / deter dolphins and porpoises from approaching the nets", "So fewer cetaceans become entangled and drown"]),
          P("Explain why a maximum catch size can help conserve a fish population.", 2,
            ms=["Large, old fish are protected", "These produce many more / larger eggs, so recruitment is maintained"]),
      ]),

    # ---------------- aquaculture 3.5.2.3 ----------------
    Q("AQUA-21", "aquaculture", "3.5.2.3", "352-359",
      parts=[
          P("State what is meant by extensive aquaculture.", 1,
            ms=["Low-density rearing with few inputs, where the fish / shellfish rely mainly on natural food (eg mussels on ropes, carp in ponds)"]),
          P("Compare the relative merits of extensive and intensive aquaculture, and evaluate the methods that can be used to reduce the environmental impacts of aquaculture.", 9, level=True,
            ms=["Intensive: high stocking densities, high productivity per unit area, control of breeding / genetics, nutrition, disease, competition and abiotic factors (temperature, dissolved oxygen, light, water flow); but high energy and feed inputs, often carnivorous species (salmon, shrimp) fed on fishmeal",
                "Extensive: low inputs, lower productivity, better energy efficiency, often herbivorous / filter-feeding species (carp polyculture, mussels), fewer pollution problems",
                "Environmental impacts: organic wastes and nutrients (eutrophication, deoxygenation under cages), escapes (genetic contamination of wild stocks, disease, competition), parasites (sea lice) and disease spread to wild fish, pesticides / antibiotics, habitat loss (mangroves for shrimp), wild fish caught for feed, predator control",
                "Reducing impacts: fish farm location (good water flow / dispersal, away from wild salmon rivers), control of organic wastes (collection, IMTA with shellfish and seaweeds), lower stocking density, control of escapes (stronger nets, sterile triploid fish), feeding control to reduce waste, reduced pesticides / antibiotics (vaccines, cleaner fish), choosing species low in the food chain and sustainable feed sources",
                "Evaluation: intensive systems produce most food but have the greatest impacts; impacts can be reduced but rarely removed; cost implications; justified conclusion"]),
      ]),

    Q("AQUA-22", "aquaculture", "3.5.2.3", "352-359",
      parts=[
          P("Complete Table 1 by giving a method used to control each abiotic factor in an intensive fish farm.", 3,
            table=Table(["Abiotic factor", "Method of control"], [["Dissolved oxygen", ""], ["Temperature", ""], ["Light levels", ""]], blank=True, col_widths=[5, 9]),
            ms=["Dissolved oxygen: aeration / pumping in oxygen / increasing water flow; lower stocking density", "Temperature: heated water / waste heat from power stations / site selection / shade", "Light levels: artificial lighting to control growth and maturation / shading"]),
          P("Explain why fish farms that rear herbivorous species reduce the pressure on wild fish stocks more than those rearing carnivorous species.", 2,
            ms=["Carnivorous species are fed fishmeal / fish oil made from wild-caught fish", "Herbivores feed lower in the food chain so less energy is lost - more food produced per unit of input (trophic level efficiency)"]),
      ]),

    # ---------------- forest resources 3.5.3 ----------------
    Q("FOR-21", "forests", "3.5.3.3", "360-369",
      parts=[
          P("Give <b>one</b> way deforestation can reduce rainfall in areas downwind.", 1,
            ms=["Less transpiration (and interception / evaporation) so less water vapour is returned to the atmosphere to fall as rain further inland"]),
          P("Evaluate the sustainable forest management strategies that can be used to reduce the impacts of deforestation while still obtaining forest resources.", 9, level=True,
            ms=["Causes of deforestation: exploitation above the MSY; clearance for alternative land uses (agriculture, ranching, mining, reservoirs, roads)",
                "Impacts to be reduced: loss of resources (timber, fuel, fibres, food, medicines), reduced biodiversity and fragmentation, changes to hydrology (less interception and transpiration, more runoff), soil impacts (less organic matter, erosion), climate (higher albedo, less carbon sequestration, less rainfall downwind)",
                "Selective logging: only mature trees of selected species removed; canopy and soil protection maintained; directional felling, minimal roads; extraction rate below regrowth rate (MSY)",
                "Mixed species plantations and indigenous species: more niches and higher biodiversity than single-species non-indigenous plantations; more resistant to pests",
                "Mixed age structure: continuous cover, multiple canopy layers, continuous harvests; compare with close-planted, even-aged plantations with high productivity but low biodiversity",
                "Other measures: certification (FSC), involvement of local communities, protected areas, agroforestry, reforestation",
                "Evaluation: sustainable systems produce less timber per hectare than plantations; enforcement and illegal logging; economic pressure to clear land for agriculture; justified conclusion"]),
      ]),

    Q("FOR-22", "forests", "3.5.3.1-3.5.3.2", "360-369",
      intro="Table 1 compares a single-species conifer plantation with a mixed native broadleaf woodland of the same area.",
      figures=[Table(["Feature", "Conifer plantation", "Mixed native woodland"], [["Timber increment / m<sup>3</sup> per hectare per year", "14", "5"], ["Number of tree species", "1", "9"], ["Number of breeding bird species", "11", "34"], ["Age range of trees / years", "25-30", "5-250"]])],
      parts=[
          P("Calculate how many times greater the timber increment of the plantation is than that of the native woodland.", 1, calc=True, ms=["14 / 5 = 2.8 times"]),
          P("Explain why the plantation has a higher timber productivity.", 3,
            ms=["Fast-growing non-indigenous species selected for timber", "Close planting maximises use of light / land for the timber species", "Simple age structure - trees harvested at the age of maximum growth rate; competing species removed"]),
          P("Explain why the plantation supports fewer bird species.", 3,
            ms=["Single species and simple age structure provide few niches / one canopy layer", "Non-indigenous trees support few native insects (food for birds)", "Close planting shades out the shrub layer and ground flora; no old trees with holes / deadwood for nesting"]),
          P("Describe <b>three</b> ecosystem services provided by forests other than the provision of habitat.", 3, items=3,
            ms=["Atmospheric regulation: photosynthesis removes CO2 / releases oxygen", "Regulation of the hydrological cycle: interception and transpiration reduce flooding / maintain rainfall", "Climate regulation: carbon sequestration, low albedo, cooling by transpiration", "Soil conservation: roots and leaf litter reduce erosion", "Recreation / amenity uses"]),
      ]),
]
