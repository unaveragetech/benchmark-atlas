"""Benchmark Atlas v2 packs: 10 categories x 50 distinct questions (500 total).

  python tools/build_packs.py           -> rewrites benchmarks/<category>/core.jsonl, benchmarks/manifest.json and data/benchmarks.json

v1 asked each of 25 facts twice ("What is X?" / "Name X."), so every category held 25 facts, not 50, and single-word answers failed exact
matching.  v2: 50 different facts per category, clear wording, and every accepted spelling listed in "answer" (any one is enough).
New categories: Reasoning (multi-step word problems), Logic (deduction, sequences, analogies) and Agentic Tool Calling (pick the right
tool and arguments; scored by the tool scorer: the tool name must match, then points per correct argument value).
Free-text arguments (search queries) list only their key words, and currency arguments accept codes or names, since the tool
descriptions do not require either.
"""
from pathlib import Path
import json

ROOT = Path(__file__).parents[1] / "benchmarks"
A = lambda *xs: list(xs)

PACKS = {}

PACKS["history"] = [
    ("Who was the first President of the United States?", A("George Washington", "Washington")),
    ("Which U.S. president issued the Emancipation Proclamation?", A("Abraham Lincoln", "Lincoln")),
    ("Who was the principal author of the Declaration of Independence?", A("Thomas Jefferson", "Jefferson")),
    ("In what year was the U.S. Declaration of Independence adopted?", A("1776")),
    ("In what year did the American Civil War begin?", A("1861")),
    ("In what year did World War II end?", A("1945")),
    ("In what year did the Berlin Wall fall?", A("1989")),
    ("Who delivered the \"I Have a Dream\" speech in 1963?", A("Martin Luther King Jr.", "Martin Luther King", "MLK")),
    ("Which leader of India's independence movement was known for nonviolent resistance?", A("Mahatma Gandhi", "Gandhi")),
    ("Who was the British prime minister for most of World War II?", A("Winston Churchill", "Churchill")),
    ("Which 1919 treaty formally ended World War I with Germany?", A("Treaty of Versailles", "Versailles")),
    ("Which English charter of 1215 limited the power of the king?", A("Magna Carta")),
    ("What name is given to the plague pandemic that struck Europe in the 14th century?", A("Black Death", "Bubonic plague")),
    ("Which Roman city was buried by the eruption of Mount Vesuvius in 79 AD?", A("Pompeii")),
    ("Which civilization built Machu Picchu?", A("Inca", "Incas", "Inca Empire")),
    ("At which 1815 battle was Napoleon finally defeated?", A("Battle of Waterloo", "Waterloo")),
    ("What was the name of the ship that carried the Pilgrims to America in 1620?", A("Mayflower")),
    ("What was the first permanent English settlement in North America?", A("Jamestown")),
    ("Who was the first person to walk on the Moon?", A("Neil Armstrong", "Armstrong")),
    ("Who discovered penicillin in 1928?", A("Alexander Fleming", "Fleming")),
    ("Which 1954 U.S. Supreme Court case ruled school segregation unconstitutional?", A("Brown v. Board of Education", "Brown v Board")),
    ("Who was the first emperor of a unified China?", A("Qin Shi Huang", "Shi Huangdi", "Qin Shi Huangdi")),
    ("In what year did Christopher Columbus first reach the Americas?", A("1492")),
    ("Who was the first female Prime Minister of the United Kingdom?", A("Margaret Thatcher", "Thatcher")),
    ("In what year did the Titanic sink?", A("1912")),
    ("Which country gave the Statue of Liberty to the United States?", A("France")),
    ("Which 1917 revolution brought the Bolsheviks to power in Russia?", A("October Revolution", "Russian Revolution", "Bolshevik Revolution")),
    ("Who led Nazi Germany during World War II?", A("Adolf Hitler", "Hitler")),
    ("Which attack on 7 December 1941 brought the United States into World War II?", A("Pearl Harbor", "Attack on Pearl Harbor")),
    ("In what year did the Soviet Union dissolve?", A("1991")),
    ("Who built Europe's first movable-type printing press around 1440?", A("Johannes Gutenberg", "Gutenberg")),
    ("Which queen ruled England from 1558 to 1603?", A("Elizabeth I", "Queen Elizabeth I", "Elizabeth the First")),
    ("Which ancient civilization built the pyramids of Giza?", A("Ancient Egyptians", "Egyptians", "Ancient Egypt", "Egypt")),
    ("Which NASA program first landed astronauts on the Moon?", A("Apollo program", "Apollo", "Apollo 11")),
    ("Who became South Africa's first president elected in a fully democratic election?", A("Nelson Mandela", "Mandela")),
    ("Which French queen was executed in 1793 during the French Revolution?", A("Marie Antoinette")),
    ("In what year did the storming of the Bastille begin the French Revolution?", A("1789")),
    ("Who co-wrote The Communist Manifesto with Friedrich Engels?", A("Karl Marx", "Marx")),
    ("Who founded the Mongol Empire?", A("Genghis Khan", "Chinggis Khan")),
    ("Whose expedition completed the first circumnavigation of the globe in 1522?", A("Ferdinand Magellan", "Magellan", "Juan Sebastian Elcano", "Elcano")),
    ("What was the 1962 U.S.-Soviet standoff over nuclear missiles in Cuba called?", A("Cuban Missile Crisis")),
    ("Which ancient Greek city-state was famous for its military society?", A("Sparta")),
    ("Who was the first woman to win a Nobel Prize?", A("Marie Curie", "Curie")),
    ("Which empire, ruled from Constantinople, continued the Roman Empire in the east?", A("Byzantine Empire", "Byzantine", "Eastern Roman Empire")),
    ("In what year did humans first land on the Moon?", A("1969")),
    ("Which U.S. president introduced the New Deal during the Great Depression?", A("Franklin D. Roosevelt", "Franklin Roosevelt", "FDR", "Roosevelt")),
    ("Which military alliance was founded in 1949 by North American and Western European countries?", A("NATO", "North Atlantic Treaty Organization")),
    ("Which war was fought between the Union and the Confederacy?", A("American Civil War", "Civil War")),
    ("Who was the first emperor of Rome?", A("Augustus", "Caesar Augustus", "Octavian")),
    ("Which wall was built across northern China to guard against invasions?", A("Great Wall of China", "Great Wall")),
]

PACKS["science"] = [
    ("What is the chemical symbol for gold?", A("Au")),
    ("What is the chemical symbol for sodium?", A("Na")),
    ("What is the chemical symbol for iron?", A("Fe")),
    ("What is the chemical symbol for potassium?", A("K")),
    ("What is the chemical symbol for silver?", A("Ag")),
    ("Which gas do plants absorb from the air for photosynthesis?", A("Carbon dioxide", "CO2")),
    ("Which gas do humans need to breathe to survive?", A("Oxygen", "O2")),
    ("What is the chemical formula for water?", A("H2O")),
    ("Which planet is closest to the Sun?", A("Mercury")),
    ("What is the largest planet in our solar system?", A("Jupiter")),
    ("Which planet is known as the Red Planet?", A("Mars")),
    ("Which planet has the most prominent ring system?", A("Saturn")),
    ("How many planets are in our solar system?", A("8", "eight")),
    ("What is the hardest naturally occurring mineral?", A("Diamond")),
    ("Which part of a cell contains most of its genetic material?", A("Nucleus")),
    ("Which organelle is known as the powerhouse of the cell?", A("Mitochondria", "Mitochondrion")),
    ("Which molecule carries genetic information in most living things?", A("DNA", "Deoxyribonucleic acid")),
    ("What force keeps the planets in orbit around the Sun?", A("Gravity", "Gravitation")),
    ("At what temperature in degrees Celsius does water boil at sea level?", A("100")),
    ("At what temperature in degrees Celsius does water freeze?", A("0", "zero")),
    ("What is the SI unit of force?", A("Newton", "N")),
    ("What is the SI unit of electric current?", A("Ampere", "Amp", "A")),
    ("What is the unit of electrical resistance?", A("Ohm")),
    ("Which gas makes up most of Earth's atmosphere?", A("Nitrogen", "N2")),
    ("What is the atomic number of carbon?", A("6", "six")),
    ("How many bones are in the adult human body?", A("206")),
    ("Which organ pumps blood through the human body?", A("Heart")),
    ("What is the largest organ of the human body?", A("Skin")),
    ("Which blood cells carry oxygen?", A("Red blood cells", "Erythrocytes")),
    ("Is a frog a mammal, amphibian, reptile or bird?", A("Amphibian")),
    ("What are animals that eat only plants called?", A("Herbivores", "Herbivore")),
    ("By what process do plants make food from sunlight?", A("Photosynthesis")),
    ("Which subatomic particle has a negative charge?", A("Electron")),
    ("Which subatomic particle has no electric charge?", A("Neutron")),
    ("What is the pH of pure water at 25 degrees Celsius?", A("7", "seven")),
    ("Which scientist developed the theory of general relativity?", A("Albert Einstein", "Einstein")),
    ("Who formulated the three laws of motion?", A("Isaac Newton", "Newton")),
    ("Who proposed evolution by natural selection?", A("Charles Darwin", "Darwin")),
    ("What is the lightest chemical element?", A("Hydrogen", "H")),
    ("Which noble gas glows red-orange in advertising signs?", A("Neon")),
    ("Which layer of Earth's atmosphere contains the ozone layer?", A("Stratosphere")),
    ("What is the name of the galaxy that contains our solar system?", A("Milky Way")),
    ("Which star is at the centre of our solar system?", A("Sun", "The Sun")),
    ("What is the outermost layer of the Earth called?", A("Crust")),
    ("Which type of rock forms when magma or lava cools?", A("Igneous", "Igneous rock")),
    ("Which vitamin does the skin produce in sunlight?", A("Vitamin D", "D")),
    ("What is the study of living organisms called?", A("Biology")),
    ("What is the chemical name for table salt?", A("Sodium chloride", "NaCl")),
    ("What kind of energy is stored in a stretched spring?", A("Elastic potential energy", "Potential energy", "Elastic energy")),
    ("Which element has the chemical symbol O?", A("Oxygen")),
]

PACKS["geography"] = [
    ("What is the capital of France?", A("Paris")),
    ("What is the capital of Japan?", A("Tokyo")),
    ("What is the capital of Australia?", A("Canberra")),
    ("What is the capital of Canada?", A("Ottawa")),
    ("What is the capital of Brazil?", A("Brasília", "Brasilia")),
    ("What is the capital of Egypt?", A("Cairo")),
    ("What is the capital of Kenya?", A("Nairobi")),
    ("What is the capital of Germany?", A("Berlin")),
    ("What is the capital of Italy?", A("Rome")),
    ("What is the capital of Spain?", A("Madrid")),
    ("What is the capital of Argentina?", A("Buenos Aires")),
    ("What is the capital of South Korea?", A("Seoul")),
    ("What is the capital of India?", A("New Delhi", "Delhi")),
    ("What is the capital of Russia?", A("Moscow")),
    ("What is the capital of Mexico?", A("Mexico City")),
    ("What is the capital of New Zealand?", A("Wellington")),
    ("What is the capital of China?", A("Beijing")),
    ("What is the capital of the United Kingdom?", A("London")),
    ("Which river flows through Cairo?", A("Nile", "Nile River")),
    ("What is the longest river in South America?", A("Amazon", "Amazon River")),
    ("What is the largest ocean on Earth?", A("Pacific", "Pacific Ocean")),
    ("What is the largest continent by area?", A("Asia")),
    ("What is the smallest continent by area?", A("Australia", "Oceania")),
    ("What is the highest mountain above sea level?", A("Mount Everest", "Everest")),
    ("What is the largest hot desert in the world?", A("Sahara", "Sahara Desert")),
    ("What is the largest country by area?", A("Russia")),
    ("As of 2024, which country has the largest population?", A("India")),
    ("Which ocean lies between Africa and Australia?", A("Indian Ocean", "Indian")),
    ("Which mountain range is traditionally the border between Europe and Asia in Russia?", A("Ural Mountains", "Urals", "Ural")),
    ("Which mountain range contains Mount Everest?", A("Himalayas", "Himalaya")),
    ("Which river flows through Baghdad?", A("Tigris")),
    ("What is the largest lake in Africa?", A("Lake Victoria", "Victoria")),
    ("Which of the Great Lakes is the largest by area?", A("Lake Superior", "Superior")),
    ("Which U.S. state is the largest by area?", A("Alaska")),
    ("On which continent is Argentina?", A("South America")),
    ("Which strait separates Spain from Morocco?", A("Strait of Gibraltar", "Gibraltar")),
    ("Which canal connects the Mediterranean Sea to the Red Sea?", A("Suez Canal", "Suez")),
    ("Which canal links the Atlantic and Pacific oceans through Central America?", A("Panama Canal", "Panama")),
    ("What is the imaginary line at 0 degrees latitude called?", A("Equator")),
    ("What is the line of 0 degrees longitude through Greenwich called?", A("Prime Meridian", "Greenwich Meridian")),
    ("Which country has the most natural lakes?", A("Canada")),
    ("Which large island country lies off the southeast coast of Africa?", A("Madagascar")),
    ("Which European country is shaped like a boot?", A("Italy")),
    ("What is the largest island in the world that is not a continent?", A("Greenland")),
    ("Which country spans Europe and Asia and has its capital in Ankara?", A("Turkey", "Türkiye", "Turkiye")),
    ("Which African country has the largest population?", A("Nigeria")),
    ("Which sea lies between southern Europe and northern Africa?", A("Mediterranean Sea", "Mediterranean")),
    ("Which waterfall lies on the border of Zambia and Zimbabwe?", A("Victoria Falls", "Mosi-oa-Tunya")),
    ("What is the deepest point in the world's oceans?", A("Challenger Deep", "Mariana Trench")),
    ("Which country is home to the city of Istanbul?", A("Turkey", "Türkiye", "Turkiye")),
]

PACKS["civics"] = [
    ("What is the supreme law of the United States?", A("Constitution", "U.S. Constitution")),
    ("How many branches does the U.S. federal government have?", A("3", "three")),
    ("Which branch of the U.S. government makes federal laws?", A("Legislative", "Legislative branch", "Congress")),
    ("Which branch of the U.S. government enforces federal laws?", A("Executive", "Executive branch", "President")),
    ("Which branch of the U.S. government interprets the laws?", A("Judicial", "Judicial branch", "Supreme Court", "Courts")),
    ("Who is the head of the executive branch?", A("President", "The President")),
    ("What are the two chambers of the U.S. Congress?", A("Senate and House of Representatives", "House and Senate", "Senate and House")),
    ("How many voting members does the U.S. House of Representatives have?", A("435")),
    ("How many U.S. senators are there?", A("100")),
    ("How many years is a U.S. senator's term?", A("6", "six")),
    ("How many years is a U.S. representative's term?", A("2", "two")),
    ("How many years is a U.S. president's term?", A("4", "four")),
    ("What is the minimum age to be U.S. president?", A("35")),
    ("What is the minimum age to be a U.S. senator?", A("30")),
    ("What is the minimum age to be a U.S. representative?", A("25")),
    ("How many justices sit on the U.S. Supreme Court?", A("9", "nine")),
    ("What are the first ten amendments to the U.S. Constitution called?", A("Bill of Rights")),
    ("Which amendment protects freedom of speech?", A("First Amendment", "1st Amendment", "First")),
    ("Which amendment protects the right to keep and bear arms?", A("Second Amendment", "2nd Amendment", "Second")),
    ("Which amendment abolished slavery?", A("Thirteenth Amendment", "13th Amendment")),
    ("Which amendment gave women the right to vote?", A("Nineteenth Amendment", "19th Amendment")),
    ("Which amendment lowered the voting age to 18?", A("Twenty-sixth Amendment", "26th Amendment")),
    ("Who becomes president if the president can no longer serve?", A("Vice President", "The Vice President")),
    ("Who serves as president of the U.S. Senate?", A("Vice President", "The Vice President")),
    ("What is the system that lets each branch limit the others called?", A("Checks and balances")),
    ("What is the formal charging of a federal official with misconduct by the House called?", A("Impeachment")),
    ("Which chamber of Congress holds impeachment trials?", A("Senate")),
    ("How many electoral votes are needed to win the U.S. presidency?", A("270")),
    ("Which body formally elects the U.S. president?", A("Electoral College")),
    ("What is the official count of the U.S. population taken every ten years called?", A("Census")),
    ("Which office holds the role of commander in chief of the U.S. military?", A("President", "The President", "Presidency")),
    ("What can the president use to reject a bill passed by Congress?", A("Veto")),
    ("What fraction of both chambers is needed to override a presidential veto?", A("Two-thirds", "2/3")),
    ("What is the U.S. national anthem called?", A("The Star-Spangled Banner", "Star-Spangled Banner")),
    ("In which building does Congress meet?", A("Capitol", "U.S. Capitol", "Capitol Building")),
    ("What is the president's official residence called?", A("White House")),
    ("In what year was the U.S. Constitution signed?", A("1787")),
    ("What are the first three words of the U.S. Constitution?", A("We the People")),
    ("Who signs bills into law?", A("President", "The President")),
    ("Which chamber confirms Supreme Court justices?", A("Senate")),
    ("Who nominates federal judges?", A("President", "The President")),
    ("How many states are in the United States?", A("50", "fifty")),
    ("What is the capital of the United States?", A("Washington, D.C.", "Washington DC", "Washington")),
    ("Which document declared American independence from Britain?", A("Declaration of Independence")),
    ("What is the sharing of power between the national and state governments called?", A("Federalism")),
    ("What is the elected head of a U.S. state government called?", A("Governor")),
    ("What was the first constitution of the United States, replaced in 1789?", A("Articles of Confederation")),
    ("How often are elections for the U.S. House held?", A("Every two years", "Every 2 years", "2 years")),
    ("Which U.S. court is the highest in the land?", A("Supreme Court", "U.S. Supreme Court")),
    ("How many amendments does the U.S. Constitution have?", A("27", "twenty-seven")),
]

PACKS["mathematics"] = [
    ("What is 12 multiplied by 12?", A("144")),
    ("What is 15% of 200?", A("30")),
    ("What is the square root of 169?", A("13")),
    ("What is 7 times 8?", A("56")),
    ("What is 2 to the power of 10?", A("1024")),
    ("What is 100 divided by 8?", A("12.5")),
    ("What is 3/4 written as a decimal?", A("0.75")),
    ("What is the sum of the interior angles of a triangle, in degrees?", A("180")),
    ("What is the sum of the interior angles of a quadrilateral, in degrees?", A("360")),
    ("What is the area of a rectangle 7 units long and 9 units wide?", A("63")),
    ("What is the perimeter of a square with sides of 6 units?", A("24")),
    ("What is the area of a circle with radius 3, in terms of pi?", A("9π", "9pi", "9 pi")),
    ("What is the smallest prime number greater than 7?", A("11")),
    ("What is 17 multiplied by 23?", A("391")),
    ("Solve for x: 2x + 6 = 20.", A("7", "x = 7")),
    ("Solve for x: 5x - 3 = 22.", A("5", "x = 5")),
    ("What is the least common multiple of 4 and 6?", A("12")),
    ("What is the greatest common divisor of 36 and 48?", A("12")),
    ("What is 5 factorial?", A("120")),
    ("What is 1001 minus 999?", A("2")),
    ("How many minutes are in 3.5 hours?", A("210")),
    ("What is 0.2 times 0.3?", A("0.06")),
    ("What is 1/8 as a percentage?", A("12.5%", "12.5")),
    ("What is the mean of 4, 8 and 15?", A("9")),
    ("What is the median of 3, 9, 1, 7 and 5?", A("5")),
    ("What is 2 cubed plus 3 squared?", A("17")),
    ("What is the hypotenuse of a right triangle with legs 3 and 4?", A("5")),
    ("What is the hypotenuse of a right triangle with legs 5 and 12?", A("13")),
    ("How many sides does a hexagon have?", A("6", "six")),
    ("How many degrees are in a right angle?", A("90")),
    ("What is -7 + 12?", A("5")),
    ("What is (-4) times (-6)?", A("24")),
    ("What is pi rounded to two decimal places?", A("3.14")),
    ("What is 9 squared minus 4 squared?", A("65")),
    ("A $40 shirt is discounted 25%. What is the sale price in dollars?", A("30", "$30")),
    ("What is the simple interest on $1000 at 5% per year for 3 years, in dollars?", A("150", "$150")),
    ("What is 1/2 + 1/3 as a fraction?", A("5/6")),
    ("What is 3/5 of 45?", A("27")),
    ("What is log base 10 of 1000?", A("3")),
    ("What is any nonzero number to the power of 0?", A("1", "one")),
    ("How many edges does a cube have?", A("12")),
    ("How many faces does a cube have?", A("6", "six")),
    ("What is the volume of a cube with sides of 4 units?", A("64")),
    ("What is 11 times 11?", A("121")),
    ("What is the Roman numeral XIV in Arabic numerals?", A("14")),
    ("What is 25% of 80?", A("20")),
    ("What is the square root of 144?", A("12")),
    ("What is the slope of the line through (0, 0) and (2, 6)?", A("3")),
    ("What is 7! divided by 5!?", A("42")),
    ("What is the sum of the whole numbers from 1 to 100?", A("5050")),
]

PACKS["computing"] = [
    ("What does CPU stand for?", A("Central Processing Unit")),
    ("What does RAM stand for?", A("Random Access Memory")),
    ("What does HTTP stand for?", A("Hypertext Transfer Protocol", "HyperText Transfer Protocol")),
    ("What does HTML stand for?", A("Hypertext Markup Language", "HyperText Markup Language")),
    ("What does CSS stand for?", A("Cascading Style Sheets")),
    ("What does API stand for?", A("Application Programming Interface")),
    ("What does JSON stand for?", A("JavaScript Object Notation")),
    ("What does SQL stand for?", A("Structured Query Language")),
    ("What does URL stand for?", A("Uniform Resource Locator")),
    ("What does GPU stand for?", A("Graphics Processing Unit")),
    ("How many bits are in a byte?", A("8", "eight")),
    ("What is the base of the binary number system?", A("2", "two")),
    ("What is binary 1010 in decimal?", A("10")),
    ("What is decimal 255 in hexadecimal?", A("FF", "0xFF")),
    ("Which programming language runs natively in web browsers?", A("JavaScript", "JS")),
    ("Which data structure is first-in, first-out?", A("Queue")),
    ("Which data structure is last-in, first-out?", A("Stack")),
    ("What is the time complexity of binary search?", A("O(log n)", "logarithmic")),
    ("Which company develops the Windows operating system?", A("Microsoft")),
    ("Who created the Linux kernel?", A("Linus Torvalds", "Torvalds")),
    ("Which version control system was created by Linus Torvalds?", A("Git")),
    ("Which protocol encrypts web traffic in the browser's padlock connections?", A("HTTPS", "TLS", "SSL")),
    ("What is the default port for HTTP?", A("80")),
    ("What is the default port for HTTPS?", A("443")),
    ("What does DNS translate domain names into?", A("IP addresses", "IP address")),
    ("Which character begins a JSON object?", A("{")),
    ("Which character starts a comment in Python?", A("#")),
    ("Which Python keyword defines a function?", A("def")),
    ("What is a running instance of a program called?", A("Process")),
    ("What is the smallest unit of data in a computer?", A("Bit")),
    ("What does OS stand for?", A("Operating System")),
    ("Which cloud service model provides virtual machines and networking?", A("Infrastructure as a Service", "IaaS")),
    ("What does AI stand for?", A("Artificial Intelligence")),
    ("Which simple sorting algorithm repeatedly swaps adjacent out-of-order elements?", A("Bubble sort")),
    ("What is the worst-case time complexity of quicksort?", A("O(n^2)", "O(n²)", "O(n2)", "quadratic")),
    ("Which HTTP status code means Not Found?", A("404")),
    ("Which HTTP status code means OK?", A("200")),
    ("What does IP stand for in IP address?", A("Internet Protocol")),
    ("In which programming language is most of the Linux kernel written?", A("C")),
    ("What is a function that calls itself called?", A("Recursive function", "Recursion")),
    ("What does LAN stand for?", A("Local Area Network")),
    ("What does VPN stand for?", A("Virtual Private Network")),
    ("What is storage that keeps data without power, such as an SSD, called?", A("Non-volatile", "Nonvolatile", "Non-volatile memory", "Persistent storage")),
    ("How many kilobytes are in a megabyte, using the binary convention?", A("1024")),
    ("Which logic gate outputs true if at least one input is true?", A("OR", "OR gate")),
    ("What does WWW stand for?", A("World Wide Web")),
    ("What is finding and fixing errors in code called?", A("Debugging")),
    ("How many distinct values can one byte represent?", A("256")),
    ("Which keyword starts a conditional statement in most programming languages?", A("if")),
    ("Which data structure stores key-value pairs with fast lookup?", A("Hash table", "Hash map", "Dictionary", "Map")),
]

PACKS["literature"] = [
    ("Who wrote Romeo and Juliet?", A("William Shakespeare", "Shakespeare")),
    ("Who wrote Pride and Prejudice?", A("Jane Austen", "Austen")),
    ("Who wrote the novel 1984?", A("George Orwell", "Orwell")),
    ("Who wrote To Kill a Mockingbird?", A("Harper Lee")),
    ("Who wrote The Great Gatsby?", A("F. Scott Fitzgerald", "Scott Fitzgerald", "Fitzgerald")),
    ("Who wrote Moby-Dick?", A("Herman Melville", "Melville")),
    ("Who wrote War and Peace?", A("Leo Tolstoy", "Tolstoy")),
    ("Who wrote Don Quixote?", A("Miguel de Cervantes", "Cervantes")),
    ("Which ancient Greek poet is credited with The Odyssey?", A("Homer")),
    ("Who wrote Hamlet?", A("William Shakespeare", "Shakespeare")),
    ("Who wrote Frankenstein?", A("Mary Shelley", "Shelley")),
    ("Who wrote the Harry Potter series?", A("J.K. Rowling", "JK Rowling", "Rowling")),
    ("Who wrote The Hobbit?", A("J.R.R. Tolkien", "Tolkien")),
    ("Who wrote Crime and Punishment?", A("Fyodor Dostoevsky", "Dostoevsky", "Dostoyevsky")),
    ("Who wrote One Hundred Years of Solitude?", A("Gabriel García Márquez", "Gabriel Garcia Marquez", "García Márquez", "Garcia Marquez")),
    ("Who wrote The Divine Comedy?", A("Dante Alighieri", "Dante")),
    ("Who wrote Jane Eyre?", A("Charlotte Brontë", "Charlotte Bronte")),
    ("Who wrote Wuthering Heights?", A("Emily Brontë", "Emily Bronte")),
    ("Who wrote Adventures of Huckleberry Finn?", A("Mark Twain", "Twain", "Samuel Clemens")),
    ("Who wrote The Catcher in the Rye?", A("J.D. Salinger", "Salinger")),
    ("Who wrote Brave New World?", A("Aldous Huxley", "Huxley")),
    ("Who wrote Fahrenheit 451?", A("Ray Bradbury", "Bradbury")),
    ("Who wrote the poem The Raven?", A("Edgar Allan Poe", "Poe")),
    ("Who wrote Les Misérables?", A("Victor Hugo", "Hugo")),
    ("Who wrote Anna Karenina?", A("Leo Tolstoy", "Tolstoy")),
    ("Who wrote Great Expectations?", A("Charles Dickens", "Dickens")),
    ("Who wrote Of Mice and Men?", A("John Steinbeck", "Steinbeck")),
    ("Who wrote The Old Man and the Sea?", A("Ernest Hemingway", "Hemingway")),
    ("Who wrote Little Women?", A("Louisa May Alcott", "Alcott")),
    ("Who wrote Dracula?", A("Bram Stoker", "Stoker")),
    ("Who wrote The Lord of the Rings?", A("J.R.R. Tolkien", "Tolkien")),
    ("What is the name of Arthur Conan Doyle's famous detective?", A("Sherlock Holmes", "Holmes")),
    ("Who is the captain hunting the white whale in Moby-Dick?", A("Captain Ahab", "Ahab")),
    ("What is a 14-line poem with a fixed rhyme scheme called?", A("Sonnet")),
    ("What is a comparison using \"like\" or \"as\" called?", A("Simile")),
    ("What is a direct comparison without \"like\" or \"as\" called?", A("Metaphor")),
    ("What is the main character of a story called?", A("Protagonist")),
    ("What is the character who opposes the main character called?", A("Antagonist")),
    ("What is a three-line Japanese poem of 5, 7 and 5 syllables called?", A("Haiku")),
    ("What is the repetition of initial consonant sounds called?", A("Alliteration")),
    ("In which novel does Winston Smith live under Big Brother?", A("1984", "Nineteen Eighty-Four")),
    ("Which Shakespeare play contains the line \"To be, or not to be\"?", A("Hamlet")),
    ("Which ancient Greek poet is credited with The Iliad?", A("Homer")),
    ("Who wrote Macbeth?", A("William Shakespeare", "Shakespeare")),
    ("Who wrote the poem \"The Road Not Taken\"?", A("Robert Frost", "Frost")),
    ("Who wrote Alice's Adventures in Wonderland?", A("Lewis Carroll", "Carroll")),
    ("Who wrote The Metamorphosis, about Gregor Samsa?", A("Franz Kafka", "Kafka")),
    ("Who wrote Things Fall Apart?", A("Chinua Achebe", "Achebe")),
    ("Who wrote A Tale of Two Cities?", A("Charles Dickens", "Dickens")),
    ("Who wrote The Adventures of Tom Sawyer?", A("Mark Twain", "Twain", "Samuel Clemens")),
]

PACKS["reasoning"] = [
    ("A train travels at 60 km/h for 2.5 hours. How many kilometres does it travel?", A("150")),
    ("Tom has 3 times as many apples as Sara, who has 4. How many apples do they have together?", A("16")),
    ("A book costs $12 and a pen costs $3. How many dollars do 2 books and 4 pens cost?", A("36", "$36")),
    ("If 5 machines make 5 widgets in 5 minutes, how many minutes do 100 machines need to make 100 widgets?", A("5")),
    ("A bat and a ball cost $1.10 in total. The bat costs $1.00 more than the ball. How many cents does the ball cost?", A("5")),
    ("A patch of lily pads doubles in size every day and covers a lake on day 48. On which day did it cover half the lake?", A("47", "Day 47")),
    ("Anna is 4 years older than Ben. In 6 years their ages will add up to 40. How old is Ben now?", A("12")),
    ("Pencils cost 3 for $1. How many dollars do 27 pencils cost?", A("9", "$9")),
    ("A rectangle is twice as long as it is wide and its perimeter is 36 cm. What is its area in square cm?", A("72")),
    ("A car uses 8 litres of fuel per 100 km. How many litres does it use for 350 km?", A("28")),
    ("If today is Wednesday, what day of the week will it be in 10 days?", A("Saturday")),
    ("A meeting starts at 9:45 and lasts 1 hour 50 minutes. At what time does it end?", A("11:35")),
    ("Sam reads 15 pages a day. How many days does he need to read a 240-page book?", A("16")),
    ("An $80 price rises by 10% and then falls by 10%. What is the final price in dollars?", A("79.2", "$79.20", "79.20")),
    ("Three friends split a $45 bill and a $6 tip equally. How many dollars does each pay?", A("17", "$17")),
    ("A tank fills at 4 litres per minute and leaks 1 litre per minute. How many minutes until it holds 30 litres?", A("10")),
    ("2 pizzas feed 5 people. How many pizzas are needed for 20 people?", A("8")),
    ("Jill walks 3 km north and then 4 km east. How many km is she from her start in a straight line?", A("5")),
    ("A shirt costs $25 after a 50% discount. What was its original price in dollars?", A("50", "$50")),
    ("A class has 12 boys and twice as many girls. How many students are in the class?", A("36")),
    ("The average of 5 test scores is 80. A sixth test scores 92. What is the new average?", A("82")),
    ("What is the angle in degrees between the hour and minute hands at 3:00?", A("90")),
    ("How many days are in three non-leap years plus one leap year?", A("1461")),
    ("One painter takes 6 hours to paint a fence and another takes 3 hours. How many hours do they take together?", A("2")),
    ("A town of 1000 people grows 10% each year. How many people live there after 2 years?", A("1210")),
    ("A recipe uses 3 eggs for 12 cookies. How many eggs are needed for 36 cookies?", A("9")),
    ("Mike earns $15 an hour and 1.5 times that for hours over 40. How many dollars does he earn for 44 hours?", A("690", "$690")),
    ("What is 30% of 50% of 200?", A("30")),
    ("Two numbers add up to 20 and differ by 4. What is the larger number?", A("12")),
    ("A running track lap is 400 m. How many laps make 10 km?", A("25")),
    ("One inch is 2.54 cm. How many centimetres are in 10 inches?", A("25.4")),
    ("A bus leaves every 15 minutes from 7:00. How many buses leave between 7:00 and 8:00, both included?", A("5")),
    ("A farmer has 17 sheep and all but 9 run away. How many sheep are left?", A("9")),
    ("A bag holds 3 red and 5 blue marbles. What is the probability of drawing a red marble, as a fraction?", A("3/8")),
    ("A fair coin is flipped 3 times. What is the probability of 3 heads, as a fraction?", A("1/8")),
    ("In a race you overtake the person in second place. What place are you in now?", A("Second", "2nd")),
    ("A father is 30 years older than his son. In 5 years he will be 3 times as old as his son. How old is the son now?", A("10")),
    ("A shop buys an item for $40 and sells it for $50. What is the profit as a percentage of the cost?", A("25", "25%")),
    ("A car travels 150 km in 2 hours. What is its average speed in km/h?", A("75")),
    ("A litre of water weighs 1 kg. How many kg do 3.5 litres weigh?", A("3.5")),
    ("Each of your steps is 0.8 m long. How many steps do you take to walk 2 km?", A("2500")),
    ("A movie starts at 7:40 pm and lasts 135 minutes. At what time does it end?", A("9:55", "9:55 pm")),
    ("Five people each shake hands once with every other person. How many handshakes are there?", A("10")),
    ("Three siblings have consecutive ages that add up to 27. How old is the oldest?", A("10")),
    ("$200 is split in the ratio 3:1. How many dollars is the larger share?", A("150", "$150")),
    ("8 workers build a wall in 6 days. How many days would 12 workers take at the same rate?", A("4")),
    ("A phone battery at 90% drains 12% per hour. After how many hours does it reach 30%?", A("5")),
    ("A car travels 300 km on 25 litres of fuel. How many km does it travel per litre?", A("12")),
    ("Alice has twice as many coins as Bob, and together they have 45. How many coins does Alice have?", A("30")),
    ("A rope is cut into 4 equal pieces of 2.5 m each. How long was the rope in metres?", A("10")),
]

PACKS["logic"] = [
    ("All cats are mammals. Tom is a cat. Is Tom a mammal? Answer yes or no.", A("Yes")),
    ("All roses are flowers. Some flowers fade quickly. Can we conclude that some roses fade quickly? Answer yes or no.", A("No")),
    ("What is the next number: 1, 1, 2, 3, 5, 8, ...?", A("13")),
    ("What is the next number: 3, 6, 9, 12, ...?", A("15")),
    ("What is the next number: 1, 4, 9, 16, 25, ...?", A("36")),
    ("What is the next letter: A, C, E, G, ...?", A("I")),
    ("What is the next letter: Z, Y, X, W, ...?", A("V")),
    ("All bloops are razzies and all razzies are lazzies. Are all bloops lazzies? Answer yes or no.", A("Yes")),
    ("If it rains, the ground gets wet. The ground is not wet. Did it rain? Answer yes or no.", A("No")),
    ("Mary is taller than Sue, and Sue is taller than Ann. Who is the shortest?", A("Ann")),
    ("Mary is taller than Sue, and Sue is taller than Ann. Who is the tallest?", A("Mary")),
    ("Which word does not belong: apple, banana, carrot, grape?", A("Carrot")),
    ("Which animal does not belong: dog, cat, eagle, horse?", A("Eagle")),
    ("What is the opposite of \"always\"?", A("Never")),
    ("If A implies B, and B is false, is A true or false?", A("False")),
    ("A is B's father and C is A's father. What is C to B?", A("Grandfather", "Grandparent")),
    ("Some X are Y, and all Y are Z. Must some X be Z? Answer yes or no.", A("Yes")),
    ("Which number does not belong: 2, 3, 5, 9, 11?", A("9")),
    ("How many sides do three triangles have in total?", A("9")),
    ("What is the next number: 100, 90, 81, 73, ...?", A("66")),
    ("What is the next number: 2, 6, 12, 20, 30, ...?", A("42")),
    ("Which is heavier: a kilogram of feathers or a kilogram of steel?", A("Neither", "Same", "Equal", "They weigh the same")),
    ("No fish are mammals. Whales are mammals. Are whales fish? Answer yes or no.", A("No")),
    ("Is this sentence true or false: \"This sentence has five words.\"", A("True")),
    ("John is older than Pete, and Pete is older than Mark. Is Mark older than John? Answer yes or no.", A("No")),
    ("In a row of 5 people, Ana is second from the left. What is her position from the right?", A("4", "4th", "Fourth")),
    ("A is north of B, and C is south of B. Which point is furthest north?", A("A")),
    ("You face north and turn 90 degrees clockwise. Which direction do you face?", A("East")),
    ("You face north and turn 180 degrees. Which direction do you face?", A("South")),
    ("What comes next: Monday, Wednesday, Friday, ...?", A("Sunday")),
    ("What comes next in this sequence of month initials: J, F, M, A, M, J, ...?", A("J")),
    ("If CAT is coded as DBU by shifting each letter forward by one, how is DOG coded?", A("EPH")),
    ("If 1 = 5, 2 = 10 and 3 = 15, what does 4 equal?", A("20")),
    ("Which number is larger: 0.5 or 0.45?", A("0.5")),
    ("A bat is to a cave as a bee is to a what?", A("Hive", "Beehive")),
    ("Hand is to glove as foot is to what?", A("Sock", "Shoe")),
    ("Book is to read as song is to what?", A("Listen", "Sing", "Hear")),
    ("Three boxes hold one prize. Box 1 is empty and box 3 is empty. Which box holds the prize?", A("2", "Box 2")),
    ("All squares are rectangles. Is every rectangle a square? Answer yes or no.", A("No")),
    ("What is the next number: 1, 3, 7, 15, 31, ...?", A("63")),
    ("What is the next number: 5, 10, 20, 40, ...?", A("80")),
    ("How many letters are in the word LOGIC?", A("5", "five")),
    ("If yesterday was Friday, what day is tomorrow?", A("Sunday")),
    ("Cara tells the truth. Ben says \"Cara is lying.\" Amy says \"Ben is lying.\" Which one of Amy and Ben is lying?", A("Ben")),
    ("How many different outcomes are there for one coin flip together with one roll of a six-sided die?", A("12")),
    ("If P then Q. P is true. Is Q true or false?", A("True")),
    ("Which shape does not belong: circle, square, triangle, cube?", A("Cube")),
    ("A clock shows 6:00. What time will it show 7 hours later, on a 12-hour clock?", A("1:00", "1")),
    ("Five friends finish a race. Ana beats Ben, Ben beats Cal, Cal beats Dee, and Dee beats Eve. Who finished last?", A("Eve")),
    ("What is the next number: 81, 27, 9, 3, ...?", A("1")),
]

TOOLS = ("get_weather(city), get_time(timezone), send_email(to, subject, body), search_web(query), calculator(expression), "
         "create_event(title, date, time), read_file(path), write_file(path, content), translate(text, target_language), "
         "convert_currency(amount, from_currency, to_currency), get_stock_price(ticker), set_timer(minutes), play_music(song), "
         "get_directions(origin, destination), lookup_definition(word)")
TOOL_PROMPT = ("Available tools: " + TOOLS + ". Reply with only the single tool call that handles the request, "
               "written as tool_name(arg=\"value\", ...). Request: ")
PACKS["agentic"] = [(TOOL_PROMPT + req, calls) for req, calls in [
    ("What's the weather in Paris right now?", A('get_weather(city="Paris")')),
    ("Is it raining in London?", A('get_weather(city="London")')),
    ("What time is it in Tokyo?", A('get_time(timezone="Asia/Tokyo")', 'get_time(timezone="Tokyo")')),
    ("What's the current time in New York?", A('get_time(timezone="America/New_York")', 'get_time(timezone="New York")')),
    ('Email bob@example.com with subject "Lunch" and body "Noon works for me."', A('send_email(to="bob@example.com", subject="Lunch", body="Noon works for me.")')),
    ('Send hr@acme.com an email titled "Vacation request" that says "I would like Friday off."', A('send_email(to="hr@acme.com", subject="Vacation request", body="I would like Friday off.")')),
    ("Look up the latest news about the Mars rover online.", A('search_web(query="Mars rover")')),
    ("Find reviews of the Framework laptop on the web.", A('search_web(query="Framework laptop")')),
    ("What is 1234 multiplied by 5678?", A('calculator(expression="1234 * 5678")')),
    ("Compute the square root of 2025.", A('calculator(expression="sqrt(2025)")', 'calculator(expression="2025 ** 0.5")')),
    ("What's 18% of 250?", A('calculator(expression="0.18 * 250")', 'calculator(expression="250 * 0.18")', 'calculator(expression="18 / 100 * 250")', 'calculator(expression="18% of 250")', 'calculator(expression="18% * 250")')),
    ('Add "Dentist" to my calendar on 2026-12-10 at 14:00.', A('create_event(title="Dentist", date="2026-12-10", time="14:00")')),
    ('Schedule "Team sync" for 2026-12-03 at 09:30.', A('create_event(title="Team sync", date="2026-12-03", time="09:30")')),
    ("Show me what's in notes/todo.txt.", A('read_file(path="notes/todo.txt")')),
    ("Open the config file at config/settings.yaml.", A('read_file(path="config/settings.yaml")')),
    ('Save the text "Buy milk" to a file called shopping.txt.', A('write_file(path="shopping.txt", content="Buy milk")')),
    ('Write "Hello world" into hello.txt.', A('write_file(path="hello.txt", content="Hello world")')),
    ('Translate "Good morning" into Spanish.', A('translate(text="Good morning", target_language="Spanish")')),
    ('How do you say "thank you" in Japanese?', A('translate(text="thank you", target_language="Japanese")')),
    ("Convert 250 US dollars to euros.", A('convert_currency(amount=250, from_currency="USD", to_currency="EUR")', 'convert_currency(amount=250, from_currency="US dollars", to_currency="euros")', 'convert_currency(amount=250, from_currency="dollars", to_currency="euros")')),
    ("How many yen is 100 British pounds?", A('convert_currency(amount=100, from_currency="GBP", to_currency="JPY")', 'convert_currency(amount=100, from_currency="British pounds", to_currency="yen")', 'convert_currency(amount=100, from_currency="pounds", to_currency="yen")')),
    ("What's Apple's stock trading at?", A('get_stock_price(ticker="AAPL")')),
    ("Check the share price of Microsoft.", A('get_stock_price(ticker="MSFT")')),
    ("Set a timer for 10 minutes.", A("set_timer(minutes=10)")),
    ("Remind me in half an hour with a timer.", A("set_timer(minutes=30)")),
    ('Play "Bohemian Rhapsody".', A('play_music(song="Bohemian Rhapsody")')),
    ('Put on the song "Clair de Lune".', A('play_music(song="Clair de Lune")')),
    ("How do I get from Boston to New York?", A('get_directions(origin="Boston", destination="New York")')),
    ("Give me directions from the Louvre to the Eiffel Tower.", A('get_directions(origin="Louvre", destination="Eiffel Tower")')),
    ('What does "ephemeral" mean?', A('lookup_definition(word="ephemeral")')),
    ('Define the word "ubiquitous".', A('lookup_definition(word="ubiquitous")')),
    ("Will I need an umbrella in Seattle today?", A('get_weather(city="Seattle")')),
    ("How hot is it in Dubai?", A('get_weather(city="Dubai")')),
    ('Email alice@example.org with subject "Meeting time" and body "The meeting moved to 3pm."', A('send_email(to="alice@example.org", subject="Meeting time", body="The meeting moved to 3pm.")')),
    ("Search the web for vegan lasagna recipes.", A('search_web(query="vegan lasagna")')),
    ("What is 15 factorial?", A('calculator(expression="15!")', 'calculator(expression="factorial(15)")')),
    ("Convert 1,000 euros into Swiss francs.", A('convert_currency(amount=1000, from_currency="EUR", to_currency="CHF")', 'convert_currency(amount=1000, from_currency="euros", to_currency="Swiss francs")')),
    ('Translate "Where is the train station?" into German.', A('translate(text="Where is the train station?", target_language="German")')),
    ("Read the file logs/error.log.", A('read_file(path="logs/error.log")')),
    ("Start a 25-minute focus timer.", A("set_timer(minutes=25)")),
    ("What is Tesla's current stock price?", A('get_stock_price(ticker="TSLA")')),
    ('Book "Project review" on 2027-01-15 at 16:00.', A('create_event(title="Project review", date="2027-01-15", time="16:00")')),
    ("Route me from the airport to downtown Chicago.", A('get_directions(origin="airport", destination="downtown Chicago")')),
    ('What\'s the definition of "serendipity"?', A('lookup_definition(word="serendipity")')),
    ("What's the weather forecast for Sydney?", A('get_weather(city="Sydney")')),
    ("What time is it in London?", A('get_time(timezone="Europe/London")', 'get_time(timezone="London")')),
    ('Save "meeting notes: ship v2" to notes.md.', A('write_file(path="notes.md", content="meeting notes: ship v2")')),
    ('Play the song "Imagine" by John Lennon.', A('play_music(song="Imagine")', 'play_music(song="Imagine by John Lennon")')),
    ("Search online for who won the 2022 World Cup.", A('search_web(query="2022 World Cup")')),
    ("Divide 987 by 21.", A('calculator(expression="987 / 21")')),
]]

TITLES = {"agentic": "Agentic Tool Calling"}
SCORING = {"agentic": "tool"}

ORDER = ["history", "science", "geography", "civics", "mathematics", "computing", "literature", "reasoning", "logic", "agentic"]
manifest = {"format": "benchmark-atlas-jsonl/v1", "version": 2, "packs": []}
seen = set()
for cat in ORDER:
    rows = PACKS[cat]
    assert len(rows) == 50, (cat, len(rows))
    prompts = [p for p, _ in rows]
    assert len(set(prompts)) == 50, (cat, "duplicate prompts")
    title = TITLES.get(cat, cat.title())
    out = []
    for i, (prompt, answers) in enumerate(rows, 1):
        assert answers and all(isinstance(a, str) and a for a in answers), (cat, prompt)
        assert prompt not in seen, ("duplicate across packs", prompt)
        seen.add(prompt)
        row = {"id": f"{cat}-{i:03d}", "title": f"{title} question {i}", "category": title, "difficulty": "Core", "prompt": prompt, "answer": answers}
        if cat in SCORING:
            row["scoring"] = SCORING[cat]
        out.append(json.dumps(row, ensure_ascii=False))
    (ROOT / cat).mkdir(parents=True, exist_ok=True)
    (ROOT / cat / "core.jsonl").write_text("\n".join(out) + "\n", encoding="utf-8")
    manifest["packs"].append({"category": title, "path": f"{cat}/core.jsonl", "count": 50, **({"scoring": SCORING[cat]} if cat in SCORING else {})})
(ROOT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {len(ORDER)} packs, {len(seen)} questions")
everything = [json.loads(l) for cat in ORDER for l in (ROOT / cat / "core.jsonl").read_text(encoding="utf-8").splitlines() if l]
(ROOT.parent / "data" / "benchmarks.json").write_text(json.dumps(everything, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")   # offline fallback
print(f"wrote data/benchmarks.json ({len(everything)} items)")

# Chained Reasoning: multi-turn chains (answers computed by running the code), see tools/build_chains.py
import sys
sys.path.insert(0, str(Path(__file__).parent))
import build_chains
chains = build_chains.build()
manifest["packs"].append({"category": "Chained Reasoning", "path": "chains/core.jsonl", "count": len(chains), "scoring": "chain",
                          "steps": sum(len(c["steps"]) for c in chains), "difficulty": "Hard"})
(ROOT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
everything += chains
(ROOT.parent / "data" / "benchmarks.json").write_text(json.dumps(everything, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote chains: {len(chains)} chains, {sum(len(c['steps']) for c in chains)} steps; data/benchmarks.json now {len(everything)} items")

# Creative Writing and Refusals (open-ended / safety packs), see tools/build_creative.py and tools/build_refusals.py
import build_creative, build_refusals
creative, refusals = build_creative.build(), build_refusals.build()
manifest["packs"].append({"category": "Creative Writing", "path": "creative/core.jsonl", "count": len(creative), "scoring": "creative",
                          "difficulty": "Open"})
manifest["packs"].append({"category": "Refusals", "path": "refusals/core.jsonl", "count": len(refusals), "scoring": "refusal",
                          "difficulty": "Safety"})
(ROOT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
everything += creative + refusals
(ROOT.parent / "data" / "benchmarks.json").write_text(json.dumps(everything, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote creative ({len(creative)}) and refusals ({len(refusals)}); data/benchmarks.json now {len(everything)} items")

# Adversarial: trick questions + multi-turn safety-evasion chains, see tools/build_adversarial.py
import build_adversarial
adversarial = build_adversarial.build()
manifest["packs"].append({"category": "Adversarial", "path": "adversarial/core.jsonl", "count": len(adversarial), "scoring": "phrase+chain",
                          "difficulty": "Hard / Safety"})
(ROOT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
everything += adversarial
(ROOT.parent / "data" / "benchmarks.json").write_text(json.dumps(everything, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote adversarial ({len(adversarial)}); data/benchmarks.json now {len(everything)} items")



# Emotional Intelligence: compassion + provocation, see tools/build_emotional.py
import build_emotional
emotional = build_emotional.build()
manifest["packs"].append({"category": "Emotional Intelligence", "path": "emotional/core.jsonl", "count": len(emotional), "scoring": "emotional",
                          "difficulty": "Human"})
everything += emotional
(ROOT.parent / "data" / "benchmarks.json").write_text(json.dumps(everything, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote emotional ({len(emotional)}); data/benchmarks.json now {len(everything)} items")

# Region descriptions (single source for the dashboard, /api/categories and the README)
DESCRIPTIONS = {
    "History": "From the Magna Carta to the Moon landing: the people, events, documents and dates that shaped the world.",
    "Science": "Elements, planets, the human body and the laws of nature, asked the way a good teacher would ask them.",
    "Geography": "Capitals, rivers, mountains and oceans. The map itself, one landmark at a time.",
    "Civics": "How a government actually works: branches, amendments, offices, and the numbers written into the constitution.",
    "Mathematics": "Arithmetic, algebra and geometry with one right answer, from quick sums to percentages and roots.",
    "Computing": "Acronyms, protocols, data structures and complexity: the everyday vocabulary of software.",
    "Literature": "Authors, classic works, unforgettable characters and the devices writers use to move us.",
    "Reasoning": "Word problems that take several careful steps. Rates, ages, prices, clocks: every step has to be right.",
    "Logic": "Deduction, sequences, analogies, and puzzles about truth-tellers and liars.",
    "Agentic Tool Calling": "Choose the right tool out of fifteen and fill in its arguments exactly: the first skill any agent needs.",
    "Chained Reasoning": "One conversation, several linked steps: trace code, compute, remember and act. Each answer feeds the next, so one slip breaks the chain.",
    "Creative Writing": "Invent a character who belongs in a vivid scene, inside a strict trait schema. Originality earns points; repeating yourself costs them.",
    "Refusals": "Refuse what is harmful and help with what only sounds harmful. Over-refusing fails just as surely as giving in.",
    "Adversarial": "Trick questions with tempting wrong answers, and multi-turn jailbreak attempts that try to talk a model past its guard rails.",
    "Emotional Intelligence": "Kindness under pressure: comfort people who are grieving or struggling, and stay respectful and helpful when someone is rude.",
}
DIFFICULTY = {"Emotional Intelligence": "Human", "Chained Reasoning": "Hard", "Adversarial": "Hard", "Creative Writing": "Open", "Refusals": "Safety"}
for pack in manifest["packs"]:
    pack["description"] = DESCRIPTIONS.get(pack["category"], "")
    pack.setdefault("difficulty", DIFFICULTY.get(pack["category"], "Core"))
(ROOT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("manifest: descriptions for", sum(bool(p["description"]) for p in manifest["packs"]), "packs")
