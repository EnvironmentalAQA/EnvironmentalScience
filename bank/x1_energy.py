"""Extra questions: energy resources (3.3).  One new 9-mark levels question per subtopic plus a second
question of a different type.  Content kept to the AQA 7447 specification wording."""
from gen.model import Q, P, Table, Chart

QUESTIONS = [
    # ---------------- importance & features of energy resources 3.3.1-3.3.3 ----------------
    Q("ENF-21", "energy-features", "3.3.3", "170-182",
      parts=[
          P("State what is meant by the embodied energy of a piece of equipment such as a wind turbine.", 1,
            ms=["The total energy used to extract the raw materials, manufacture, transport and install it (and eventually dismantle it)"]),
          P("Evaluate the environmental impacts of energy resource exploitation that occur before the energy is used, compared with the impacts that occur as a consequence of its use.", 9, level=True,
            ms=["Before use - fuel extraction: coal mines (spoil, subsidence, acid mine drainage, land take, methane), oil extraction (oil spills, leakage during drilling, habitat damage); fuel processing (refineries, coal washing)",
                "Equipment manufacture and embodied energy for all resources, including renewables (steel and concrete for turbines, materials for PV); site development / operation; transport of combustible fuels (tankers, pipelines - spills, habitat fragmentation)",
                "Habitat damage: fuel extraction; power station and equipment location; ecological impacts of tidal schemes (mudflats, bird feeding areas) and HEP schemes (flooding of valleys, fish migration); pipelines and cables",
                "Consequences of use: atmospheric pollution from fossil fuels (CO2, SOx, NOx, smoke), oil pollution, radioactive waste, noise pollution from wind power, thermal pollution from steam turbine power stations",
                "Depletion of non-renewable reserves",
                "Comparison: for fossil fuels the impacts of use (climate change, acid rain) are usually greatest; for renewables and nuclear most impacts are before use (manufacture, construction, site) and are smaller per unit of energy; nuclear waste impacts continue long after use",
                "Judgement on which stage matters most for different resources, and how a full life-cycle view changes comparisons between resources"]),
      ]),

    Q("ENF-22", "energy-features", "3.3.2", "170-182",
      intro="1 kWh = 3.6 MJ. Table 1 shows the energy densities of three fuels.",
      figures=[Table(["Fuel", "Energy density / MJ kg<sup>-1</sup>"], [["Dry wood", "16"], ["Coal", "24"], ["Natural gas", "54"]])],
      parts=[
          P("A house uses 4 500 kWh of heat a year. Calculate the mass of coal that would supply this energy, assuming all the energy in the coal is used.", 2, calc=True, unit="kg",
            ms=["4 500 x 3.6 = 16 200 MJ", "16 200 / 24 = 675 kg"]),
          P("Which feature of an energy resource is described by the statement 'wind power is only available when the wind blows'? Tick <b>one</b> box.", 1,
            mcq=["Abundance", "Energy density", "Intermittency", "Locational constraint"], ms=["Intermittency"]),
          P("Explain why the need for energy conversions to produce point-of-use energy reduces the usefulness of some resources.", 2,
            ms=["Each conversion (eg heat to kinetic to electrical) wastes some energy, so the overall efficiency falls", "Extra equipment / cost is needed; eg nuclear and solar energy must be converted to electricity before most uses, whereas gas can be burned directly for heat"]),
      ]),

    # ---------------- fossil fuels & nuclear 3.3.4.1 ----------------
    Q("FN-21", "fossil-nuclear", "3.3.4.1", "183-196",
      parts=[
          P("State the two isotopes of hydrogen used as fuel in nuclear fusion research.", 1, ms=["Deuterium and tritium"]),
          P("Evaluate the potential of new nuclear fission and fusion technologies to secure future energy supplies.", 9, level=True,
            ms=["Fission uses uranium-235 (0.7% of natural uranium); high energy density, reliable base load, low carbon emissions in operation; but high-grade uranium reserves are limited",
                "Improved uranium extraction: low-grade ores, by-product of phosphate / copper mining, coal ash, polymer adsorption from seawater (huge resource but low concentration, high cost)",
                "Plutonium (fast breeder) reactors convert non-fissile U-238 into fissile Pu-239, using up to 60 times more of the uranium; but plutonium is toxic, a nuclear weapons proliferation risk, liquid sodium coolant hazards, few successful reactors",
                "Thorium reactors: thorium more abundant than uranium, produces less long-lived waste and less weapons-usable material; technology still at development stage",
                "Fusion as a research technology: toroidal reactors (tokamaks, eg JET, ITER) using magnetic confinement, and laser fusion; fuels abundant (deuterium from seawater, tritium bred from lithium); little long-lived waste and no runaway reaction",
                "Fusion difficulties: very high temperatures, containment, energy input still close to or above output, very expensive, not expected commercially for decades",
                "General issues: radioactive waste, decommissioning, cost, public opinion, long construction times; time scale vs urgency of climate change",
                "Justified conclusion on how much these technologies could contribute and when"]),
      ]),

    Q("FN-22", "fossil-nuclear", "3.3.4.1", "183-190",
      intro="A coal-fired power station emits 6.0 million tonnes of CO<sub>2</sub> a year. A carbon capture and storage (CCS) system would capture 90% of this, but would use 20% of the station's energy output.",
      parts=[
          P("Calculate the mass of CO_2 that would still be released each year.", 1, calc=True, unit="million tonnes", ms=["6.0 x 0.10 = 0.6 million tonnes"]),
          P("Explain why the station would need to burn more coal per unit of electricity sold if CCS were installed.", 2,
            ms=["CCS uses energy for separating / compressing / pumping the CO2 (20% of output)", "So more coal must be burned to supply the same amount of electricity to consumers - faster depletion and more other impacts of coal mining"]),
          P("Describe how directional drilling increases the amount of oil that can be extracted.", 2,
            ms=["Wells can be drilled at an angle / horizontally from one platform", "So oil can be reached under sensitive areas or from a single site, and a long horizontal section through thin reservoir rock allows more oil to flow in"]),
          P("Explain the difference between coal gasification and coal liquefaction.", 2,
            ms=["Gasification: coal reacted with steam / oxygen to produce a gas (syngas: carbon monoxide and hydrogen) - can be done underground for deep / thin seams", "Liquefaction: coal converted to liquid fuels (eg for vehicles) by adding hydrogen"]),
          P("Give <b>three</b> environmental concerns about hydraulic fracturing (fracking).", 3, items=3,
            ms=["Contamination of aquifers by chemicals or methane", "Large volumes of water used and contaminated waste water to dispose of", "Small earth tremors", "Methane leakage (greenhouse gas)", "Land take, traffic and noise at well sites", "Prolongs fossil fuel use and CO2 emissions"]),
      ]),

    # ---------------- renewable energy technologies 3.3.4.1 ----------------
    Q("REN-21", "renewables", "3.3.4.1", "196-217",
      intro="Figure 1 shows the best laboratory efficiency of three types of photovoltaic cell.",
      figures=[Chart("bar", "Type of PV cell", "Maximum efficiency / %", {"Efficiency": [("Amorphous silicon", 14), ("Crystalline silicon", 27), ("Multi-junction", 47)]}, y_min=0, y_max=50)],
      parts=[
          P("Explain why multi-junction PV cells are more efficient than single-junction cells.", 2,
            ms=["Several layers of different semiconductor materials each absorb a different range of wavelengths", "So more of the solar spectrum is converted to electricity"]),
          P("Explain how anti-reflective surfaces increase the output of solar panels.", 1,
            ms=["Reduce the proportion of light reflected from the surface so more is absorbed by the cells"]),
          P("Explain how improvements in solar and tidal power technologies are increasing the contribution these resources can make to energy supplies, and evaluate the factors that still limit their use.", 9, level=True,
            ms=["Photothermal solar: water heating panels; heat pumps extract low-temperature heat from air / ground / water to supply more heat energy than the electricity used",
                "Photovoltaic: falling costs, multi-junction cells and anti-reflective surfaces increase efficiency; can be built into roofs and used at the point of use",
                "Concentrating Solar Power: mirrors focus sunlight to produce high temperatures for steam turbines; molten salt storage allows generation at night",
                "Limits of solar: intermittent (night, cloud, season), low energy density so large areas needed, best at low latitudes / far from demand, embodied energy and materials",
                "Tidal barrages (eg La Rance): predictable, large output, but high cost, flood mudflats and change sedimentation, affecting birds and fish migration",
                "Tidal lagoons: built offshore with less impact on estuaries; in-stream turbines: placed in tidal currents, smaller impacts, modular, but few sites with fast currents, maintenance in marine conditions",
                "Tidal power is predictable but output varies with the tidal cycle (two peaks a day; spring / neap tides) so it does not match demand without storage",
                "Justified conclusion on the extent to which technology has overcome the limitations"]),
          P("A house needs 14 000 kWh of heat a year. A heat pump supplies 3.5 kWh of heat for every 1 kWh of electricity it uses. Calculate the electricity used by the heat pump in a year.", 2, calc=True, unit="kWh",
            ms=["14 000 / 3.5", "= 4 000 kWh"]),
          P("Give <b>one</b> advantage of a vertical axis wind turbine (VAWT) compared with a horizontal axis wind turbine (HAWT).", 1,
            ms=["Any one from: works with wind from any direction without turning; generator can be at ground level so easier maintenance; quieter / works better in turbulent urban winds; less risk to birds"]),
      ]),

    Q("REN-22", "renewables", "3.3.4.1", "196-217",
      parts=[
          P("Which renewable energy technology is designed for rivers with only a small difference in water height? Tick <b>one</b> box.", 1,
            mcq=["Low-head turbine", "Pumped-storage HEP", "Tidal barrage", "Wave power device"], ms=["Low-head turbine"]),
          P("Explain how geothermal energy can be used in district heating systems even where rock temperatures are too low to generate electricity.", 2,
            ms=["Low-temperature fluids (hot water from aquifers / mines) can still heat buildings directly", "Hot water is piped through insulated mains to many buildings in an area"]),
          P("Describe <b>two</b> ways in which biofuels can be produced using microorganisms.", 2, items=2,
            ms=["Algae grown in ponds / tubes produce oils converted to biodiesel, or hydrogen under certain conditions", "Yeast / bacteria ferment sugars or cellulose to bioethanol", "Anaerobic bacteria digest organic wastes to produce biogas (methane)"]),
      ]),

    # ---------------- supply / demand & energy storage 3.3.4.1 ----------------
    Q("EST-21", "energy-storage", "3.3.4.1", "217-224",
      parts=[
          P("Give <b>one</b> short-term cause of a sudden increase in electricity demand.", 1,
            ms=["Mealtimes / kettles switched on at the end of a popular TV programme (TV 'pickup')"]),
          P("Evaluate the potential of a 'hydrogen economy', including power-to-gas (P2G) systems and fuel cells, to help match fluctuating energy supplies to fluctuating demand.", 9, level=True,
            ms=["Problem: intermittent renewables (wind, solar, wave) produce electricity when it may not be needed; demand varies with weather, season, weekday / weekend and time of day",
                "P2G: surplus electricity used to electrolyse water to hydrogen, which can be stored, added to the gas grid or converted to methane",
                "Fuel cells convert hydrogen back to electricity (and heat) with water as the only product; no combustion so no NOx, CO or particulates; can power vehicles and buildings",
                "Hydrogen storage: compressed gas, liquefied (very low temperatures), metal hydrides - each with problems (high pressure tanks, energy for cooling, mass of hydride)",
                "Advantages: long-term / seasonal storage on a large scale, unlike most batteries; decarbonises transport and heating; reduces dependence on imported fuels",
                "Disadvantages: low round-trip efficiency (energy lost in electrolysis and fuel cell); low energy density by volume; leakage, flammability; expensive catalysts (platinum); new infrastructure needed",
                "Comparison with other storage: pumped-storage HEP (efficient but few sites), rechargeable batteries / V2G (fast response but short duration), compressed air, thermal storage",
                "Justified conclusion"]),
      ]),

    Q("EST-22", "energy-storage", "3.3.4.1", "217-224",
      intro="A city has 30 000 electric vehicles, each with a 40 kWh battery. In a vehicle-to-grid (V2G) scheme, owners allow 25% of their battery capacity to be used to supply the grid.",
      parts=[
          P("Calculate the total energy the vehicles could supply to the grid. Give your answer in MWh.", 2, calc=True, unit="MWh",
            ms=["30 000 x 40 x 0.25 = 300 000 kWh", "= 300 MWh"]),
          P("Explain how V2G systems help with peak shaving.", 2,
            ms=["Vehicles are charged when demand is low (eg overnight) or when renewable output is high", "They supply electricity back to the grid during demand peaks, so less peak generating capacity is needed"]),
          P("Explain why thermal storage is used with Concentrating Solar Power stations.", 1,
            ms=["Heat stored in molten salt during the day can produce steam after sunset, so electricity is generated when the sun is not shining"]),
      ]),

    # ---------------- energy conservation 3.3.4.2 ----------------
    Q("ECON-21", "energy-conservation", "3.3.4.2.2", "225-235",
      parts=[
          P("Explain why a building with a low surface area to volume ratio uses less energy for heating.", 1,
            ms=["Less external surface through which heat can be lost for each unit volume heated"]),
          P("Evaluate the contribution that building design, construction materials and energy management technologies can make to reducing energy use in buildings.", 9, level=True,
            ms=["Building design: orientation and features for passive solar gain (large south-facing windows, conservatories); low surface area to volume ratio (terraces, flats); high thermal mass materials store heat and reduce temperature fluctuations",
                "Low embodied energy materials and construction: rammed earth, limecrete, straw bales, timber instead of concrete and steel; earth-sheltered buildings reduce heat loss and exposure",
                "Low thermal conductivity / transmittance: double / triple glazing, low-emissivity glass, vacuum / inert gas glazing; wall, floor and roof insulation",
                "Energy management: occupancy sensors, programmable / zoned heating controls, automatic / solar ventilation, heat exchangers to recover heat from outgoing air",
                "Low-energy appliances: LED / CFL lighting, energy-efficient white goods",
                "Evaluation: new buildings can incorporate all of these at low extra cost but existing buildings are hard to retrofit (orientation, solid walls); payback times; optimum insulation thickness; rebound effect / occupant behaviour; ventilation needed to avoid condensation",
                "Justified conclusion on the relative importance of the methods"]),
      ]),

    Q("ECON-22", "energy-conservation", "3.3.4.2.1, 3.3.4.2.3", "225-235",
      parts=[
          P("Which of the following converts kinetic energy into stored energy when a vehicle slows down? Tick <b>one</b> box.", 1,
            mcq=["Active Traffic Management", "Catalytic converter", "Regenerative braking / KERS", "Turbocharger"], ms=["Regenerative braking / KERS"]),
          P("Explain how each of the following reduces the energy used by vehicles.", 4, labels=["Improved aerodynamics", "Low vehicle mass"],
            ms=["Streamlined shape reduces air resistance / drag", "So less energy is needed to overcome drag, especially at high speed",
                "Less energy needed to accelerate the vehicle and less rolling resistance", "Lightweight materials such as aluminium / carbon fibre / plastics replace steel"]),
          P("Explain how Active Traffic Management ('smart motorways') reduces energy use.", 2,
            ms=["Variable speed limits / use of the hard shoulder smooth traffic flow and reduce congestion", "Fewer stop-start cycles and less idling, so less fuel used per km"]),
          P("Explain why a high-voltage grid is used to transmit electricity over long distances.", 2,
            ms=["For the same power, a higher voltage means a lower current", "Energy lost as heat in the cables depends on current, so losses are reduced"]),
          P("State <b>one</b> way ICT can be used to manage electricity infrastructure.", 1,
            ms=["Co-ordinating data on supply and demand to plan changes in generation / predict demand peaks / control smart meters and appliances"]),
      ]),
]
