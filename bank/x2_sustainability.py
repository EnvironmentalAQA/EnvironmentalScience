"""Extra questions: sustainability (3.6).  One new 9-mark levels question per subtopic plus a second question
of a different type.  Content kept to the AQA 7447 specification wording."""
from gen.model import Q, P, Table, Chart

QUESTIONS = [
    # ---------------- dynamic equilibria 3.6.1 ----------------
    Q("SUS-31", "dynamic-equilibria", "3.6.1", "370-372",
      parts=[
          P("State what is meant by a tipping point.", 1,
            ms=["A threshold beyond which a change becomes self-sustaining / irreversible and the system moves to a new equilibrium"]),
          P("Using examples, discuss how negative feedback mechanisms maintain dynamic equilibria in natural systems, and how human activities can cause these equilibria to be lost.", 9, level=True,
            ms=["Negative feedback resists change and returns a system towards its equilibrium; dynamic equilibrium - inputs and outputs balance although processes continue",
                "Climate: higher temperatures increase cloud cover and albedo; higher CO2 increases photosynthesis and carbon sequestration",
                "Hydrological cycle: increased evaporation leads to increased precipitation",
                "Population regulation: density-dependent factors (food, disease, predation) regulate populations around the carrying capacity (homeostatic regulation)",
                "Diverse systems (coral reefs, tropical rainforests) are more resistant to change than low-diversity human systems (agroecosystems)",
                "Human activities overwhelming feedback: rate of greenhouse gas emissions exceeds sequestration; deforestation reduces photosynthesis; overfishing / removing predators; fertilisers, irrigation and pesticides override natural limits in agriculture",
                "Positive feedback increases change (melting permafrost, ocean acidification, decline of albedo, methane hydrate release, forest and peat fires, cirrus clouds, faster soil decomposition) and may pass tipping points to new equilibria",
                "Justified judgement on how far natural negative feedback can offset human impacts"]),
      ]),

    Q("SUS-32", "dynamic-equilibria", "3.6.1", "370-372",
      parts=[
          P("Which of the following is a positive feedback mechanism in global climate change? Tick <b>one</b> box.", 1,
            mcq=["Increased low-level cloud cover", "Increased photosynthesis", "Melting of permafrost", "Increased precipitation"], ms=["Melting of permafrost"]),
          P("Explain how ocean acidification can act as a positive feedback mechanism in global climate change.", 2,
            ms=["Acidification reduces the growth of organisms with calcium carbonate shells / skeletons (plankton, corals)", "So less carbon is sequestered in the oceans, leaving more CO2 in the atmosphere and increasing warming"]),
          P("Explain why an agroecosystem is less resistant to change than a tropical rainforest.", 2,
            ms=["Low species diversity / simple food web, so a pest or disease can spread easily with few natural predators to control it", "Rainforest has many species and complex interactions, so the loss of one has less effect (more stable)"]),
      ]),

    # ---------------- natural vs human energy & material systems 3.6.2-3.6.3 ----------------
    Q("SUS-33", "natural-systems", "3.6.2", "373-374",
      parts=[
          P("Name the type of molecule that allows natural processes to take place at low temperatures.", 1,
            ms=["Enzymes (which reduce the activation energy of reactions)"]),
          P("Compare the ways in which energy is used in natural systems and in human systems, and evaluate how copying natural energy systems could help reduce carbon footprints and achieve sustainable development.", 9, level=True,
            ms=["Natural processes are driven by renewable energy, especially solar power: hydrological cycle, carbon cycle, nitrogen cycle, atmospheric circulation, thermohaline circulation",
                "Natural processes use low energy-density solar energy, used at low energy density or converted to higher energy-density forms (eg carbohydrates by photosynthesis)",
                "Natural processes occur at low temperatures using enzymes, eg biological nitrogen fixation compared with the Haber process using fossil fuels at high temperature and pressure",
                "Human systems rely on non-renewable, high energy-density fossil fuels and high-temperature processes (smelting, cement, incineration), with large carbon footprints",
                "Copying natural systems: renewable energy (solar, wind, HEP, biofuels), using low-grade heat (heat pumps, CHP, district heating), biological processes (legumes instead of Haber fertiliser, bioleaching), low-temperature manufacturing",
                "Carbon footprints compared between countries and lifestyles to evaluate strategies",
                "Limits: low energy density needs large areas; intermittency and storage; some industrial processes require high temperatures; cost and existing infrastructure; population and affluence",
                "Justified conclusion"]),
      ]),

    Q("SUS-34", "natural-systems", "3.6.3", "373-374",
      parts=[
          P("Explain why the human use of mineral resources reduces their sustainable exploitation.", 2,
            ms=["Minerals are often dispersed after use (eg paints, fertilisers) or used in mixtures / alloys from which separation is difficult", "So recovery and re-use are difficult and new extraction is needed"]),
          P("Explain how natural processes use a small number of elements to produce a wide range of materials.", 2,
            ms=["A few abundant elements (C, H, O, N, P, S) build into a small number of monomers (sugars, amino acids)", "These build into many polymers (carbohydrates, proteins), which are broken down to the same monomers and re-used"]),
          P("State why natural waste products rarely cause toxicity problems.", 1,
            ms=["They are biodegradable / broken down to non-toxic products that are raw materials for other natural processes"]),
      ]),

    # ---------------- circular economy 3.6.4 ----------------
    Q("SUS-35", "circular-economy", "3.6.4", "374-389",
      parts=[
          P("Explain what is meant by the separation of technical and biological materials.", 1,
            ms=["Biodegradable materials are kept separate from technical materials such as metals and plastics so each can be recycled / composted and re-used"]),
          P("Evaluate the extent to which the principles of the circular economy can be applied to water supplies, waste management and land uses that support natural ecosystems.", 9, level=True,
            ms=["Principles: cycling of materials; energy from renewable sources; human activities support ecosystems; separation of technical and biological materials; diverse systems; connected systems where wastes are raw materials; design for end-of-life re-use; optimum not maximum production",
                "Water supplies: water conservation (metering, low water-use appliances, greywater use) and catchment management (reforestation, wetlands) to protect the natural hydrological cycle; treated waste water returned to rivers",
                "Waste management: reduced use, reuse, repurposing, recycling; composting / anaerobic digestion returns nutrients to soils; design for dismantling; landfill and incineration are linear",
                "Land uses supporting natural ecosystems: inclusion of living organisms in urban landscapes - green roofs, parks, street trees, urban wetlands, wildlife corridors - conserve wildlife, reduce flooding / heat and improve quality of life",
                "Links with other areas: mineral supplies (low-grade ores, recycling), pollution control (non-release technologies such as fuel cells), energy (renewables, low-temperature processes)",
                "Barriers: cost, existing infrastructure, consumer behaviour, mixed materials, economic growth models based on consumption, need for legislation and international cooperation",
                "Justified conclusion on how far circular principles can be applied"]),
      ]),

    Q("SUS-36", "circular-economy", "3.6.4", "374-389",
      intro="Table 1 shows the ecological footprints of three countries. The global biocapacity is 1.6 global hectares (gha) per person.",
      figures=[Table(["Country", "Ecological footprint / gha per person", "Biocapacity / gha per person"], [["P", "7.8", "4.1"], ["Q", "4.2", "1.1"], ["R", "1.2", "0.9"]])],
      parts=[
          P("Calculate how many Earths would be needed if everyone lived like the people of country Q.", 1, calc=True, ms=["4.2 / 1.6 = 2.6 Earths (accept 2.63)"]),
          P("Calculate the percentage by which the ecological footprint of country P exceeds its biocapacity.", 2, calc=True, unit="%",
            ms=["(7.8 - 4.1) / 4.1 x 100", "= 90% (accept 90.2%)"]),
          P("Explain how a country can have an ecological footprint larger than its biocapacity.", 2,
            ms=["It imports resources (food, timber, fuels) produced using land / sea in other countries", "And its CO2 emissions are absorbed by the global environment / it uses non-renewable resources faster than they are replaced (overshoot)"]),
          P("Explain what is meant by 'optimum production rather than maximum production' in the circular economy.", 3,
            ms=["Natural systems over-produce (eg nectar, fruit, leaf litter) to support processes they rely on", "Such as pollinators, seed dispersal agents, decomposers and mycorrhizal fungi", "Agroecosystems aim for maximum harvested yield, removing this support, so they need artificial inputs"]),
          P("Give <b>two</b> ways in which product design can support the circular economy.", 2, items=2,
            ms=["Design for easy dismantling / material separation at end of life", "Use of recyclable / re-usable components and materials (easier component identification)", "Longer product lifetime / repairable products", "Reduce the amount of material and energy used"]),
      ]),
]
