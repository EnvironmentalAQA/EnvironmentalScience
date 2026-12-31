"""A* deep dives for AQA A-level Environmental Science (7447): ozone chemistry, the greenhouse effect,
the nitrogen cycle and fieldwork calculations."""
from _svg import *

# ---------- Ozone: the chlorine catalytic cycle ----------
OZONE = svg(840, 380,
    text(420, 26, "Chlorine destroys ozone as a catalyst", 15, weight="700"),
    g(box(140, 90, 200, 54, "CFC (e.g. CCl₃F)", "grey", 14),
      line(140, 117, 140, 170, "purple", 2.5), text(152, 145, "UV breaks C–Cl bond", 12, "start", weight="700", fill=C["purple"]), s=1),
    g(circle(420, 200, 34, "green", "Cl", 18), s=1),
    g(line(240, 195, 380, 200, "green", 2, arrow=True), s=1),
    g(arc(420, 200, 120, 200, 340, "red", 3), text(420, 62, "Cl + O₃ → ClO + O₂", 15, weight="700", fill=C["red"]),
      circle(305, 160, 22, "blue", "O₃", 13), circle(535, 160, 22, "blue", "O₂", 13), s=2),
    g(circle(420, 318, 26, "orange", "ClO", 14), s=2),
    g(arc(420, 200, 120, 20, 160, "teal", 3), text(420, 366, "ClO + O → Cl + O₂", 15, weight="700", fill=C["teal"]),
      circle(560, 270, 20, "blue", "O", 13), circle(285, 270, 22, "blue", "O₂", 13), s=3),
    g(box(700, 200, 220, 96, "Net: O₃ + O → 2O₂|Cl is regenerated, so one|atom can destroy ~100 000|O₃ molecules", "red", 12), s=4),
    g(mover("M420,80 A120,120 0 1,1 419.9,80", "green", 7, 5), s=4),
)
OZONE_CAPS = [
    "CFCs are so stable that they survive to reach the stratosphere, where <b>UV</b> breaks a C–Cl bond and releases a chlorine atom (a free radical).",
    "Step 1: <b>Cl + O₃ → ClO + O₂</b>. An ozone molecule is destroyed.",
    "Step 2: <b>ClO + O → Cl + O₂</b>. The chlorine atom is regenerated, ready to attack another O₃. Bromine (from halons and methyl bromide) does the same, even more effectively.",
    "Overall: <b>O₃ + O → 2O₂</b>, with Cl as a <b>catalyst</b>. Over Antarctica, polar stratospheric clouds in the winter dark convert reservoir compounds into Cl₂, which UV splits when the sun returns in spring (September–October): hence the seasonal ‘hole’.",
]

# ---------- Greenhouse effect ----------
GH = svg(840, 380,
    f'<rect x="0" y="300" width="840" height="80" fill="{C["green"]}" fill-opacity=".25"/>', text(110, 345, "Earth's surface", 13, weight="700", fill=C["green"]),
    f'<rect x="0" y="120" width="840" height="60" fill="{C["grey"]}" fill-opacity=".14"/>', text(820, 150, "greenhouse gases|(CO₂, CH₄, N₂O, H₂O)", 11, "end", cls="mu"),
    circle(70, 50, 30, "gold", "Sun", 13, fo=0.7),
    g(line(110, 60, 300, 295, "gold", 4), text(160, 210, "short-wave|(visible, UV)", 12, "end", weight="700", fill=C["gold"]), s=1),
    g(line(250, 130, 330, 20, "gold", 3), text(345, 30, "~30% reflected (albedo)", 12, "start", weight="700", fill=C["gold"]), s=2),
    g(line(420, 295, 470, 160, "red", 4, dash="8 4"), text(415, 250, "long-wave|infrared", 12, "end", weight="700", fill=C["red"]), s=3),
    g(line(470, 150, 520, 20, "red", 2, dash="8 4"), text(530, 40, "some escapes to space", 12, "start", weight="700", fill=C["red"]), s=4),
    g(line(480, 155, 560, 290, "red", 3, dash="8 4"), line(480, 155, 620, 140, "red", 3, dash="8 4"),
      text(640, 230, "absorbed and re-emitted|in all directions, some|back to the surface", 12, "start", weight="700", fill=C["red"]), s=4),
    g(pulse(470, 150, 14, "red"), s=4),
)
GH_CAPS = [
    "Solar radiation arrives mainly as <b>short-wave</b> (visible and UV), which passes through the atmosphere with little absorption.",
    "About 30% is reflected by clouds, ice and bright surfaces (the planet's <b>albedo</b>).",
    "The surface warms and emits <b>long-wave infrared</b>.",
    "Greenhouse gas molecules absorb IR and re-emit it in all directions, so some returns to the surface. The <b>natural</b> effect keeps Earth about 33 °C warmer than it would otherwise be; extra gases from human activity cause the <b>enhanced</b> effect.",
]

# ---------- Nitrogen cycle ----------
_N = {"N2": (420, 60, "N₂ in air (78%)", "grey"), "NH4": (180, 210, "NH₄⁺ (ammonium)", "orange"), "NO2": (420, 300, "NO₂⁻ (nitrite)", "purple"),
      "NO3": (660, 210, "NO₃⁻ (nitrate)", "blue"), "ORG": (420, 180, "organic N|(proteins, DNA)", "green")}


def _nn(k):
    x, y, lab, col = _N[k]
    return box(x, y, 150, 50, lab, col, 12)


NCYC = svg(840, 360,
    *[_nn(k) for k in _N],
    g(path("M345,70 C220,80 170,130 175,184", "teal", 3, arrow=True), text(190, 110, "1 fixation|(Rhizobium, Azotobacter;|lightning; Haber process)", 11, "end", weight="700", fill=C["teal"]), s=1),
    g(path("M190,236 C220,300 300,310 343,305", "purple", 3, arrow=True), path("M497,300 C580,300 650,270 660,236", "purple", 3, arrow=True),
      text(250, 300, "2 nitrification:|Nitrosomonas", 11, "end", weight="700", fill=C["purple"]), text(620, 300, "Nitrobacter", 11, "start", weight="700", fill=C["purple"]), s=2),
    g(line(585, 200, 497, 185, "green", 3), text(560, 160, "3 assimilation|(plant roots)", 11, "start", weight="700", fill=C["green"]), s=3),
    g(line(345, 185, 257, 200, "orange", 3), text(290, 160, "4 ammonification|(decomposers)", 11, "end", weight="700", fill=C["orange"]), s=4),
    g(path("M690,184 C700,120 600,70 497,62", "red", 3, arrow=True), text(700, 110, "5 denitrification|(anaerobic soils)", 11, "start", weight="700", fill=C["red"]), s=5),
)
NCYC_CAPS = [
    "<b>Fixation</b>: N₂ is very unreactive (triple bond). Nitrogen-fixing bacteria (free-living <i>Azotobacter</i>; <i>Rhizobium</i> in legume root nodules), lightning and the industrial Haber process convert it into reactive forms.",
    "<b>Nitrification</b> (aerobic): <i>Nitrosomonas</i> oxidises NH₄⁺ to NO₂⁻; <i>Nitrobacter</i> oxidises NO₂⁻ to NO₃⁻. Waterlogging stops it, which is why drainage helps fertility.",
    "<b>Assimilation</b>: plants absorb nitrate and build amino acids and nucleic acids; animals get N by eating plants.",
    "<b>Ammonification</b>: decomposers break down dead matter and wastes, releasing NH₄⁺.",
    "<b>Denitrification</b>: in anaerobic, waterlogged soils, denitrifying bacteria reduce NO₃⁻ to N₂ (and N₂O, a greenhouse gas). Human impacts to link: fertiliser run-off and eutrophication, N₂O from agriculture, NOx from combustion.",
]

DEEP = [
    dict(topic="ozone", title="The chlorine catalytic cycle, animated",
         intro="Full-mark answers explain <b>why</b> a few CFC molecules matter: chlorine is a catalyst. Step through the cycle.",
         blocks=[
             ("anim", "How chlorine destroys ozone", OZONE, OZONE_CAPS),
             ("model", "Explain why the ozone ‘hole’ forms over Antarctica in spring.", 4, [
                 "Very low winter temperatures form polar stratospheric clouds.",
                 "Reactions on the cloud surfaces convert reservoir chlorine compounds (HCl, ClONO₂) into Cl₂.",
                 "When sunlight returns in spring (September–October), UV splits Cl₂ into Cl atoms that destroy ozone rapidly.",
                 "The polar vortex isolates the air, so ozone-rich air cannot mix in until it breaks down.",
             ], "Each point is a separate step in the mechanism: name the clouds, the reactions, the timing and the vortex."),
         ]),
    dict(topic="climate-change", title="The greenhouse effect, step by step",
         intro="Questions often ask you to distinguish the <b>natural</b> and <b>enhanced</b> greenhouse effects. Follow the energy.",
         blocks=[
             ("anim", "Where the energy goes", GH, GH_CAPS),
             ("table", ["Gas", "Main human sources", "Relative effect"], [
                 ["CO₂", "Fossil fuels, deforestation, cement", "Largest total contribution"],
                 ["CH₄", "Livestock, rice paddies, landfill, gas leaks", "About 28× the same mass of CO₂ over 100 years"],
                 ["N₂O", "Fertilisers, denitrification", "About 265× CO₂ over 100 years"],
                 ["CFCs / HFCs", "Refrigerants, aerosols (historic)", "Thousands of times CO₂; also ozone depletion (CFCs)"],
             ]),
             ("flow", ["Warming", "Ice and snow melt", "Lower albedo", "More absorption", "More warming (positive feedback)"]),
         ]),
    dict(topic="biogeochem", title="The nitrogen cycle, animated",
         intro="Name the <b>process</b>, the <b>organism</b> and the <b>conditions</b> for each arrow: that is where the marks are.",
         blocks=[
             ("anim", "The five processes", NCYC, NCYC_CAPS),
             ("pitfalls", ["Confusing nitrification (NH₄⁺ → NO₃⁻, aerobic) with nitrogen fixation (N₂ → NH₄⁺).", "Saying plants absorb N₂ from the air.", "Forgetting that denitrification needs anaerobic conditions."]),
         ]),
    dict(topic="sampling", title="Fieldwork calculations, fully worked",
         intro="Calculation questions reward <b>every step</b>: formula, substitution, answer with units and a comment on validity.",
         blocks=[
             ("model", "40 woodlice were caught, marked and released. Later 50 were caught, of which 8 were marked. Estimate the population size.", 2, [
                 "Lincoln index: N = (n₁ × n₂) ÷ m₂ = (40 × 50) ÷ 8.",
                 "N = 250 woodlice.",
             ], "Then evaluate: the estimate assumes no births, deaths or migration between samples, that marks are not lost and do not affect survival, and that marked animals mix fully."),
             ("model", "Calculate Simpson's index of diversity for a sample of 10 A, 6 B and 4 C, using D = N(N − 1) ÷ Σn(n − 1).", 3, [
                 "N = 20, so N(N − 1) = 20 × 19 = 380.",
                 "Σn(n − 1) = (10 × 9) + (6 × 5) + (4 × 3) = 90 + 30 + 12 = 132.",
                 "D = 380 ÷ 132 = 2.88 (to 3 s.f.). Higher values mean greater diversity.",
             ], "Show each stage: a correct method with a slip can still earn most of the marks."),
             ("tip", "Always comment on <b>reliability</b> (repeats, sample size, random placement) and <b>validity</b> (controlled variables, suitable method) when asked to evaluate a method."),
         ]),
]
