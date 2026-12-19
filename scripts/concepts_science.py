"""150 school-science concepts, 25 per field. (id, field, English term, meaning shown to the model)."""
RAW = {
"biology": ("b", """cell|the smallest living unit of a plant or animal
gene|a section of DNA that carries one inherited trait
chromosome|a thread in the cell nucleus that carries genes
photosynthesis|how green plants make food from sunlight, water and carbon dioxide
protein|a large molecule made of amino acids that builds the body
bacteria|single-celled organisms, some of which cause disease
virus|a tiny agent that multiplies only inside living cells
enzyme|a substance that speeds up chemical reactions in living things
cell nucleus|the part of a cell that holds its genetic material
cell membrane|the thin layer around a cell
tissue|a group of similar cells that do one job
evolution|the gradual change of living things over many generations
ecosystem|living things and their environment working together
species|a group of living things that can breed with each other
fungus|the group that includes moulds and mushrooms
pollination|the transfer of pollen between flowers
respiration|how living things release energy from food
digestion|the breaking down of food in the body
reproduction|how living things make new living things
heredity|the passing of traits from parents to children
vertebrate|an animal with a backbone
mammal|an animal that feeds its young with milk
parasite|an organism that lives on or in another and harms it
biodiversity|the variety of living things in a place
food chain|the order in which living things eat each other"""),
"chemistry": ("k", """atom|the smallest part of a chemical element
molecule|two or more atoms joined together
chemical element|a pure substance made of one kind of atom
chemical compound|a substance made of two or more elements joined together
chemical reaction|a change in which substances turn into new substances
acid|a sour substance with a pH below 7
base|a substance that neutralises an acid, with a pH above 7
salt|the compound formed when an acid and a base react
electron|the negatively charged particle in an atom
proton|the positively charged particle in an atomic nucleus
neutron|the particle with no charge in an atomic nucleus
ion|an atom or molecule with an electric charge
isotope|atoms of one element with different numbers of neutrons
periodic table|the chart that arranges all chemical elements
chemical bond|the force that holds atoms together
oxygen|the gas people breathe in, symbol O
hydrogen|the lightest element, symbol H
carbon|the element found in all living things, symbol C
nitrogen|the gas that makes up most of the air, symbol N
solution|a mixture in which a substance is dissolved in a liquid
mixture|substances put together without joining chemically
catalyst|a substance that speeds up a reaction without being used up
oxidation|a reaction in which a substance loses electrons, as in rusting
metal|a hard shiny substance that conducts electricity
evaporation|a liquid turning into a gas"""),
"physics": ("p", """force|a push or a pull on an object
energy|the ability to do work
mass|the amount of matter in an object
weight|the pull of gravity on an object
gravity|the force that pulls objects towards the Earth
speed|the distance travelled in a given time
velocity|speed in a given direction
acceleration|how quickly velocity changes
electricity|energy carried by moving electric charges
electric current|the flow of electric charge
voltage|the electrical push that drives a current
electrical resistance|how much a material opposes an electric current
magnet|an object that attracts iron
pressure|force acting on each unit of area
temperature|how hot or cold something is
heat|energy that moves from a hotter object to a colder one
friction|the force that slows surfaces rubbing together
density|mass in each unit of volume
wave|a disturbance that carries energy from place to place
light|the radiation that the eye can see
lens|a curved piece of glass that bends light
reflection|light bouncing off a surface
power|the amount of work done in a given time
inertia|the tendency of an object to keep its state of motion
radiation|energy sent out as rays or particles"""),
"maths": ("m", """equation|a statement that two expressions are equal
fraction|a number that is part of a whole, such as one half
percentage|a number out of one hundred
triangle|a shape with three sides
circle|a round shape with every edge point the same distance from the centre
square|a shape with four equal sides and four right angles
rectangle|a four-sided shape with four right angles
angle|the space between two lines that meet
area|the size of a surface
volume|the amount of space an object takes up
perimeter|the distance around a shape
diameter|the line across a circle through its centre
radius|the distance from the centre of a circle to its edge
addition|putting numbers together to get a total
subtraction|taking one number away from another
multiplication|adding a number to itself a given number of times
division|splitting a number into equal parts
average|the total divided by how many numbers there are
probability|how likely something is to happen
algebra|the part of mathematics that uses letters for numbers
geometry|the part of mathematics about shapes
variable|a letter that stands for a value that can change
function|a rule that gives one output for each input
prime number|a number divisible only by one and itself
graph|a drawing that shows how two quantities are related"""),
"earth": ("g", """planet|a large body that moves around a star
star|a huge ball of hot gas that shines in the night sky
galaxy|a vast group of stars, such as the Milky Way
solar system|the Sun and everything that moves around it
universe|everything that exists in space
orbit|the path of one body around another in space
eclipse|one body in space blocking the light of another
satellite|an object that moves around a planet
telescope|an instrument for seeing distant objects
earthquake|a sudden shaking of the ground
volcano|a mountain from which molten rock comes out
atmosphere|the layer of gases around the Earth
climate|the usual weather of a place over many years
drought|a long time without enough rain
erosion|soil or rock being worn away by water or wind
mineral|a natural solid substance found in the ground
rock|the hard material that the Earth's crust is made of
fossil|the remains of an ancient living thing kept in rock
equator|the imaginary line around the middle of the Earth
latitude|distance north or south of the equator
longitude|distance east or west of the line through Greenwich
continent|one of the Earth's very large areas of land
ocean|a very large area of salt water
groundwater|water held under the ground
humidity|the amount of water vapour in the air"""),
"medicine": ("d", """immune system|the body's defence against disease
infection|germs entering the body and multiplying
vaccine|a substance given to protect against a disease
malaria|a disease spread by mosquitoes
tuberculosis|a bacterial disease that mainly affects the lungs
cancer|a disease in which cells grow out of control
diabetes|a disease in which blood sugar is too high
anaemia|having too few healthy red blood cells
hormone|a chemical messenger carried in the blood
vitamin|a substance needed in small amounts for health
kidney|the organ that cleans the blood and makes urine
liver|the large organ that cleans the blood and makes bile
lung|the organ used for breathing
heart|the organ that pumps blood
brain|the organ that controls the body and thinks
artery|a vessel that carries blood away from the heart
vein|a vessel that carries blood back to the heart
nervous system|the brain, spinal cord and nerves
skeleton|all the bones of the body
muscle|the tissue that moves the body
diagnosis|finding out which disease a person has
symptom|a sign that a person is ill
epidemic|a disease spreading quickly to many people
inflammation|redness and swelling where the body is hurt
antibiotic|a medicine that kills bacteria"""),
}
CONCEPTS = [(f"{p}{i:02d}", field, *line.split("|")) for field, (p, txt) in RAW.items()
            for i, line in enumerate(txt.strip().split("\n"), 1)]
assert len(CONCEPTS) == 150 and all(len(c) == 4 for c in CONCEPTS)
