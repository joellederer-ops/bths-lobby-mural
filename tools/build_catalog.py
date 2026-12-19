"""Writes data/catalog.json from the Tier 3 Master Reference (PDF, Dec 2026).

Text comes from the reference. Photo matches: the three ranges the reference names
(swastika 9391-92, open books 9318-21, spandrel 9342-47) are marked "reference";
all others were matched by eye from contact sheets and are marked "visual".
Run:  python3 tools/build_catalog.py   (from the site folder)
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FLAT = ROOT / "flattened"
REF_RANGES = {9391, 9392, 9318, 9319, 9320, 9321, 9342, 9343, 9344, 9345, 9346, 9347}

entries = []
def E(id, wall, section, cat, title, ft, desc, sig, imgs):
    entries.append(dict(id=id, wall=wall, section=section, category=cat, title=title,
                        formula_or_text=ft, description=desc, significance=sig, images=imgs))

N, EA, S, W = "North", "East", "South", "West"
FIG, EQ, APP, INS, HID, PHI, MUS = ("Figure", "Equation & Law", "Apparatus", "Inscription",
                                     "Hidden Detail", "Philosophy & Text", "Music & Literature")

# ---------------- NORTH WALL — The Origin ----------------
sec = "Center (Above Fireplace)"
E("the-thinker", N, sec, FIG, "“The Thinker” (Archetypal Engineer-Creator)", "",
  "Furrowed-brow figure holding an oversized drafting triangle and compass over an open book and inkwell, framed by scrolls of blueprints.",
  "The mural’s point of origin, from which the story splits into physical labor (east) and mental labor (west). In September 1934 Starr told the Brooklyn Daily Eagle that he was using President Roosevelt’s face for this figure, as a symbol of creative power rather than a political statement.",
  [9294, 9386, 9293])
sec = "Fireplace Mantel"
E("mantel-inscription", N, sec, INS, "Carved Stone Mantel Text", "MATHEMATICS • SCIENCE • TECHNOLOGY",
  "Carved into the stone fireplace mantel directly beneath The Thinker, visible behind the black safety railing.",
  "Names the three disciplines the school was built to teach, set in stone below the painted origin figure.",
  [9383, 9384, 9385])
sec = "Left Flank (to West)"
E("greek-thinkers", N, sec, FIG, "Classical Greek Thinkers & the Parthenon", "",
  "Classical Greek thinkers gathered with geometric diagrams and an unrolled scroll, with the Parthenon on the horizon.",
  "Opens the transition to Mental Labor: the west wall’s history of ideas begins in ancient Greece.",
  [9376, 9291, 9290])
E("heron-aeolipile", N, sec, APP, "Heron’s Aeolipile", "",
  "An early steam sphere attributed to Heron of Alexandria, shown among the Greek thinkers.",
  "The first recorded device to turn steam into rotary motion, a distant ancestor of the steam engines on the east and west walls.",
  [9376])
E("border-superstition", N, sec, INS, "Uncial Border Fragment: “…SUPERSTITION”", "…SUPERSTITION",
  "The closing words of the lower-border inscription, “…ignorance & superstition”, painted just to the left of the Thinker.",
  "The inscription ends on the word the whole mural argues against: progress triumphant over ignorance and superstition.",
  [9293])
sec = "Right Flank (to East)"
E("prehistoric-hunting", N, sec, FIG, "Prehistoric Hunting & the Discovery of Fire", "",
  "Prehistoric hunters with club and bow. The fire-making scene is painted just to the left of the Thinker (IMG_9293).",
  "Opens the transition to Physical Labor: human power begins with muscle, simple tools and fire.",
  [9296, 9293])
E("egyptian-labor", N, sec, FIG, "Egyptian Labor Vignette", "",
  "Laborers straining at timbers beneath a pyramid; nearby, pyramids and the Sphinx on the skyline and a kneeling figure in an Egyptian headcloth. The 1997 booklet calls the scene slave labor.",
  "Shows physical labor before machines, done by human force under compulsion.",
  [9297, 9298])
E("draft-animals", N, sec, FIG, "Domestication of Draft Animals", "",
  "Camels, oxen and horses harnessed for work.",
  "The first step in multiplying human muscle: borrowing the strength of animals.",
  [9297, 9298])
E("border-union", N, sec, INS, "Uncial Border Fragment: “…BY THE UNION OF…”", "…BY THE UNION OF…",
  "The opening words of the lower-border inscription, “Thus by the union of mind…”, painted just to the right of the Thinker.",
  "“Thus by the union of mind & matter” states the mural’s thesis at the start of the ribbon.",
  [9295])

# ---------------- EAST WALL — Physical Labor ----------------
sec = "Early Mechanical Age"
E("simple-machines", EA, sec, APP, "Pulley, Rollers & Wheel", "",
  "Fundamental simple machines multiplying human muscle force.",
  "The mechanical basis of everything that follows on the east wall: force multiplied by leverage, rolling and rotation.",
  [9299, 9300])
E("windmill-sailboat", EA, sec, APP, "Windmill", "",
  "A windmill near the top of the corner, with men straining at a beam below: the transition from muscle to wind power. (No sailboat can be seen in the photographs.)",
  "The first harnessing of a natural force, in the words of the inscription, beyond human and animal strength.",
  [9299, 9300])
sec = "Left of Archway"
E("heroic-worker", EA, sec, FIG, "Heroic Industrial Worker", "",
  "Muscular laborer in overalls amid heavy chains, hooks and steam piping, gripping a pulley rope with one hand and pointing toward an electrical generator/turbine housing with the other.",
  "The east wall’s counterpart to the scientists of the west wall: physical labor shown as heroic, pointing toward electrical power.",
  [9301, 9302, 9300, 9303])
sec = "Power & Industry Spandrel"
E("industrial-infrastructure", EA, sec, APP, "Industrial Infrastructure", "",
  "Steam power, hydroelectric dams, oil industry symbols and electrical power plants, bridging across the archway.",
  "Carries the story of power over the archway toward the 20th-century engineering of the south wall.",
  [9304, 9305, 9306, 9307, 9308])

# ---------------- SOUTH WALL — Modern Science & Synthesis ----------------
sec = "Far Left"
E("clenched-fist", S, sec, FIG, "Clenched Fist", "",
  "An oversized fist above the doorway at the far left of the south wall.",
  "Symbolizes collective human force, echoing Diego Rivera’s murals.",
  [9309, 9310])
E("bridge-surveyor", S, sec, APP, "Suspension Bridge, Surveyor, Turbines & Locomotive", "",
  "A modern suspension bridge, a surveyor, hydroelectric turbines and a speeding locomotive.",
  "Modern engineering at full scale: the infrastructure that 1930s engineers and Brooklyn Tech graduates were building.",
  [9311, 9312, 9313, 9314])
sec = "Left of Center (Drafting Table)"
E("starr-self-portrait", S, sec, HID, "Maxwell Starr Self-Portrait", "",
  "Three contemporary engineers/students work over open books. The mustachioed man in the white shirt pointing at the drafting board is, according to the 1997 booklet, Maxwell Starr himself, flanked by a female drafter (left) and a Black colleague (right).",
  "The artist placed himself among modern engineers. The group includes a woman and a Black colleague, progressive for a 1934 public commission.",
  [9388, 9389, 9390])
sec = "Lower Scrap Pile"
E("discarded-swastika", S, sec, HID, "Discarded Swastika", "",
  "Directly beneath the muscular worker’s arm and above the uncial text “…WITHIN HIS…”, a broken swastika lies tangled in scrap metal and chains.",
  "Symbolizes the defeat of fascism and tyranny by reason, labor and modern industry.",
  [9391, 9392])
sec = "Central Apex (Above Doorway)"
E("clasped-hands", S, sec, FIG, "Clasped Hands", "",
  "Recessed clasped hands above the central doorway of the south wall.",
  "Symbolize the unity of mental and physical power: the meeting point of the east and west walls.",
  [9317, 9396, 9398, 9273])
E("five-senses", S, sec, INS, "Brain / Five Senses Icon", "SIGHT • TOUCH • HEARING • TASTE • SMELL",
  "Directly above the clasped hands sits a starburst brain ringed by the labels of the five senses.",
  "Presents the senses as the origin of scientific knowledge: observation comes first.",
  [9320, 9319, 9397])
sec = "Central Apex (Equations)"
E("schrodinger", S, sec, EQ, "Schrödinger’s Wave Equation", "∇²χ + (8π²m / h²)(W − V)χ = 0",
  "Written across the apex beside the five-senses starburst.",
  "Mathematically resolves wave–particle duality; the most recent physics in the mural when it was painted.",
  [9320, 9396, 9397])
E("wien-displacement", S, sec, EQ, "Wien’s Displacement Law", "",
  "Paired with Schrödinger’s equation at the apex.",
  "Relates the temperature of a glowing body to the wavelength at which it shines most brightly.",
  [9396, 9397])
E("snell-law", S, sec, EQ, "Snell’s Law of Refraction", "",
  "Paired with Schrödinger’s equation at the apex.",
  "Describes how light bends as it passes from one medium into another.",
  [9396, 9397])
E("einstein", S, sec, EQ, "Einstein’s Theory", "E = mc²",
  "Shown on the open books at the apex.",
  "The equivalence of mass and energy.",
  [9318, 9319, 9321])
E("laws-of-motion-south", S, sec, EQ, "Laws of Motion (1, 2, 3)", "",
  "Shown on the open books at the apex.",
  "Newton’s three laws, repeated here among modern physics; they also appear with Newton on the west wall.",
  [9318, 9321])
E("organic-growth", S, sec, EQ, "Law of Organic Growth & Decadence", "A = Pe^(nr)  •  A = Pe^(−nr)",
  "Shown on a red book at the apex, as two formulas: growth and decay (“decadence”).",
  "Exponential growth and decay, the law behind compound interest, population growth and radioactive decay.",
  [9319, 9320])
E("law-of-probability", S, sec, EQ, "Law of Probability", "",
  "Shown on a red book at the apex as a bell-shaped curve, with no formula.",
  "The mathematics of chance, which underlies quantum theory and statistics.",
  [9319, 9320])
sec = "Open Books"
E("negation-of-negation", S, sec, PHI, "Negation of Negation", "(−a)(−a) = a²",
  "A philosophical maxim illustrated by algebra on the open reference pages.",
  "A principle of dialectical philosophy, shown with the rule that a negative times a negative is positive.",
  [9318, 9319, 9320, 9321])
E("dialectical-materialism", S, sec, PHI, "Dialectical Materialism Maxims", "",
  "Maxims of dialectical materialism printed on the open reference pages.",
  "Places 1930s philosophical and economic thought alongside physics on the same open books.",
  [9318, 9321])
E("political-economy", S, sec, PHI, "Political Economy", "M−C−M+m and C−M−C",
  "Formulas of exchange on the open reference pages.",
  "Two formulas of exchange: money buying goods to be sold for more money, and goods sold for money to buy other goods.",
  [9318, 9319])
E("unity-of-opposites", S, sec, PHI, "Unity of Opposites", "F = mm′/μr²",
  "On a red book beside a horseshoe magnet and its field lines: the force between two magnetic poles m and m′, a distance r apart, in a medium of permeability μ.",
  "Pairs a dialectical idea with the attraction between a magnet’s opposite poles.",
  [9319, 9320])
E("physical-constants", S, sec, PHI, "Physical Constants", "Electron e = 4.770 × 10⁻¹⁰ • Avogadro Constant N = 6.064 × 10²³ • No. of Gas Molecules per c.c. • Boltzmann Constant • Mass of Atom of Unit • Mass of an Atom of … • Planck’s Element • Wien Constant • “Stephen” B[oltzmann] • Grating …",
  "A table of physical constants on the open reference pages; some values are hidden by the angle. “Planck’s element” is the period name for Planck’s constant h; “Stephen” is Starr’s spelling of Stefan. The numbers are the accepted values of the early 1930s.",
  "The measured numbers on which modern physics and chemistry rest.",
  [9318, 9321])
sec = "Right of Center (Atomic & Quantum)"
E("xray-tube", S, sec, APP, "X-Ray / Vacuum Tube", "",
  "An X-ray (vacuum) tube painted directly above the uncial fragment “…HANDS POWER O…”.",
  "X-rays, discovered in 1895, opened the study of the atom’s interior.",
  [9387])
E("jj-thomson", S, sec, EQ, "J. J. Thomson — Cathode Ray Tube", "e/m",
  "Thomson with a cathode ray tube and the charge-to-mass ratio of the electron.",
  "Measuring e/m in 1897 identified the electron, the first subatomic particle.",
  [9394, 9393])
E("planck", S, sec, EQ, "Max Planck — “PLANCK’S QUANTUM”", "ε = hν",
  "A figure holds a sheet labeled “PLANCK’S QUANTUM”.",
  "Energy comes in discrete packets proportional to frequency: the founding idea of quantum theory.",
  [9393, 9394, 9395])
E("chadwick", S, sec, APP, "James Chadwick — Production of Neutrons", "",
  "Chadwick’s production of neutrons.",
  "The neutron was discovered in 1932, two years before the mural was begun.",
  [9395])
E("rutherford", S, sec, APP, "Rutherford — Atomic Structure", "",
  "A plaque labeled “RUTHERFORD EXPERIMENT”.",
  "Rutherford’s scattering experiment revealed the dense atomic nucleus.",
  [9325, 9324])
E("aston-spectrograph", S, sec, APP, "Aston’s Mass Spectrograph", "",
  "A large plaque labeled “ASTON’S MASS SPECTROGRAPH”.",
  "Sorted atoms by mass and confirmed the existence of isotopes.",
  [9323, 9325])
E("bohr-sommerfeld-moseley", S, sec, EQ, "Bohr–Sommerfeld Hydrogen Atom & Moseley’s Law", "",
  "The Bohr–Sommerfeld model of the hydrogen atom, with Moseley’s Law.",
  "Early quantum models of the atom; Moseley’s Law ordered the elements by atomic number.",
  [9323])
E("compton", S, sec, EQ, "Compton Cosmic Ray (Wavelength Shift)", "",
  "Compton’s cosmic ray work and wavelength shift.",
  "The Compton shift showed that light scatters off electrons like a particle.",
  [9328])
E("laue-spots", S, sec, EQ, "Theory of Laue Spots (X-Ray Diffraction)", "",
  "A spot-pattern diagram labeled for Laue’s theory.",
  "X-ray diffraction patterns proved X-rays are waves and revealed the structure of crystals.",
  [9323])
E("millikan", S, sec, APP, "Millikan Oil-Drop Experiment", "",
  "A plaque labeled “MILLIKAN EXPERIMENT”.",
  "Measured the charge of a single electron.",
  [9325, 9324])
sec = "Right of Center (Optics & Space)"
E("michelson-morley", S, sec, APP, "Michelson & the Michelson–Morley Interferometer", "",
  "A scientist sights through an instrument beside cards labeled “MICHELSON — Experiment on Velocity of Light”, “MICHELSON–MORLEY EXPERIMENT” and “INTERFEROMETER”.",
  "Two different experiments: Michelson’s measurements of the speed of light, and the 1887 Michelson–Morley experiment, which found no sign of the Earth moving through an “ether” and paved the way for relativity.",
  [9322, 9324])
E("telescope-100in", S, sec, APP, "100-Inch Telescope", "",
  "A large riveted telescope tube across the top of the optics and space group. No label is visible; the reference identifies it as the 100-inch telescope, which is unconfirmed.",
  "If it is the 100-inch Hooker telescope at Mount Wilson, it was the largest in the world when the mural was painted.",
  [9322])
E("arctic-exploration", S, sec, APP, "Arctic Exploration Motifs", "",
  "Arctic exploration motifs in the optics and space group.",
  "Exploration of the earth’s last frontiers, shown alongside the exploration of space.",
  [9322])
sec = "Right of Center (Electronics & Chem)"
E("edison-fleming-deforest", S, sec, APP, "Edison Effect, Fleming Valve & De Forest Grid", "",
  "A large vacuum tube with plaques labeled “EDISON EFFECT” and “FLEMING VALVE”.",
  "The three steps that produced the vacuum tube, the basis of radio and early electronics.",
  [9327, 9333])
E("steinmetz", S, sec, EQ, "Steinmetz Hysteresis", "W = ηB^1.6",
  "Steinmetz at work beside a plaque with his hysteresis law.",
  "Gives the energy lost in iron as it is magnetized and demagnetized, essential to transformer and motor design.",
  [9328, 9329])
E("henry-electromagnet", S, sec, APP, "Henry Electromagnet", "",
  "Joseph Henry’s electromagnet.",
  "Henry’s powerful electromagnets made the telegraph and electric motor practical.",
  [9329, 9276])
E("pupin-coil", S, sec, APP, "Pupin Loading Coil", "",
  "A plaque labeled “PUPIN”, with the loading coil.",
  "The loading coil made long-distance telephone lines possible.",
  [9328, 9329, 9330])
E("morse-code", S, sec, APP, "Morse Code", "",
  "Morse code and the telegraph, in the electronics group.",
  "The first practical electrical communication over long distances.",
  [9329, 9276, 9277])
E("hertz", S, sec, EQ, "Hertz — Electromagnetic Wave Theory", "",
  "A plaque labeled for Hertz in the electronics group.",
  "Hertz produced and detected radio waves, confirming Maxwell’s theory.",
  [9330, 9331])
E("maxwell", S, sec, EQ, "Maxwell’s Electromagnetic Theory", "∂²X/∂x² + ∂²X/∂y² + ∂²X/∂z² … (and for Y, Z)  •  F = 4πQ/A",
  "James Clerk Maxwell, bearded, reads from a sheet headed “MAXWELL’S ELECTROMAGNETIC THEORY” carrying the wave equations for the field components X, Y, Z; beside it a separate card, “MAXWELL’S EQUATION”, reads F = 4πQ/A (the force on a unit charge beside a charged plate, in 1930s units).",
  "Unified electricity, magnetism and light into a single theory.",
  [9338, 9339, 9340])
E("rayleigh-ramsay", S, sec, EQ, "Rayleigh & Ramsay — Periodic Table", "1869 PERIODIC TABLE 1938 (He, Ne)",
  "A periodic table headed “1869 PERIODIC TABLE” with a second year partly hidden by a hand (it ends “…38”), with the noble gases helium and neon, and plaques for Rayleigh and Ramsay.",
  "Rayleigh and Ramsay discovered argon together (1894); Ramsay then found helium on Earth and, with Travers, neon — a new column in Mendeleev’s 1869 table.",
  [9336, 9337])
E("gibbs-phase-rule", S, sec, EQ, "Gibbs’ Phase Rule", "F = C + 2 − P",
  "A plaque labeled “GIBBS’ PHASE RULE”.",
  "Relates the number of components and phases in a system to its degrees of freedom; a foundation of physical chemistry.",
  [9340, 9339])
E("helmholtz", S, sec, FIG, "Helmholtz — Electrolytic Theory & Resonator", "",
  "Helmholtz, with his electrolytic theory and resonator.",
  "Helmholtz worked across physics, physiology and acoustics; his resonator analyzed the parts of a sound.",
  [9337])
E("kelvin", S, sec, FIG, "Kelvin — Thermodynamics, Siphon Recorder, Magnetic Compass", "",
  "Lord Kelvin, with thermodynamics, the siphon recorder and the magnetic compass.",
  "Kelvin set the absolute temperature scale and made the transatlantic telegraph cable work.",
  [9337, 9340])
E("pasteur-edison-bell-marconi-curie", S, sec, FIG, "Pasteur, Edison, Bell, Marconi & Marie Curie", "",
  "Cards labeled “BELL TELEPHONE”, “MARCONI WIRELESS TELE[GRAPH]”, “EDISON EFFECT” and one ending “…STEUR” (presumably Pasteur) near a card reading “Hydrophobia · Anthrax”. A woman holding a flask has no painted name; she may be meant for Marie Curie, but that rests only on her appearance.",
  "Inventors and scientists whose work reached everyday life: germ theory, the electric bulb, the telephone, radio and radioactivity.",
  [9330, 9331, 9334, 9335, 9332, 9328])

# ---------------- WEST WALL — Mental Labor ----------------
sec = "West End: Ancient Roots"
E("cave-paintings-scripts", N, sec, INS, "Cave Paintings, Fire, Glass, Phoenician & Egyptian Scripts", "",
  "Cave paintings, fire, glass, and Phoenician and Egyptian scripts at the northwest corner.",
  "The beginning of recorded thought: image, writing and the first materials technologies.",
  [9373, 9375])
E("panta-rhei", N, sec, INS, "Greek Inscription “παντα ρει”", "παντα ρει — “everything flows” (Heraclitus)",
  "Painted on a stone block directly above the uncial fragment “TOWARDS A M…”.",
  "Heraclitus’ saying that everything is in flux, echoing the inscription’s “record of evolutionary change”.",
  [9380])
E("pythagoras", N, sec, EQ, "Pythagoras", "c² = a² + b²;  πc² = πa² + πb²",
  "A figure works a geometric diagram on a tilted board.",
  "The Pythagorean theorem, shown both in its square form and in an equivalent form with circles.",
  [9372, 9377])
E("archimedes", N, sec, EQ, "Archimedes", "F = dgV",
  "A seated figure holds a sheet reading F = dgV, beside an Ionic column capital.",
  "Archimedes’ principle: the buoyant force equals the weight of the fluid displaced.",
  [9374, 9382, 9378])
E("euclid", N, sec, EQ, "Euclid", "AB/AK = AK/KB",
  "A geometric proportion with its circle-and-triangle construction, on the same sheet as Heron’s formula in the Greek group.",
  "Euclid’s “extreme and mean ratio”, later called the golden section.",
  [9378, 9379])
E("heron-formula", N, sec, EQ, "Heron’s Formula", "S = √[s(s−a)(s−b)(s−c)]",
  "Heron’s formula among the Greek diagrams.",
  "Finds the area of a triangle from the lengths of its three sides.",
  [9378, 9379])
sec = "Medieval & Renaissance"
E("giordano-bruno", W, sec, FIG, "Giordano Bruno & Mythic Monsters", "",
  "A figure tied to a stake in billowing smoke, beside a horned devil and bats, at the top of the west wall above the Ptolemy and Leonardo group. No name is painted; the reference identifies him as Giordano Bruno.",
  "Symbolizes ignorance and persecution, the forces the inscription says progress triumphs over.",
  [9288])
E("ptolemy", W, sec, FIG, "Ptolemy", "",
  "A figure labeled “PTOLEMY”.",
  "His earth-centered astronomy ruled for fourteen centuries before Copernicus and Galileo.",
  [9370, 9371])
E("gutenberg-bacon-descartes", W, sec, FIG, "Gutenberg Press, Roger Bacon & Descartes", "",
  "The Gutenberg press, Roger Bacon and Descartes.",
  "Printing spread knowledge; Bacon argued for experiment; Descartes joined algebra and geometry.",
  [9369, 9366])
E("leonardo", W, sec, FIG, "Leonardo da Vinci", "",
  "Leonardo holds sketches of his mechanical wings / flying machine.",
  "The Renaissance engineer-artist, a fitting ancestor for a technical school.",
  [9369, 9366])
sec = "Focal Hero #1: Galileo"
E("galileo", W, sec, FIG, "Galileo Galilei", "S = ½gt²",
  "Galileo peers through his telescope, compass in hand, with an hourglass and a sheet bearing his law of falling bodies.",
  "One of the west wall’s two focal heroes: the founder of experimental physics and telescopic astronomy.",
  [9365, 9366, 9367, 9369, 9364, 9368])
E("torricelli", W, sec, EQ, "Torricelli — Hydrodynamics", "",
  "A plaque labeled “TORRICELLI HYDRODYNAMICS”.",
  "Torricelli invented the barometer and studied the flow of fluids.",
  [9363, 9364, 9362])
E("guericke", W, sec, APP, "Guericke — Magdeburg Hemispheres & Air Pump", "",
  "Guericke’s Magdeburg hemispheres and air pump.",
  "Demonstrated the force of air pressure on a vacuum.",
  [9366, 9367])
E("pascal-fermat", W, sec, EQ, "Pascal & Fermat — Theory of Probability", "",
  "A plaque for Pascal and Fermat’s theory of probability.",
  "Their 1654 letters founded the mathematics of chance.",
  [9366, 9367])
E("stevin-brahe", W, sec, FIG, "Stevin & Tycho Brahe", "",
  "Plaques and portraits for Stevin and Tycho Brahe.",
  "Stevin worked in statics and decimals; Brahe made the precise observations Kepler used.",
  [9366, 9369])
E("kepler", W, sec, EQ, "Kepler — Laws of Planetary Motion", "LAW OF EQUAL AREAS",
  "A plaque labeled “LAW OF EQUAL AREAS” with an orbit diagram.",
  "A planet sweeps out equal areas in equal times, Kepler’s second law.",
  [9354, 9355, 9356])
E("charles-law", W, sec, EQ, "Charles’s Law", "",
  "A plaque labeled “CHARLES’S LAW”.",
  "At constant pressure, a gas expands in proportion to its temperature.",
  [9362, 9363])
E("napier", W, sec, EQ, "Napier’s Logarithms", "",
  "A book spine labeled “LOGARITHMS”.",
  "Logarithms turned multiplication into addition and powered calculation for three centuries.",
  [9354, 9363])
sec = "Focal Hero #2: Newton"
E("newton", W, sec, FIG, "Isaac Newton", "",
  "Newton holds a glass prism dispersing white light.",
  "The west wall’s second focal hero: optics, mechanics and gravitation.",
  [9361, 9359, 9360])
E("laws-of-motion-west", W, sec, EQ, "Laws of Motion (1, 2, 3)", "",
  "A plaque beside Newton.",
  "Newton’s three laws of motion, the foundation of classical mechanics.",
  [9359, 9361])
E("gravitation", W, sec, EQ, "Law of Gravitation", "F = G mm′/r²",
  "A plaque beside Newton.",
  "Every mass attracts every other with a force that falls off with the square of the distance.",
  [9359, 9361])
E("chemists-newton", W, sec, FIG, "Lavoisier, Scheele, Priestley & Cavendish", "Scheele: Glycerin",
  "Plaques and portraits for the founders of modern chemistry beside Newton.",
  "Lavoisier, Scheele, Priestley and Cavendish identified oxygen, hydrogen and the conservation of mass.",
  [9359, 9360])
sec = "18th–19th C. Pioneers"
E("huygens", W, sec, EQ, "Huygens — Centrifugal Force, Pendulum Clock, Ether", "",
  "A plaque labeled “HUYGHENS” with centrifugal force, pendulum clock and ether.",
  "Huygens built the first accurate pendulum clock and proposed the wave theory of light.",
  [9358, 9359, 9357])
E("tyndall-joule", W, sec, EQ, "Tyndall & Joule — Mechanical Equivalent of Heat", "",
  "Plaques labeled “TYNDALL” and “JOULE”.",
  "Joule showed that heat and mechanical work are interchangeable.",
  [9357, 9358])
E("papin-digestor", W, sec, APP, "Papin Digestor", "",
  "A plaque labeled “PAPIN DIGESTOR”.",
  "Papin’s steam digester, a pressure cooker with a safety valve, led toward the steam engine.",
  [9357, 9358])
E("watt-newcomen", W, sec, APP, "Watt & Newcomen Steam Engines", "",
  "Plaques labeled “JAMES WATT’S STEAM ENGINE” and “NEWCOMEN’S STEAM ENGINE”, with engine models.",
  "The engines that powered the Industrial Revolution.",
  [9350, 9351, 9356, 9358])
E("foucault", W, sec, APP, "Foucault’s Pendulum", "",
  "A plaque labeled for Foucault’s pendulum.",
  "Demonstrated the rotation of the earth.",
  [9355])
E("dalton", W, sec, EQ, "John Dalton — Atomic Theory & Partial Pressure", "PV = V(p1+p2+p3)",
  "Dalton reads from a sheet listing laws of definite and multiple proportions and partial pressure.",
  "Dalton’s atomic theory and law of partial pressures.",
  [9352, 9349, 9350])
E("gay-lussac-humboldt-herschel", W, sec, FIG, "Gay-Lussac, Humboldt & Herschel", "",
  "Portraits in the gallery of 18th–19th century pioneers.",
  "Gas laws, scientific exploration and astronomy.",
  [9348])
E("gauss", W, sec, FIG, "Gauss — Disquisitiones Arithmeticae", "",
  "Gauss in a cap, with a sheet headed “DISQUISITIONES ARITHMETICAE”.",
  "Gauss’s 1801 book founded modern number theory.",
  [9348, 9353])
E("euler-lagrange-leibniz", W, sec, FIG, "Euler, Lagrange & Leibniz", "",
  "Plaques labeled “EULER” and “LAGRANGE”, with Leibniz.",
  "Mathematicians who built calculus and analytical mechanics.",
  [9348, 9353])
E("coulomb", W, sec, EQ, "Coulomb’s Laws", "f = Q × Q₁ / r²",
  "A plaque labeled “COULOMB’S LAWS — 1 Magnetism, 2 Electricity”.",
  "The force between two electric charges, an inverse-square law like gravity.",
  [9349])
E("electricity-pioneers", W, sec, FIG, "Volta, Ohm, Galvani, Ampère, Kirchhoff, Fresnel & Faraday", "Ohm: I = E/R",
  "Portraits and plaques of the pioneers of electricity, with Faraday among them.",
  "The battery, Ohm’s law, electric currents and circuits, light waves and electromagnetic induction.",
  [9348, 9349])
sec = "Curved Spandrel"
E("musical-excerpt", W, sec, MUS, "Musical Excerpt: “The Star-Spangled Banner”", "Treble clef • B♭ major • 3/4 • F–D | B♭–D–F | B♭",
  "The opening of “The Star-Spangled Banner” (“O say can you see”), note for note as printed in 1917, flanked by sound / sine wave diagrams, with an American flag at the upper right.",
  "The national anthem, adopted by Congress in 1931, placed alongside physics as a product of the human mind.",
  [9343, 9344])
E("banners", W, sec, MUS, "Banners of the Arts", "SHAKESPEARE • VOLTAIRE • BEETHOVEN • MOZART • BACH",
  "Banners naming writers and composers along the curved spandrel.",
  "Includes literature and music in the history of the creative mind.",
  [9345, 9347, 9346, 9341])
E("radiation", W, sec, EQ, "Alpha, Beta & Gamma Rays", "α, β, γ — “Alpha Particle Collision”",
  "Radiation diagrams for the three types of rays and an alpha particle collision.",
  "The three kinds of radioactivity, the tools that opened the atom to study.",
  [9342, 9343])

# ---- near-duplicate shots (same subject, similar angle), chosen by eye ----
# Kept on disk in flattened/; left out of entries and the site gallery.
DUPES = {9272, 9275, 9277, 9282, 9284, 9288, 9292, 9297, 9301, 9304, 9306, 9311, 9312,
         9316, 9319, 9324, 9330, 9332, 9333, 9334, 9335, 9339, 9344, 9347, 9350, 9356,
         9360, 9362, 9365, 9367, 9368, 9370, 9377, 9379, 9384, 9388, 9393}
MAX_PER_ENTRY = 3
for e in entries:
    keep = [n for n in e["images"] if n not in DUPES] or e["images"][:1]
    e["images"] = keep[:MAX_PER_ENTRY]

# ---- check and write ----
seen = set()
for e in entries:
    assert e["id"] not in seen, e["id"]; seen.add(e["id"])
    nums = e["images"]
    e["images"] = [f"IMG_{n}.jpg" for n in nums]
    for f in e["images"]:
        assert (FLAT / f).exists(), f
    e["image_match"] = "reference" if set(nums) <= REF_RANGES else "visual"

meta = {
  "title": "The History of Mankind in Terms of Mental and Physical Labor",
  "artist": "Maxwell Starr",
  "source": "Brooklyn Tech Lobby Mural: Exhaustive Master Reference & Archive (Tier 3)",
  "image_count": len(list(FLAT.glob("IMG_*.jpg"))),
  "gallery": [f.name for f in sorted(FLAT.glob("IMG_*.jpg")) if int(f.stem[4:]) not in DUPES],
  "image_note": "Photos for the swastika (IMG_9391-9392), open books (IMG_9318-9321) and curved spandrel (IMG_9342-9347) are as named in the reference; other photo matches were made by eye.",
}
out = ROOT / "data" / "catalog.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps({"meta": meta, "entries": entries}, ensure_ascii=False, indent=1))
from collections import Counter
print(len(entries), "entries", dict(Counter(e["wall"] for e in entries)), dict(Counter(e["category"] for e in entries)))
