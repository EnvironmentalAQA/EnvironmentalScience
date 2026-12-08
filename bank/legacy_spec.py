"""Old-specification papers that still test the current 7447 content.

AQA's legacy A level Environmental Studies (2440, examined to 2017) had four units: ENVS1 The Living Environment,
ENVS2 The Physical Environment, ENVS3 Energy Resources and Environmental Pollution and ENVS4 Biological Resources
and Sustainability.  AQA has taken the papers off its site, so they come from the Internet Archive's copies of AQA's
own filestore.  tools/fetch_legacy.py downloads them, tools/legacy.py splits them into questions and
tools/old_index.py files each question under the 7447 subtopic its keywords (bank/legacy_kw.py) fit best, within the
families its unit fed (UNIT_TOPICS).  Content 7447 dropped (human population dynamics) is left out by OFFSPEC.
"""
BOARD = "AQA"
SPEC = "7447"
OLD_SPEC = "AQA Environmental Studies 2440 (to 2017)"
LAYOUT = "aqa"
# Internet Archive copies of AQA's filestore (the papers whose question paper and mark scheme were both archived)
SOURCES = [
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-W-MS-JUN10.PDF', 'ENVS1', 'MS', 'JUN10'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-W-QP-JUN10.PDF', 'ENVS1', 'QP', 'JUN10'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-W-MS-JAN11.PDF', 'ENVS1', 'MS', 'JAN11'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-W-QP-JAN11.PDF', 'ENVS1', 'QP', 'JAN11'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-W-MS-JUN11.PDF', 'ENVS1', 'MS', 'JUN11'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-W-QP-JUN11.PDF', 'ENVS1', 'QP', 'JUN11'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-W-MS-JAN12.PDF', 'ENVS1', 'MS', 'JAN12'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-QP-JAN12.PDF', 'ENVS1', 'QP', 'JAN12'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-W-MS-JUN12.PDF', 'ENVS1', 'MS', 'JUN12'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-QP-JUN12.PDF', 'ENVS1', 'QP', 'JUN12'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-W-MS-JAN13.PDF', 'ENVS1', 'MS', 'JAN13'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-QP-JAN13_CR.PDF', 'ENVS1', 'QP', 'JAN13'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-W-MS-JUN13.PDF', 'ENVS1', 'MS', 'JUN13'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-QP-JUN13.PDF', 'ENVS1', 'QP', 'JUN13'),
    ("url", 'https://web.archive.org/web/2018id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-W-MS-JUN14.PDF', 'ENVS1', 'MS', 'JUN14'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-QP-JUN14.PDF', 'ENVS1', 'QP', 'JUN14'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-W-MS-JUN15.PDF', 'ENVS1', 'MS', 'JUN15'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS1-QP-JUN15.PDF', 'ENVS1', 'QP', 'JUN15'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS2-W-MS-JAN10.PDF', 'ENVS2', 'MS', 'JAN10'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS2-W-QP-JAN10.PDF', 'ENVS2', 'QP', 'JAN10'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS2-W-MS-JUN10.PDF', 'ENVS2', 'MS', 'JUN10'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS2-W-QP-JUN10.PDF', 'ENVS2', 'QP', 'JUN10'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS2-W-MS-JAN12.PDF', 'ENVS2', 'MS', 'JAN12'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS2-QP-JAN12.PDF', 'ENVS2', 'QP', 'JAN12'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS2-W-MS-JUN14.PDF', 'ENVS2', 'MS', 'JUN14'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS2-QP-JUN14.PDF', 'ENVS2', 'QP', 'JUN14'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS3-W-MS-JUN10.PDF', 'ENVS3', 'MS', 'JUN10'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS3-W-QP-JUN10.PDF', 'ENVS3', 'QP', 'JUN10'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS3-W-MS-JUN11.PDF', 'ENVS3', 'MS', 'JUN11'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS3-W-QP-JUN11.PDF', 'ENVS3', 'QP', 'JUN11'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS3-W-MS-JUN12.PDF', 'ENVS3', 'MS', 'JUN12'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS3-QP-JUN12.PDF', 'ENVS3', 'QP', 'JUN12'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS3-W-MS-JUN13.PDF', 'ENVS3', 'MS', 'JUN13'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS3-QP-JUN13.PDF', 'ENVS3', 'QP', 'JUN13'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS3-W-MS-JUN14.PDF', 'ENVS3', 'MS', 'JUN14'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS3-QP-JUN14.PDF', 'ENVS3', 'QP', 'JUN14'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS3-W-MS-JUN15.PDF', 'ENVS3', 'MS', 'JUN15'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS3-QP-JUN15.PDF', 'ENVS3', 'QP', 'JUN15'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS4-W-MS-JUN10.PDF', 'ENVS4', 'MS', 'JUN10'),
    ("url", 'https://web.archive.org/web/2014id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS4-W-QP-JUN10.PDF', 'ENVS4', 'QP', 'JUN10'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS4-W-MS-JUN11.PDF', 'ENVS4', 'MS', 'JUN11'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS4-W-QP-JUN11.PDF', 'ENVS4', 'QP', 'JUN11'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS4-W-MS-JUN12.PDF', 'ENVS4', 'MS', 'JUN12'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS4-QP-JUN12.PDF', 'ENVS4', 'QP', 'JUN12'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS4-W-MS-JUN13.PDF', 'ENVS4', 'MS', 'JUN13'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS4-QP-JUN13.PDF', 'ENVS4', 'QP', 'JUN13'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS4-W-MS-JUN14.PDF', 'ENVS4', 'MS', 'JUN14'),
    ("url", 'https://web.archive.org/web/2016id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS4-QP-JUN14.PDF', 'ENVS4', 'QP', 'JUN14'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS4-W-MS-JUN15.PDF', 'ENVS4', 'MS', 'JUN15'),
    ("url", 'https://web.archive.org/web/2017id_/http://filestore.aqa.org.uk/subjects/AQA-ENVS4-QP-JUN15.PDF', 'ENVS4', 'QP', 'JUN15'),
]

UNITS = {"ENVS1": "The Living Environment", "ENVS2": "The Physical Environment",
         "ENVS3": "Energy Resources and Environmental Pollution", "ENVS4": "Biological Resources and Sustainability"}
EXPECT_TOTAL = {}     # ENVS1 and ENVS2 are 70 marks, ENVS3 and ENVS4 90 (checked after the split)
RESEARCH = ["methodology", "sampling", "stats"]
PHYSICAL = ["atm-energy", "climate-change", "ozone", "hydro-", "minerals", "biogeochem", "soils"]
ENERGY = ["energy-", "fossil-nuclear", "renewables"]
POLLUTION = ["pollutant-properties", "pollution-control", "air-pollution", "water-pollution", "pesticides", "nutrient-pollution",
             "heavy-metals", "solid-waste", "noise", "radiation"]
LIVING = ["life-", "biodiversity-value", "human-impacts", "conservation-priorities", "cbr-habitat", "habitats", "eco-monitoring"]
BIORES = ["agroecosystems", "food-species", "agri-impacts", "fishing", "aquaculture", "forests"]
SUSTAIN = ["dynamic-equilibria", "natural-systems", "circular-economy"]
UNIT_TOPICS = {
    "ENVS1": LIVING + RESEARCH + ["biogeochem"],
    "ENVS2": PHYSICAL + RESEARCH,
    "ENVS3": ENERGY + POLLUTION + ["climate-change", "ozone", "atm-energy"] + RESEARCH,
    "ENVS4": BIORES + SUSTAIN + RESEARCH + ["soils", "pesticides", "nutrient-pollution"],
}
OFFSPEC = [
    # human population dynamics (demographic transition, population structure) is not in 7447
    r"demographic transition|population pyramid|age[- ]sex (structure|pyramid)|dependency ratio|total fertility rate|crude (birth|death) rate|"
    r"birth rates?|death rates?|one[- ]child|family planning|human population (growth|structure|size)|life expectancy|infant mortality",
]
DROP_Q = {}           # {unit: [question numbers]}
FORCE = {             # {question id: subtopic}: short questions the keywords cannot place, and the essay titles
    "L-ENVS1-JAN11-02": "cbr-habitat", "L-ENVS1-JAN11-04": "solid-waste", "L-ENVS1-JUN11-04": "human-impacts",
    "L-ENVS1-JAN12-02": "human-impacts", "L-ENVS1-JAN12-04": "life-conditions", "L-ENVS1-JUN12-02": "human-impacts",
    "L-ENVS1-JUN12-04": "conservation-priorities", "L-ENVS1-JUN12-05": "soils", "L-ENVS1-JUN13-01": "life-conditions",
    "L-ENVS1-JUN13-03": "conservation-priorities", "L-ENVS1-JUN14-02": "life-conditions", "L-ENVS1-JUN14-04": "cbr-habitat",
    "L-ENVS1-JUN14-05": "life-processes", "L-ENVS2-JAN10-03": "hydro-management", "L-ENVS2-JAN10-08": "biogeochem",
    "L-ENVS2-JUN10-04": "atm-energy", "L-ENVS3-JUN11-06": "energy-conservation",
    # checked by eye: the keywords picked the wrong subtopic
    "L-ENVS1-JUN10-02": "life-processes", "L-ENVS1-JUN10-03": "life-conditions", "L-ENVS1-JAN12-01": "life-processes",
    "L-ENVS1-JUN12-06": "human-impacts", "L-ENVS1-JAN13-06": "conservation-priorities", "L-ENVS2-JUN14-01": "atm-energy",
    "L-ENVS2-JAN12-08": "sampling", "L-ENVS3-JUN10-02": "air-pollution", "L-ENVS3-JUN13-05": "nutrient-pollution",
    "L-ENVS4-JUN11-05": "food-species", "L-ENVS4-JUN14-04": "soils", "L-ENVS4-JUN14-05": "aquaculture",
    # ENVS3 essays (one of three, 20 marks)
    "L-ENVS3-JUN10-08a": "energy-conservation", "L-ENVS3-JUN10-08b": "solid-waste", "L-ENVS3-JUN10-08c": "pollutant-properties",
    "L-ENVS3-JUN11-08a": "nutrient-pollution", "L-ENVS3-JUN11-08b": "pollutant-properties", "L-ENVS3-JUN11-08c": "renewables",
    "L-ENVS3-JUN12-08a": "energy-features", "L-ENVS3-JUN12-08b": "pollution-control", "L-ENVS3-JUN12-08c": "pollution-control",
    "L-ENVS3-JUN13-08a": "fossil-nuclear", "L-ENVS3-JUN13-08b": "fossil-nuclear", "L-ENVS3-JUN13-08c": "energy-features",
    "L-ENVS3-JUN14-08a": "solid-waste", "L-ENVS3-JUN14-08b": "energy-conservation", "L-ENVS3-JUN14-08c": "energy-conservation",
    "L-ENVS3-JUN15-08a": "renewables", "L-ENVS3-JUN15-08b": "energy-features", "L-ENVS3-JUN15-08c": "solid-waste",
    # ENVS4 essays
    "L-ENVS4-JUN10-07a": "agroecosystems", "L-ENVS4-JUN10-07b": "soils", "L-ENVS4-JUN10-07c": "aquaculture",
    "L-ENVS4-JUN11-07a": "agri-impacts", "L-ENVS4-JUN11-07b": "forests", "L-ENVS4-JUN11-07c": "food-species",
    "L-ENVS4-JUN12-07a": "energy-conservation", "L-ENVS4-JUN12-07b": "aquaculture", "L-ENVS4-JUN12-07c": "circular-economy",
    "L-ENVS4-JUN13-07a": "forests", "L-ENVS4-JUN13-07b": "fishing", "L-ENVS4-JUN13-07c": "circular-economy",
    "L-ENVS4-JUN14-07a": "circular-economy", "L-ENVS4-JUN14-07b": "agri-impacts", "L-ENVS4-JUN14-07c": "forests",
    "L-ENVS4-JUN15-07a": "energy-conservation", "L-ENVS4-JUN15-07b": "agroecosystems", "L-ENVS4-JUN15-07c": "food-species",
}
TITLES = {}           # {question id: title} where the keyword labels make a poor title
MIN_SCORE = 4
ESSAY_MARKS = 20      # the last ENVS3/ENVS4 question: one essay from a choice of three, 20 marks each
