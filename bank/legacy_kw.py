"""Keywords that tie a question from the old AQA Environmental Studies papers (2440) to a 7447 subtopic.

KW[slug] = [(regex, weight, label)]; tools/old_index.py scores each question against the subtopics its unit fed
(UNIT_TOPICS in bank/legacy_spec.py) and files it under the best one.  The label of the strongest hits makes the
short title shown on the site.
"""

KW = {
    # ---------- Paper 1: the physical environment ----------
    "atm-energy": [
        (r"solar radiation|insolation|incoming radiation", 3, "Solar radiation"),
        (r"albedo", 3, "Albedo"),
        (r"wavelength|electromagnetic spectrum", 2, "Wavelengths of radiation"),
        (r"composition of the atmosphere|atmospheric composition|layers of the atmosphere|stratosphere|thermosphere|mesosphere", 2, "Structure of the atmosphere"),
        (r"ultraviolet|\bUV\b", 1, "UV"),
        (r"infra-?red", 1, "Infrared"),
    ],
    "climate-change": [
        (r"climate change|global warming|global climate", 4, "Climate change"),
        (r"(enhanced )?greenhouse (effect|gas)", 3, "Greenhouse gases"),
        (r"sea[- ]level", 2, "Sea-level rise"),
        (r"thermohaline|ocean current|gulf stream|north atlantic drift", 3, "Ocean currents"),
        (r"permafrost|methane hydrate|clathrate", 3, "Permafrost and methane"),
        (r"ice (cap|sheet|core)|glacier|arctic sea ice", 2, "Ice cover"),
        (r"positive feedback", 1, "Feedback"),
        (r"carbon (capture|sequestration)|\bCCS\b", 2, "Carbon capture"),
        (r"Kyoto|IPCC|Paris Agreement|emissions trading|carbon trading", 3, "Climate agreements"),
        (r"\bmethane\b", 1, "Methane"),
    ],
    "ozone": [
        (r"ozone (layer|depletion|hole)|stratospheric ozone|depletion of (the )?ozone", 5, "Ozone depletion"),
        (r"\bCFCs?\b|chlorofluorocarbon|HCFC|halon|methyl bromide", 4, "CFCs"),
        (r"Montreal Protocol", 4, "Montreal Protocol"),
        (r"\bozone\b", 1, "Ozone"),
    ],
    "hydro-cycle": [
        (r"hydrological cycle|water cycle", 4, "Hydrological cycle"),
        (r"aquifer|groundwater|water table|borehole", 3, "Groundwater and aquifers"),
        (r"evapotranspiration|infiltration|surface run-?off|interception", 2, "Water flows"),
        (r"abstraction|over-?abstraction|Aral Sea|Ogallala", 3, "Water abstraction"),
        (r"drainage basin|catchment|river discharge|hydrograph", 2, "Drainage basins"),
        (r"water (supply|demand|shortage|scarcity|resources)", 2, "Water supply"),
    ],
    "hydro-management": [
        (r"water treatment|drinking water|potable", 3, "Water treatment"),
        (r"desalination|reverse osmosis", 4, "Desalination"),
        (r"water (conservation|meter|metering|saving)|grey ?water|rainwater harvesting|leaks?\b|leakage", 3, "Water conservation"),
        (r"reservoir|\bdams?\b|water transfer|inter-?basin", 2, "Reservoirs and transfers"),
        (r"aquifer recharge|artificial recharge|cloud seeding|iceberg", 3, "New water sources"),
    ],
    "minerals": [
        (r"mineral|\bores?\b|metal ore", 3, "Mineral resources"),
        (r"\bmines?\b|mining|quarr|open-?cast|open[- ]pit|strip mining", 3, "Mining"),
        (r"reserves?\b|resource base|cut-?off grade", 2, "Reserves and resources"),
        (r"igneous|sedimentary|metamorphic|hydrothermal|placer|magma|rock cycle", 3, "Geological processes"),
        (r"geophysical|geochemical|seismic survey|gravimetry|magnetometry|exploration", 3, "Mineral exploration"),
        (r"bioleaching|phytomining|spoil|tailings|restoration of (the )?(site|quarry|mine)", 3, "Mining impacts and restoration"),
        (r"aggregates?|gravel|limestone|china clay|copper|aluminium|bauxite|iron ore|gold", 1, "Materials"),
    ],
    "biogeochem": [
        (r"carbon cycle", 4, "Carbon cycle"),
        (r"nitrogen cycle|nitrogen fixation|nitrifying|nitrification|denitrif|ammonification|Rhizobium|root nodule", 4, "Nitrogen cycle"),
        (r"phosphorus cycle|phosphate rock", 4, "Phosphorus cycle"),
        (r"carbon (store|reservoir|sink)|nutrient cycl", 3, "Nutrient stores and cycling"),
    ],
    "soils": [
        (r"\bsoils?\b", 2, "Soils"),
        (r"soil erosion|erosion of (the )?soil|wind erosion|gully", 4, "Soil erosion"),
        (r"humus|crumb structure|soil (texture|structure|fertility|organisms|organic matter)|loam|clay particles|sand particles", 3, "Soil properties"),
        (r"salinisation|salinization|waterlogg|compaction|leaching", 3, "Soil degradation"),
        (r"terrac|contour ploughing|windbreak|shelter ?belt|strip cropping|cover crop|zero tillage|no-till", 3, "Soil conservation"),
    ],
    # ---------- Paper 1: energy ----------
    "energy-features": [
        (r"energy (resources?|demand|security|consumption|supply|use)", 3, "Energy resources and demand"),
        (r"primary energy|secondary energy|energy mix|energy sources", 3, "Energy sources"),
        (r"energy density|power output|capacity factor|load factor", 3, "Energy density and output"),
        (r"non-?renewable|depletable|finite", 2, "Non-renewable energy"),
    ],
    "fossil-nuclear": [
        (r"\bcoal\b|coal-?fired|lignite", 3, "Coal"),
        (r"crude oil|oil (field|reserves|production|exploration|well)|peak oil|oil shale|tar sands|oil sands|enhanced oil recovery", 4, "Oil"),
        (r"natural gas|shale gas|fracking|hydraulic fracturing|coal ?bed methane|gas hydrate", 4, "Gas"),
        (r"nuclear (power|fuel|reactor|fission|fusion|energy)|uranium|plutonium|thorium|fast breeder|fission|fusion", 4, "Nuclear power"),
        (r"fossil fuels?", 3, "Fossil fuels"),
        (r"underground coal gasification|clean coal|carbon capture", 3, "New fossil fuel technologies"),
    ],
    "renewables": [
        (r"renewable", 2, "Renewable energy"),
        (r"solar (power|panel|cell|energy|thermal)|photovoltaic|\bPV\b", 4, "Solar power"),
        (r"wind (turbine|power|farm|energy|speed)", 4, "Wind power"),
        (r"hydro-?electric|\bHEP\b", 4, "Hydroelectric power"),
        (r"tidal|tidal (barrage|stream)|wave (power|energy|device)|Pelamis", 4, "Tidal and wave power"),
        (r"geothermal", 4, "Geothermal power"),
        (r"biofuel|biomass|bioethanol|biodiesel|biogas|anaerobic digest|elephant grass|Miscanthus|short rotation coppice", 4, "Biofuels"),
    ],
    "energy-storage": [
        (r"energy storage|store (energy|electricity)|pumped storage|pumped-storage", 5, "Energy storage"),
        (r"batter(y|ies)|hydrogen|fuel cell|flywheel|compressed air", 3, "Batteries, hydrogen and fuel cells"),
        (r"peak demand|fluctuat|base[- ]?load|demand for electricity|variation in (supply|demand)|smart grid|national grid", 3, "Fluctuations in supply and demand"),
    ],
    "energy-conservation": [
        (r"energy conservation|conserve energy|energy (saving|efficiency|efficient)", 4, "Energy conservation"),
        (r"insulat|U-?value|double[- ]glaz|cavity wall|loft|draught", 4, "Insulation"),
        (r"combined heat and power|\bCHP\b|waste heat|district heating", 4, "Combined heat and power"),
        (r"hybrid (car|vehicle)|electric (car|vehicle)|fuel (economy|efficiency)|public transport|car shar|aerodynamic|vehicle", 3, "Transport"),
        (r"passive solar|heat pump|heat loss|low[- ]energy (light|bulb)|LED|thermal mass", 3, "Buildings"),
    ],
    # ---------- Paper 1: pollution ----------
    "pollutant-properties": [
        (r"persisten|bioaccumulat|biomagnif|bio-?concentrat", 4, "Persistence and bioaccumulation"),
        (r"\btoxicity|toxic\b|LD50|synergis", 3, "Toxicity"),
        (r"solubility|soluble|adsorb|adsorption|mobility|dispersal|dilution", 2, "Properties of pollutants"),
        (r"biodegrad|degradation", 2, "Degradability"),
    ],
    "pollution-control": [
        (r"pollution control|control (the )?pollution|reduce pollution", 4, "Pollution control"),
        (r"critical (group|path)|\bCPA\b|\bCGM\b", 5, "Critical path analysis"),
        (r"end-of-pipe|alternative process|best practicable|BATNEEC|clean-?up", 3, "Control methods"),
    ],
    "air-pollution": [
        (r"acid (rain|deposition|precipitation)", 5, "Acid rain"),
        (r"sulph?ur dioxide|sulfur dioxide|\bSO ?2\b|nitrogen oxides|\bNO ?x\b|nitrogen dioxide", 3, "SO2 and NOx"),
        (r"photochemical smog|\bsmog|tropospheric ozone|ground-?level ozone", 4, "Smogs"),
        (r"particulate|smoke|\bPM ?10\b|soot", 3, "Smoke and particulates"),
        (r"catalytic converter|flue[- ]gas|desulph|desulf|scrubber|electrostatic precipitator|lean burn|exhaust gas recirculation", 4, "Air pollution control"),
        (r"carbon monoxide|\bCO\b(?! ?2)|hydrocarbons|benzene|\bVOCs?\b", 3, "Vehicle emissions"),
        (r"lichen", 2, "Lichen indicators"),
        (r"air (pollution|quality)|atmospheric pollut", 3, "Air pollution"),
    ],
    "water-pollution": [
        (r"thermal pollution|cooling water|cooling tower|heated (effluent|water)", 5, "Thermal pollution"),
        (r"oil (spill|pollution|slick|tanker)|oiled|dispersant|\bbooms?\b|skimmer", 5, "Oil pollution"),
    ],
    "pesticides": [
        (r"pesticide|insecticide|herbicide|fungicide|molluscicide", 4, "Pesticides"),
        (r"\bDDT\b|organochlorine|organophosphate|neonicotinoid|carbamate|pyrethroid", 4, "Pesticide groups"),
        (r"biological (pest )?control|integrated pest|\bIPM\b|pest resistance|pheromone trap", 4, "Pest control"),
        (r"\bpests?\b", 2, "Pests"),
    ],
    "nutrient-pollution": [
        (r"eutrophication|algal bloom", 5, "Eutrophication"),
        (r"\bnitrates?\b|\bphosphates?\b", 2, "Nitrates and phosphates"),
        (r"sewage|biochemical oxygen demand|\bBOD\b|organic pollution", 4, "Sewage and BOD"),
        (r"acid mine drainage|ochre", 5, "Acid mine drainage"),
        (r"fertiliser (run-?off|pollution)|nitrate vulnerable zone|\bNVZ\b", 4, "Fertiliser run-off"),
        (r"dissolved oxygen|indicator species|invertebrate|biotic index", 2, "Water quality indicators"),
    ],
    "heavy-metals": [
        (r"heavy metal", 5, "Heavy metals"),
        (r"\blead (pollution|poisoning|in petrol|levels|concentration|pipes|shot|-?free)|tetra-?ethyl lead|unleaded|leaded petrol", 5, "Lead"),
        (r"mercury|methyl ?mercury|Minamata|cadmium|arsenic", 5, "Mercury and cadmium"),
    ],
    "solid-waste": [
        (r"landfill|leachate", 4, "Landfill"),
        (r"incinerat|energy from waste", 4, "Incineration"),
        (r"solid waste|domestic waste|household waste|municipal waste|refuse|rubbish|litter", 4, "Solid waste"),
        (r"recycl|re-?use|reuse|compost|waste hierarchy|packaging|plastic waste|e-?waste|\bWEEE\b|landfill tax", 3, "Recycling and the waste hierarchy"),
    ],
    "noise": [
        (r"noise", 5, "Noise"),
        (r"decibel|\bdB\b|\bdBA\b|sound (level|insulation)", 4, "Measuring noise"),
    ],
    "radiation": [
        (r"ionising radiation|ionizing radiation|radioactiv|radiation dose", 4, "Ionising radiation"),
        (r"radon|alpha|beta particles|gamma|becquerel|sievert|half-?life|isotope", 3, "Radioactive isotopes"),
        (r"Chernobyl|Fukushima|Sellafield|radioactive waste|nuclear waste", 3, "Radioactive waste and accidents"),
    ],
    # ---------- research methods (both papers) ----------
    "methodology": [
        (r"hypothes", 3, "Hypotheses"),
        (r"reliab|precision|precise|accura|valid|repeatab|reproducib", 2, "Reliable, valid data"),
        (r"random sampl|systematic sampl|stratified|sample size|pilot study|replicat|\bbias", 2, "Sampling design"),
        (r"control (variable|experiment|group)|controlled variable|independent variable|dependent variable", 2, "Variables and controls"),
        (r"ethical|health and safety|risk assessment", 1, "Ethics and safety"),
    ],
    "sampling": [
        (r"quadrat|transect|point frame|percentage cover", 4, "Quadrats and transects"),
        (r"pitfall|sweep net|kick sampl|beating tray|Tullgren|light trap|Longworth", 4, "Trapping animals"),
        (r"mark[- ]release[- ]recapture|Lincoln index|capture-?recapture", 5, "Mark-release-recapture"),
        (r"Secchi|light meter|anemometer|data logger|\bpH (meter|probe)|oxygen (meter|probe)|turbidity|flow meter|sound meter|soil (sample|core)", 3, "Measuring abiotic factors"),
        (r"\babundance|ACFOR|population (size|density|estimate)", 2, "Abundance"),
    ],
    "stats": [
        (r"standard deviation|Spearman|chi-?squared?|Mann[- ]Whitney|t-?test|statistical (test|analysis)|correlation coefficient|significan(t|ce)|degrees of freedom|critical value", 4, "Statistical tests"),
        (r"Simpson'?s|diversity index", 4, "Diversity index"),
        (r"\bmean\b|median|interquartile|range bars?|error bars?|percentage change|standard form", 1, "Data analysis"),
        (r"\bcalculate\b", 1, "Calculations"),
    ],
    # ---------- Paper 2: the living environment ----------
    "life-conditions": [
        (r"Gaia|conditions for life|habitable|Goldilocks|liquid water", 4, "Conditions for life"),
        (r"(early|primitive|evolution of the) atmosphere|cyanobacteria|banded iron|magnetic field|Earth'?s (orbit|axis|tilt)", 4, "How Earth became habitable"),
    ],
    "biodiversity-value": [
        (r"ecosystem services?|natural capital", 4, "Ecosystem services"),
        (r"value of biodiversity|importance of biodiversity|why .* conserv|bioprospect|gene pool|genetic (resources|diversity)|wild relatives", 3, "Value of biodiversity"),
        (r"medicin|pharmaceutic|drugs?\b", 2, "Medicines"),
        (r"pollinat|ecotourism|aesthetic|recreation", 2, "Services and uses"),
    ],
    "human-impacts": [
        (r"habitat (loss|destruction|fragmentation|change)|fragmentation", 4, "Habitat loss"),
        (r"over-?exploit|over-?hunt|poach|bushmeat|ivory|wildlife trade|trade in (wild|endangered)", 4, "Over-exploitation"),
        (r"invasive|alien species|introduced species|non-?native|grey squirrel|Japanese knotweed|mink|cane toad|Himalayan balsam", 4, "Invasive species"),
        (r"extinct|endangered|threatened species|decline in (numbers|population)", 2, "Threats to species"),
    ],
    "conservation-priorities": [
        (r"\bCITES\b|\bIUCN\b|Red (List|Data)|\bSSSI\b|Ramsar|Natura 2000|\bSACs?\b|\bSPAs?\b|\bNNRs?\b|\bAONB\b|National Park|nature reserve|protected area|Marine Conservation Zone", 4, "Protected areas and conventions"),
        (r"legislation|Habitats Directive|Birds Directive|Wildlife and Countryside Act|Biodiversity Action Plan|\bBAP\b|Convention on Biological Diversity|whaling commission|\bIWC\b", 4, "Legislation and protocols"),
        (r"conservation (priorit|organisation|status)|flagship|keystone|umbrella species|endemic|hotspot", 3, "Conservation priorities"),
    ],
    "cbr-habitat": [
        (r"captive breeding|zoos?\b|seed bank|gene bank|frozen zoo|sperm bank|artificial insemination|stud ?book", 5, "Captive breeding and seed banks"),
        (r"reintroduc|translocat|release (into|back)", 4, "Reintroduction"),
        (r"habitat (creation|management|restoration)|coppic|scrub clearance|rotational (grazing|cutting|burning)|pond creation|wildlife corridor|managed retreat|grazing (by|regime)", 4, "Habitat management"),
        (r"hedgerow", 2, "Hedgerows"),
    ],
    "habitats": [
        (r"tropical rain-?forest|rain-?forest", 3, "Tropical rainforests"),
        (r"coral reef|\bcorals?\b|coral bleaching", 4, "Coral reefs"),
        (r"mangrove", 4, "Mangroves"),
        (r"Antarctic|Antarctica|krill|Southern Ocean|whal", 4, "Antarctica"),
        (r"\bislands?\b|Galapagos|Madagascar|Hawaii", 3, "Islands"),
        (r"deciduous woodland|ancient woodland|\bwoodland", 3, "Woodlands"),
        (r"wetland|heathland|peat ?bog|chalk grassland|moorland|salt ?marsh|estuar|hay meadow", 3, "UK habitats"),
    ],
    "eco-monitoring": [
        (r"monitor", 3, "Monitoring"),
        (r"satellite|remote sensing|radio[- ]?(tracking|collar|tag)|\bGPS\b|camera trap|drone|acoustic monitoring", 4, "New monitoring technologies"),
        (r"DNA (analysis|barcoding|profiling|fingerprint)|environmental DNA|\beDNA\b", 4, "DNA analysis"),
        (r"baseline (survey|data)|environmental impact assessment|\bEIA\b|citizen science|volunteer", 3, "Surveys and EIAs"),
    ],
    "life-processes": [
        (r"succession|pioneer|climax|seral|sere\b|colonis", 4, "Succession"),
        (r"adaptation|adapted|\bniche\b|tolerance|limiting factor|biome", 3, "Adaptation and niches"),
        (r"predator|\bprey\b|competition|carrying capacity|density[- ]dependent|population (growth|control|cycles?)|r-?selected|K-?selected|r-? and K", 3, "Population control"),
        (r"food (web|chain)|trophic|producers?|consumers?|decomposer|detritivore|ecological pyramid|pyramid of", 3, "Food webs and trophic levels"),
        (r"ecosystem|community|habitat|species diversity|biodiversity", 1, "Ecological terms"),
    ],
    # ---------- Paper 2: biological resources ----------
    "agroecosystems": [
        (r"agro-?ecosystem|crop|yield|harvest", 2, "Crops and yields"),
        (r"irrigation|fertilis|fertiliz|\bNPK\b|manure", 3, "Irrigation and fertilisers"),
        (r"\bweeds?\b|monoculture|glasshouse|greenhouse (crops|tomato|grow)|polytunnel|hydroponic|growing season|photosynthetic efficiency", 3, "Controlling the growing conditions"),
        (r"livestock|cattle|sheep|grazing|pasture|dairy|poultry", 2, "Livestock"),
        (r"agricultur|farm(ing|er|s)?\b", 2, "Agriculture"),
    ],
    "food-species": [
        (r"selective breeding|genetic(ally)? (modif|engineer)|\bGMO?s?\b|transgenic|cloning|cloned|hybrid (crops?|varieties|vigour)|high[- ]yield(ing)? variet|Green Revolution", 5, "Selective breeding and GM"),
        (r"growth hormone|antibiotic|battery (hens|cages)|factory farm|intensive (livestock|rearing|meat)|zero[- ]grazing|feed conversion|food conversion", 4, "Intensive livestock"),
        (r"energy (input|output|ratio|efficiency).*(farm|crop|food|agricult)|agricultural energetics|fossil fuel (input|energy).*(farm|agricult)|vegetarian|meat (production|consumption)|trophic level.*food", 4, "Agricultural energetics"),
    ],
    "agri-impacts": [
        (r"sustainable (agriculture|farming|food)|organic (farming|farm|produce|food)|permaculture|agroforestry|intercrop|crop rotation|integrated crop|conservation agriculture", 5, "Sustainable agriculture"),
        (r"subsid|Common Agricultural Policy|\bCAP\b|set-?aside|agri-?environment|Environmental Stewardship|Countryside Stewardship|food security|food miles|land (reform|ownership|tenure)|fair ?trade", 4, "Social and political factors"),
        (r"hedgerow removal|removal of hedgerows|drainage of (wetlands|land)|loss of (habitats?|wildlife) .*farm|impacts? of (agriculture|farming)", 4, "Impacts of agriculture"),
    ],
    "fishing": [
        (r"\bfish(ing|eries|ery|ermen|ed|ing fleet| stocks?)\b|\bfish\b", 3, "Fishing"),
        (r"trawl|purse seine|drift ?net|long-?line|gill ?net|mesh size|bycatch|by-catch|discards|fishing quota|\bquotas?\b|no-?take|marine protected|marine reserve|exclusive economic zone|\bEEZ\b|\bTAC\b|total allowable catch", 4, "Fishing methods and controls"),
        (r"maximum sustainable yield|\bMSY\b|over-?fish|cod|herring|anchov|tuna|stock collapse|recruitment", 4, "Overfishing and MSY"),
        (r"marine productivity|plankton|upwelling|continental shelf|ocean productivity", 4, "Marine productivity"),
    ],
    "aquaculture": [
        (r"aquaculture|fish farm|salmon farm|shrimp farm|prawn farm|mariculture|fish cages?|sea lice", 6, "Aquaculture"),
    ],
    "forests": [
        (r"deforest|clear-?fell|logging|selective logging|slash and burn|shifting cultivation", 5, "Deforestation"),
        (r"\bforests?\b|forestry|timber|\btrees?\b|canopy", 2, "Forests"),
        (r"plantation|afforest|reforest|silvicultur|\bFSC\b|Forest Stewardship|REDD|sustainable forestry|coppice", 4, "Forest management"),
    ],
    # ---------- Paper 2: sustainability ----------
    "dynamic-equilibria": [
        (r"dynamic equilibri|negative feedback|positive feedback|tipping point|regime shift|resilien|steady state|homeostasis", 5, "Feedback and tipping points"),
    ],
    "natural-systems": [
        (r"closed (loop|system|cycle)|open system|linear (economy|system|flow)|natural (systems|ecosystems) .*(human|sustainab)|material (cycl|flow)|energy flow", 4, "Natural and human systems"),
        (r"sustainab", 1, "Sustainability"),
    ],
    "circular-economy": [
        (r"circular economy|cradle to (cradle|grave)|life[- ]cycle (assessment|analysis)|product design|sharing economy|product as a service", 6, "Circular economy"),
        (r"ecological footprint|biocapacity|global hectare|carbon footprint|ecological (debt|overshoot)|Earth Overshoot", 6, "Ecological footprints"),
        (r"sustainable development|Brundtland|cost-?benefit|environmental economics|polluter pays|natural capital", 3, "Sustainable development"),
    ],
}
