"""Going deeper: the mechanisms behind the research methods notes (spec 3.7)."""

DEEPER = {
# =====================================================================
"methodology": [
    ("Validity, reliability, accuracy and precision - four different things",
     "<p>These four are routinely swapped, and the swap is penalised, so it is worth fixing the distinction with "
     "examples.</p>"
     "<ul><li><b>Validity</b> is whether the method measures what the question actually asks about. Counting lichens to "
     "estimate sulfur dioxide is valid; counting them to estimate nitrogen dioxide is not, however carefully it is "
     "done.</li>"
     "<li><b>Reliability</b> is whether repeating the method gives the same answer. It is improved by repeats, by "
     "standardising the procedure and by having the same person make subjective judgements.</li>"
     "<li><b>Accuracy</b> is closeness to the true value, and it depends on calibration and on the method, not on the "
     "number of repeats. A meter with a zero error gives the same wrong answer every time - perfectly reliable and "
     "completely inaccurate.</li>"
     "<li><b>Precision</b> is the fineness and consistency of the readings: a balance reading to 0.001&nbsp;g is more "
     "precise than one reading to 0.1&nbsp;g, whether or not either is accurate.</li></ul>"
     "<p class=\"step\">So 'repeat the readings to make them more accurate' is wrong; repeats improve reliability and let "
     "you spot anomalies. To improve accuracy you calibrate the instrument or change the method.</p>"),
    ("Why ethics and safety are part of the method, not an add-on",
     "<p>An investigation that damages what it studies produces data about a disturbed system, so ethics and validity "
     "overlap more than they appear to.</p>"
     "<p>Trapping, marking and handling animals changes their behaviour and can reduce survival, which is both a welfare "
     "issue and a source of error - the Lincoln index assumes the mark has no effect, so a harmful mark breaks the "
     "estimate as well as the ethics. Trampling a quadrat site changes the vegetation you came to measure. Removing "
     "specimens reduces the population you are estimating.</p>"
     "<p class=\"step\">The practical rules follow from this: use the least invasive technique that will answer the "
     "question, check traps often enough that animals are not left distressed, return organisms to where they were found, "
     "work from paths or boards where trampling matters, and get permission for protected species and sites. Remote "
     "sensing, camera traps and acoustic monitoring are valued precisely because they collect data without the "
     "disturbance.</p>"),
],
# =====================================================================
"sampling": [
    ("Why sampling positions must come from random numbers",
     "<p>A sample is only useful if it represents the whole area, and the threat to that is <b>bias</b> - a systematic "
     "tendency to pick some kinds of place more often than others.</p>"
     "<p>Choosing 'at random' by eye is strongly biased without the person noticing: people are drawn to flowery patches, "
     "to open ground that is easy to walk on, and away from nettles, mud and steep slopes. Throwing a quadrat is worse, "
     "because the throw depends on where the thrower is standing and what looks like a clear landing spot.</p>"
     "<p>Generating coordinates from random numbers on a grid removes the chooser from the decision, so every point in the "
     "area has an equal chance of being sampled. Only then can the sample mean be treated as an estimate of the whole area, "
     "and only then is a comparison between two sites a comparison of the sites rather than of how they were walked.</p>"
     "<p class=\"step\">Random is not always right, though. Use <b>systematic</b> sampling along a transect when you want "
     "to show how a community changes with distance, and <b>stratified</b> sampling when the area contains distinct zones, "
     "sampling each in proportion to its size so a small but distinct zone is not missed by chance.</p>"),
    ("What a diversity index adds that a species count does not",
     "<p>Species richness is simply how many species are present, and on its own it can be misleading. Two woodlands with "
     "ten species each look identical by richness - but if one has the ten in roughly equal numbers and the other is 95% "
     "one dominant species with nine rarities, they are very different communities.</p>"
     "<p>Simpson's index uses both the number of species and the <b>abundance of each</b>, so it measures evenness as well "
     "as richness. A higher value means a more diverse community in that fuller sense.</p>"
     "<p>Why it matters ecologically: a diverse, even community is more <b>resistant to change</b>, because no single "
     "species is load-bearing. If one species is lost from a community where each is a small part of the whole, something "
     "else is likely to fill its role; if the dominant species is lost, the community collapses. That is the link between "
     "this calculation and the sustainability topic, and it is worth making explicitly in an answer.</p>"),
    ("Why mark-release-recapture works, and when it does not",
     "<p>The logic is a proportion. If you mark 60 animals and release them, and later catch 75 of which 15 are marked, "
     "then marked animals are 1 in 5 of your second sample. Assuming that fraction reflects the whole population, the 60 "
     "marked animals must be 1 in 5 of it, so the population is about 300.</p>"
     "<p>Every assumption of the method is a way that proportion could be wrong:</p>"
     "<ul><li>The marked animals must <b>mix back in randomly</b>, or the second sample is not a fair draw - hence the "
     "wait before recapturing.</li>"
     "<li>The mark must not affect <b>survival or behaviour</b>. A conspicuous paint mark that attracts predators removes "
     "marked animals, so too few are recaught and the population is overestimated.</li>"
     "<li>The mark must not be <b>lost</b>, which has the same effect.</li>"
     "<li>The population must be <b>closed</b> - no significant births, deaths or migration between samples, which is why "
     "the gap is days rather than weeks.</li>"
     "<li>Marked and unmarked animals must be <b>equally catchable</b>; if being trapped once makes an animal wary, too "
     "few marked animals are recaught.</li></ul>"
     "<p class=\"step\">Learn which direction each failure pushes the estimate - that is what the harder questions "
     "ask.</p>"),
],
# =====================================================================
"stats": [
    ("What a statistical test is actually doing",
     "<p>Any sample differs from any other sample by chance. A statistical test answers one question: is the difference or "
     "relationship I have found bigger than chance alone would plausibly produce?</p>"
     "<p>You start from the <b>null hypothesis</b> - that there is no difference or no correlation - and calculate how "
     "likely data like yours would be if that were true. If the probability is below 0.05, that outcome would happen by "
     "chance less than 1 time in 20, so you reject the null hypothesis and call the result significant.</p>"
     "<p>The calculated value means nothing on its own; it must be compared with a <b>critical value</b> from a table, "
     "read off at p = 0.05 and at the right <b>degrees of freedom</b>. Degrees of freedom stand in for sample size, which "
     "matters because a given pattern is far less likely to be chance in a large sample than in a small one.</p>"
     "<p class=\"step\">Note the wording. A test never proves anything: you either reject the null hypothesis or fail to "
     "reject it. And 'not significant' means you have no evidence of an effect, not evidence that there is none - a real "
     "effect can be missed if the sample is too small.</p>"),
    ("Choosing the test from the shape of the data",
     "<p>Pick the test from what the data <i>are</i>, not from what the investigation was about.</p>"
     "<ul><li><b>Counts in categories</b>, compared with what you expected - how many limpets in each shore zone against "
     "an even spread: <b>chi-squared</b>. It needs raw frequencies, which is why it cannot be used on percentages or "
     "means.</li>"
     "<li><b>Two sets of measurements, is there a difference?</b> Use <b>Student's t-test</b> if both are roughly normally "
     "distributed, and <b>Mann-Whitney U</b> if they are not, or if the data are ranks.</li>"
     "<li><b>Two variables measured at the same points, do they vary together?</b> <b>Spearman's rank "
     "correlation</b>.</li></ul>"
     "<p class=\"step\">Then interpret the correlation carefully. A significant correlation says the two change together; "
     "it does not say one causes the other. A third factor may drive both, the causation may run the other way, and with "
     "p = 0.05 roughly 1 result in 20 is chance anyway. Only a controlled experiment, in which one variable is changed and "
     "the rest held constant, establishes cause.</p>"),
    ("Standard deviation and error bars: why spread matters as much as the mean",
     "<p>A mean on its own hides how variable the data were, and two means can differ while the underlying sets overlap "
     "almost completely.</p>"
     "<p>Standard deviation measures how far the individual values typically sit from the mean. A small standard deviation "
     "means the values are tightly grouped, so the mean summarises them well and a difference between two means is likely "
     "to be real. A large one means the sets are spread out, so an apparent difference may be nothing.</p>"
     "<p class=\"step\">Drawn as <b>error bars</b> above and below each plotted mean, this becomes visual: where the bars "
     "of two means do not overlap, a significant difference is likely and a test will usually confirm it; where they "
     "overlap substantially, it probably is not. Quoting the standard deviations alongside the means - and saying what "
     "they imply - is an easy way to turn a descriptive answer into an evaluative one.</p>"),
],
}
