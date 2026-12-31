"""Extra questions: research methods (3.7), examined in both papers.  One new 9-mark levels question per
subtopic plus a second question of a different type.  Content kept to the AQA 7447 specification wording."""
from gen.model import Q, P, Table, Chart

QUESTIONS = [
    # ---------------- scientific methodologies 3.7.1 ----------------
    Q("RM-41", "methodology", "3.7.1", "390-393",
      intro="A student wants to find out whether trampling by walkers reduces plant species diversity on a grassland beside a footpath.",
      parts=[
          P("Write a null hypothesis for this investigation.", 1,
            ms=["There is no difference in plant species diversity between trampled and untrampled grassland / no correlation between distance from the path and diversity"]),
          P("Evaluate how the student could design the investigation so that the data collected are representative and allow valid conclusions to be drawn.", 9, level=True,
            ms=["Sample location: belt or interrupted transects at right angles to the path (environmental gradient) with quadrats at regular intervals (systematic), or random sampling within trampled and untrampled zones using random number coordinates to avoid bias",
                "Several transects / replicate areas so results are not due to one unusual site",
                "Sample size: quadrat size chosen from a preliminary study (species-area curve) to suit plant size / homogeneity of the vegetation",
                "Number of samples: depends on data variability - preliminary study / running mean to find when the mean stabilises; enough to test statistical significance",
                "Sample timing: all samples taken at the same time of year / within a short period because plant cover changes seasonally; consider when trampling is heaviest",
                "Standardisation: same quadrat size, same method of estimating cover / counting species (eg percentage cover or point quadrat), same observer, same identification key; abiotic factors (soil compaction / bulk density, slope, aspect, drainage) measured or controlled",
                "Analysis: Simpson's Index of Biodiversity for each sample; Mann-Whitney U test to compare trampled and untrampled, or Spearman's rank to test correlation with distance from path; compare with critical values at p = 0.05",
                "Evaluation: field studies cannot control all variables so correlation does not prove causation; minimise own trampling impact; justified judgement on the best design"]),
      ]),

    Q("RM-42", "methodology", "3.7.1", "390-393",
      parts=[
          P("Which type of sampling is most suitable for investigating how vegetation changes from a salt marsh to sand dunes? Tick <b>one</b> box.", 1,
            mcq=["Random sampling within one zone", "Sampling only where plants look most typical", "Systematic sampling along a transect", "A single large quadrat in the middle of the area"], ms=["Systematic sampling along a transect"]),
          P("Explain the difference between a continuous transect and an interrupted transect.", 2,
            ms=["Continuous: every point / quadrat along the whole line is sampled", "Interrupted: samples taken at regular intervals along the line - quicker, used when the gradient is long and changes gradually"]),
          P("Explain why the number of samples needed depends on the variability of the data.", 2,
            ms=["The more variable the data, the more samples are needed for the mean to be representative", "And to give enough data to test whether differences are statistically significant"]),
      ]),

    # ---------------- sampling techniques & abiotic factors 3.7.2.1-3.7.2.2 ----------------
    Q("RM-43", "sampling", "3.7.2.1-3.7.2.2", "394-419",
      parts=[
          P("Explain why aquatic invertebrates are used as biotic indicators of organic pollution.", 1,
            ms=["Different taxa have different tolerances of low dissolved oxygen, so the community present reflects the pollution over a period of time"]),
          P("A sewage works discharges effluent into a stream. Evaluate the techniques that could be used to investigate the effect of the discharge on the stream.", 9, level=True,
            ms=["Sites upstream (control) and at increasing distances downstream of the outfall; several samples at each; similar depth, flow velocity and substrate at every site",
                "Kick sampling: disturb the stream bed for a set time / area upstream of a net; quick and samples many habitats, but not quantitative - depends on operator effort and flow",
                "Surber sampler: frame of known area on the stream bed so the number per m2 can be calculated; more quantitative, but only for shallow riffles with stony beds",
                "Colonisation media (eg baskets of stones left on the bed): standardised substrate so sites can be compared, but take weeks and only sample colonising species",
                "Identification and biotic index (eg BMWP / ASPT or simple presence of indicator species: stonefly / mayfly nymphs absent, sludgeworms / bloodworms / rat-tailed maggots present in polluted water)",
                "Abiotic measurements: dissolved oxygen (meter calibrated), temperature, water pH, turbidity (Secchi disc / turbidity meter), ion concentrations (eg nitrate) with test kits / colorimeter; flow velocity",
                "Sample timing: repeat over seasons and weather; invertebrates integrate conditions over time whereas abiotic readings show only the moment of sampling",
                "Evaluation: combine biotic and abiotic data; statistical test (eg Mann-Whitney U upstream vs downstream); limitations - natural variation in substrate / flow, identification errors, return organisms and minimise disturbance; justified conclusion"]),
      ]),

    Q("RM-44", "sampling", "3.7.2.1", "394-419",
      intro="A student used pitfall traps to estimate the population of a ground beetle in a field. On the first night 40 beetles were caught, marked with a small dot of non-toxic paint and released. On the second night 50 beetles were caught, of which 8 were marked. The student also counted plants in a quadrat survey of the same field (Table 1).",
      figures=[Table(["Species", "Number of individuals, n"], [["Ribwort plantain", "10"], ["Yarrow", "6"], ["Self-heal", "3"], ["Bird's-foot trefoil", "1"]])],
      parts=[
          P("Use the Lincoln Index to estimate the population of the beetle.", 2, calc=True, unit="beetles",
            ms=["(40 x 50) / 8", "= 250"]),
          P("Give <b>two</b> assumptions of the Lincoln Index and explain how each could be untrue for the beetles.", 4, items=2,
            ms=["Marked individuals mix randomly with the population - beetles may not move far in one night", "Marks are not lost and do not affect survival - paint could wear off or make beetles more visible to predators",
                "No births, deaths, immigration or emigration between samples - the field is open so beetles move in / out", "Marked beetles are as likely to be recaptured as unmarked ones - trapped beetles may avoid / be attracted to traps"]),
          P("Use Table 1 to calculate Simpson's Index of Biodiversity, D, using the formula D = 1 - (&Sigma;n(n - 1) / N(N - 1)).", 3, calc=True,
            ms=["&Sigma;n(n - 1) = 90 + 30 + 6 + 0 = 126", "N(N - 1) = 20 x 19 = 380", "D = 1 - 126 / 380 = 0.67"]),
          P("The student also measured the water content of the soil. Explain why a soil sample should be dried at about 105 &deg;C rather than heated more strongly.", 1,
            ms=["Higher temperatures would burn off organic matter, so the mass loss would overestimate the water content"]),
      ]),

    # ---------------- specialist techniques & statistics 3.7.2.3 ----------------
    Q("RM-45", "stats", "3.7.2.3", "402-407, 420-423",
      parts=[
          P("Give <b>one</b> piece of information that can be obtained from otter droppings (spraints).", 1,
            ms=["Any one from: diet (fish bones / scales); presence of otters; territory marking; individual / gender identification from DNA"]),
          P("Otters are elusive, mainly nocturnal and live along rivers. Evaluate the specialist techniques that could be used to study the distribution and population of otters in a river catchment.", 9, level=True,
            ms=["Indirect evidence: spraints, tracks / footprints, holts (burrows / nests), feeding remains; shows presence without seeing the animal; cheap and non-invasive, but cannot give numbers reliably and can be confused with mink",
                "DNA from spraints / hair, and eDNA in water samples: identify individuals and gender, so population size and relatedness can be estimated; databases of DNA; costly laboratory analysis, samples degrade",
                "Motion-sensitive / infrared cameras at holts or crossing points: record activity at night with little disturbance; image databases of physical features (eg throat patches) may identify individuals; limited field of view, theft / damage, many images to check (image recognition software helps)",
                "Radio / GPS tracking and marking (tags, collars): range, movements, territories and survival; but requires capture, possible harm / stress, battery life, weight; collars unsuitable for otters' body shape - implants used",
                "Satellite data: habitat mapping (riparian vegetation, land use, water availability) to relate distribution to habitat",
                "Evaluation: combination of methods; ethical issues of capture; cost and effort; standardised surveys repeated over time; statistical analysis to test for differences / correlations",
                "Justified conclusion on the most suitable combination"]),
      ]),

    Q("RM-46", "stats", "3.7.2.3", "420-423",
      intro="A student counted the number of invertebrate taxa at eight sites at increasing distances downstream of a sewage outfall.",
      figures=[Table(["Distance downstream / m", "50", "100", "150", "200", "250", "300", "350", "400"], [["Number of taxa", "3", "5", "4", "8", "9", "7", "12", "13"]])],
      parts=[
          P("Name the statistical test that should be used to find out if there is a significant correlation between distance downstream and number of taxa.", 1,
            ms=["Spearman's rank correlation coefficient"]),
          P("Calculate the Spearman's rank correlation coefficient, r<sub>s</sub>, using r<sub>s</sub> = 1 - (6&Sigma;d<sup>2</sup>) / (n(n<sup>2</sup> - 1)).", 3, calc=True,
            ms=["Ranks of taxa: 1, 3, 2, 5, 6, 4, 7, 8; d = 0, -1, 1, -1, -1, 2, 0, 0", "&Sigma;d^2 = 8", "r_s = 1 - (6 x 8) / (8 x 63) = 0.90 (accept 0.905)"]),
          P("The critical value of r<sub>s</sub> for 8 pairs of data at p = 0.05 is 0.738. State what the student should conclude. Give a reason.", 2,
            ms=["Calculated value (0.905) is greater than the critical value", "So reject the null hypothesis: there is a significant positive correlation between distance downstream and number of taxa (less than 5% probability it is due to chance)"]),
          P("Explain why the result does not prove that the sewage effluent caused the low number of taxa near the outfall.", 2,
            ms=["Correlation does not show causation", "Other factors that change downstream (substrate, flow velocity, depth, other inputs) could also affect the number of taxa; only one sampling occasion"]),
          P("Explain why the student should sample on several occasions rather than once.", 2,
            ms=["Effluent discharge and river flow vary (eg with rainfall / time of day)", "Repeat sampling allows a mean / shows whether the pattern is consistent, increasing reliability"]),
      ]),
]
