from typing import Dict, List


Question = Dict[str, object]
ModuleBank = Dict[str, List[Question]]


QUIZ_BANK: Dict[str, ModuleBank] = {
    "English Grammar": {
        "Module 1": [
            {"question": "Choose the present simple sentence.", "options": ["She is going school.", "She goes to school.", "She go to school.", "She gone school."], "correct": 1},
            {"question": "Select the past tense form of 'eat'.", "options": ["eat", "eaten", "ate", "eats"], "correct": 2},
            {"question": "Identify present continuous tense.", "options": ["They play football.", "They played football.", "They are playing football.", "They will play football."], "correct": 2},
            {"question": "Choose future tense sentence.", "options": ["I am reading.", "I read books.", "I will read tomorrow.", "I was reading."], "correct": 2},
            {"question": "Fill in: He ___ homework every day.", "options": ["do", "does", "did", "doing"], "correct": 1},
        ],
        "Module 2": [
            {"question": "Choose the correct article: ___ apple", "options": ["a", "an", "the", "no article"], "correct": 1},
            {"question": "Choose the correct article: ___ sun", "options": ["a", "an", "the", "no article"], "correct": 2},
            {"question": "Choose the correct article: ___ university", "options": ["a", "an", "the", "no article"], "correct": 0},
            {"question": "Choose the correct article: She is ___ honest person.", "options": ["a", "an", "the", "no article"], "correct": 1},
            {"question": "Choose the correct sentence.", "options": ["I saw an European city.", "I saw a European city.", "I saw the European city.", "I saw European city."], "correct": 1},
        ],
        "Module 3": [
            {"question": "He is good ___ mathematics.", "options": ["on", "at", "in", "for"], "correct": 1},
            {"question": "The cat is ___ the table.", "options": ["in", "on", "at", "for"], "correct": 1},
            {"question": "We walked ___ the bridge.", "options": ["across", "between", "under", "inside"], "correct": 0},
            {"question": "She arrived ___ 8 AM.", "options": ["in", "on", "at", "from"], "correct": 2},
            {"question": "I have lived here ___ 2020.", "options": ["for", "since", "from", "during"], "correct": 1},
        ],
        "Module 4": [
            {"question": "Active: 'They wrote a letter.' Passive form is:", "options": ["A letter wrote by them.", "A letter was written by them.", "A letter is wrote by them.", "A letter has written by them."], "correct": 1},
            {"question": "Passive: 'The work is done by Riya.' Active form is:", "options": ["Riya did the work.", "Riya does the work.", "Riya is doing the work.", "Riya has done the work."], "correct": 1},
            {"question": "Choose correct passive voice: 'People speak English worldwide.'", "options": ["English is spoken worldwide.", "English spoken worldwide.", "English was spoke worldwide.", "English has spoken worldwide."], "correct": 0},
            {"question": "Choose correct active voice: 'The cake was baked by me.'", "options": ["I bake the cake.", "I baked the cake.", "I have bake the cake.", "I am baked the cake."], "correct": 1},
            {"question": "'The door will be opened by John.' Active voice:", "options": ["John opens the door.", "John opened the door.", "John will open the door.", "John is opening the door."], "correct": 2},
        ],
        "Module 5": [
            {"question": "Choose comparative form of 'tall'.", "options": ["taller", "tallest", "more tall", "most tall"], "correct": 0},
            {"question": "Choose superlative form of 'good'.", "options": ["gooder", "more good", "best", "better"], "correct": 2},
            {"question": "Ravi is ___ than Amit.", "options": ["smart", "smarter", "smartest", "most smart"], "correct": 1},
            {"question": "This is the ___ movie I have seen.", "options": ["better", "best", "good", "more good"], "correct": 1},
            {"question": "Choose correct sentence.", "options": ["She is more taller than me.", "She is tallest than me.", "She is taller than me.", "She is most tall than me."], "correct": 2},
        ],
        "Module 6": [
            {"question": "I wanted to go, ___ it was raining.", "options": ["and", "but", "or", "so"], "correct": 1},
            {"question": "You can take tea ___ coffee.", "options": ["but", "or", "so", "because"], "correct": 1},
            {"question": "He was tired ___ he continued working.", "options": ["but", "and", "for", "because"], "correct": 0},
            {"question": "She stayed home ___ she was sick.", "options": ["because", "but", "or", "yet"], "correct": 0},
            {"question": "Choose coordinating conjunction.", "options": ["although", "because", "and", "since"], "correct": 2},
        ],
        "Module 7": [
            {"question": "Find the error: He don't like milk.", "options": ["He", "don't", "like", "milk"], "correct": 1},
            {"question": "Choose correct sentence.", "options": ["She have a car.", "She has a car.", "She having a car.", "She had has a car."], "correct": 1},
            {"question": "Correct the sentence: I did not went there.", "options": ["I did not go there.", "I did not goes there.", "I did not gone there.", "I did not going there."], "correct": 0},
            {"question": "Choose grammatically correct option.", "options": ["Each of the boys are present.", "Each of the boys is present.", "Each of the boys were present.", "Each boys is present."], "correct": 1},
            {"question": "Find correct form: Neither Ram nor his friends ___ coming.", "options": ["is", "are", "was", "be"], "correct": 1},
        ],
        "Module 8": [
            {"question": "Direct: He said, 'I am busy.' Indirect is:", "options": ["He said he is busy.", "He said he was busy.", "He said I was busy.", "He said he busy."], "correct": 1},
            {"question": "Indirect: She said that she had finished. Direct is:", "options": ["She said, 'I finish.'", "She said, 'I have finished.'", "She said, 'I had finished.'", "She said, 'I finished will.'"], "correct": 1},
            {"question": "Direct: Ravi said, 'I can swim.' Indirect:", "options": ["Ravi said he can swim.", "Ravi said he could swim.", "Ravi said I can swim.", "Ravi said he swims."], "correct": 1},
            {"question": "Choose correct indirect speech for: Mother said, 'Close the door.'", "options": ["Mother said close the door.", "Mother told me to close the door.", "Mother says close the door.", "Mother told close the door."], "correct": 1},
            {"question": "Direct: 'Do you like tea?' he asked me. Indirect:", "options": ["He asked me if I liked tea.", "He asked me that I liked tea.", "He said do I like tea.", "He asked I liked tea."], "correct": 0},
        ],
        "Module 9": [
            {"question": "You are coming, ___?", "options": ["aren't you", "are you", "won't you", "don't you"], "correct": 0},
            {"question": "She can drive, ___?", "options": ["can she", "can't she", "isn't she", "doesn't she"], "correct": 1},
            {"question": "He doesn't smoke, ___?", "options": ["does he", "doesn't he", "is he", "isn't he"], "correct": 0},
            {"question": "Let's start, ___?", "options": ["shall we", "will we", "do we", "aren't we"], "correct": 0},
            {"question": "I am late, ___?", "options": ["aren't I", "amn't I", "am I", "isn't I"], "correct": 0},
        ],
        "Module 10": [
            {"question": "Choose the correct sentence.", "options": ["She don't know me.", "She doesn't knows me.", "She doesn't know me.", "She not know me."], "correct": 2},
            {"question": "Pick correct preposition: He insisted ___ paying the bill.", "options": ["in", "on", "for", "to"], "correct": 1},
            {"question": "Select correct article usage.", "options": ["He is a honest man.", "He is an honest man.", "He is the honest man.", "He is honest man."], "correct": 1},
            {"question": "Choose correct tense: By next year, I ___ here for five years.", "options": ["will work", "will have worked", "have worked", "am working"], "correct": 1},
            {"question": "Choose the passive form: 'Someone has stolen my bag.'", "options": ["My bag has stolen.", "My bag has been stolen.", "My bag had stole.", "My bag is stealing."], "correct": 1},
        ],
    },
    "Aptitude": {
        "Module 1": [
            {"question": "If 8 + 7 = ?", "options": ["13", "14", "15", "16"], "correct": 2},
            {"question": "What is 9 × 6?", "options": ["52", "54", "56", "58"], "correct": 1},
            {"question": "If 45 ÷ 5 = ?", "options": ["7", "8", "9", "10"], "correct": 2},
            {"question": "What is 12²?", "options": ["124", "142", "144", "154"], "correct": 2},
            {"question": "Value of 3³ is", "options": ["6", "9", "18", "27"], "correct": 3},
        ],
        "Module 2": [
            {"question": "20% of 150 is", "options": ["20", "25", "30", "35"], "correct": 2},
            {"question": "50 is what percent of 200?", "options": ["20%", "25%", "30%", "40%"], "correct": 1},
            {"question": "Increase 80 by 10%", "options": ["84", "86", "88", "90"], "correct": 2},
            {"question": "What is 5% of 600?", "options": ["20", "25", "30", "35"], "correct": 2},
            {"question": "A value decreases from 100 to 90. Decrease% is", "options": ["5%", "8%", "10%", "12%"], "correct": 2},
        ],
        "Module 3": [
            {"question": "Simplify ratio 24:36", "options": ["1:2", "2:3", "3:4", "4:5"], "correct": 1},
            {"question": "If a:b = 2:5 and b=20, then a=", "options": ["6", "8", "10", "12"], "correct": 1},
            {"question": "Third proportional to 4 and 8 is", "options": ["12", "14", "16", "18"], "correct": 2},
            {"question": "Divide 60 in ratio 2:3", "options": ["20 and 40", "24 and 36", "30 and 30", "15 and 45"], "correct": 1},
            {"question": "If 3 pens cost 45, cost of 7 pens is", "options": ["95", "100", "105", "110"], "correct": 2},
        ],
        "Module 4": [
            {"question": "CP=500, SP=600. Profit is", "options": ["50", "75", "100", "125"], "correct": 2},
            {"question": "CP=800, SP=720. Loss% is", "options": ["5%", "8%", "10%", "12%"], "correct": 2},
            {"question": "If profit is 20% and CP is 250, SP is", "options": ["275", "290", "300", "320"], "correct": 2},
            {"question": "Marked price 1000, discount 10%, selling price", "options": ["850", "875", "900", "950"], "correct": 2},
            {"question": "Loss of 15 on CP 300 means SP is", "options": ["285", "295", "300", "315"], "correct": 0},
        ],
        "Module 5": [
            {"question": "A can do work in 10 days. One-day work is", "options": ["1/5", "1/10", "1/12", "1/15"], "correct": 1},
            {"question": "A does a job in 12 days, B in 6 days. Together they finish in", "options": ["3 days", "4 days", "5 days", "6 days"], "correct": 1},
            {"question": "If 5 workers complete work in 8 days, total man-days is", "options": ["35", "40", "45", "50"], "correct": 1},
            {"question": "A and B together do work in 4 days. If A alone takes 12 days, B alone takes", "options": ["4", "5", "6", "8"], "correct": 2},
            {"question": "Efficiency of a person finishing work in 20 days is", "options": ["5%", "10%", "15%", "20%"], "correct": 0},
        ],
        "Module 6": [
            {"question": "Speed = 60 km/h, time = 2 h. Distance is", "options": ["100", "110", "120", "130"], "correct": 2},
            {"question": "Distance 150 km in 3 h. Speed is", "options": ["40", "45", "50", "55"], "correct": 2},
            {"question": "If distance is 90 km and speed is 30 km/h, time is", "options": ["2 h", "3 h", "4 h", "5 h"], "correct": 1},
            {"question": "A train 120 m crosses pole in 6 s. Speed is", "options": ["15 m/s", "20 m/s", "25 m/s", "30 m/s"], "correct": 1},
            {"question": "Convert 72 km/h to m/s", "options": ["18", "20", "22", "24"], "correct": 1},
        ],
        "Module 7": [
            {"question": "SI on 1000 at 10% for 2 years", "options": ["150", "180", "200", "220"], "correct": 2},
            {"question": "SI formula is", "options": ["P×R×T", "(P×R×T)/100", "P+R+T", "P×T/100"], "correct": 1},
            {"question": "SI on 5000 at 5% for 1 year", "options": ["200", "225", "250", "275"], "correct": 2},
            {"question": "Principal 2000, SI 400 at 10%, time is", "options": ["1", "2", "3", "4"], "correct": 1},
            {"question": "Amount = Principal + ___", "options": ["Rate", "Time", "Interest", "Discount"], "correct": 2},
        ],
        "Module 8": [
            {"question": "CI on 1000 at 10% for 2 years is", "options": ["200", "210", "220", "230"], "correct": 1},
            {"question": "Amount for 1000 at 10% compounded annually for 2 years", "options": ["1200", "1210", "1220", "1230"], "correct": 1},
            {"question": "CI is always ___ SI for same P,R,T (R>0,T>1)", "options": ["less than", "equal to", "greater than", "cannot say"], "correct": 2},
            {"question": "If CI is compounded yearly, rate used every year is", "options": ["same fixed rate", "different every month", "zero", "not required"], "correct": 0},
            {"question": "CI for one year equals", "options": ["simple interest", "double interest", "half interest", "zero"], "correct": 0},
        ],
        "Module 9": [
            {"question": "Mix 10L and 20L in ratio 1:2. Quantity of first liquid in 30L mix", "options": ["5", "10", "15", "20"], "correct": 1},
            {"question": "If milk:water = 3:1 in 40L, milk quantity is", "options": ["25", "30", "35", "40"], "correct": 1},
            {"question": "In alligation, cheaper and dearer quantities are inversely proportional to", "options": ["sum", "difference from mean", "product", "none"], "correct": 1},
            {"question": "A 30% solution mixed with 50% solution gives 40%. Ratio is", "options": ["1:1", "1:2", "2:1", "3:1"], "correct": 0},
            {"question": "If ratio is 2:3 and total is 25, smaller part is", "options": ["8", "10", "12", "15"], "correct": 1},
        ],
        "Module 10": [
            {"question": "HCF of 12 and 18", "options": ["2", "3", "6", "9"], "correct": 2},
            {"question": "LCM of 8 and 12", "options": ["16", "20", "24", "28"], "correct": 2},
            {"question": "Average of 10, 20, 30", "options": ["10", "15", "20", "25"], "correct": 2},
            {"question": "0.75 as fraction", "options": ["1/2", "2/3", "3/4", "4/5"], "correct": 2},
            {"question": "If x + 5 = 14, x =", "options": ["7", "8", "9", "10"], "correct": 2},
        ],
    },
    "Logical & Reasoning": {
        "Module 1": [
            {"question": "Find next: 2, 4, 8, 16, ?", "options": ["24", "30", "32", "34"], "correct": 2},
            {"question": "Find next: 3, 6, 12, 24, ?", "options": ["36", "42", "48", "54"], "correct": 2},
            {"question": "Find next: 5, 10, 15, 20, ?", "options": ["22", "25", "30", "35"], "correct": 1},
            {"question": "Find next: 1, 4, 9, 16, ?", "options": ["20", "24", "25", "30"], "correct": 2},
            {"question": "Find next: 2, 5, 10, 17, ?", "options": ["24", "26", "28", "30"], "correct": 1},
        ],
        "Module 2": [
            {"question": "Bird : Nest :: Bee : ?", "options": ["Web", "Hive", "Tree", "Cave"], "correct": 1},
            {"question": "Puppy : Dog :: Kitten : ?", "options": ["Lion", "Cow", "Cat", "Goat"], "correct": 2},
            {"question": "Hand : Glove :: Foot : ?", "options": ["Sock", "Shoe", "Cap", "Bag"], "correct": 1},
            {"question": "Pen : Write :: Knife : ?", "options": ["Read", "Cut", "Draw", "Paint"], "correct": 1},
            {"question": "Doctor : Hospital :: Teacher : ?", "options": ["Office", "Station", "School", "Court"], "correct": 2},
        ],
        "Module 3": [
            {"question": "Odd one out: Apple, Mango, Banana, Carrot", "options": ["Apple", "Mango", "Banana", "Carrot"], "correct": 3},
            {"question": "Odd one out: Circle, Square, Triangle, Mango", "options": ["Circle", "Square", "Triangle", "Mango"], "correct": 3},
            {"question": "Odd one out: 2, 3, 5, 9", "options": ["2", "3", "5", "9"], "correct": 3},
            {"question": "Odd one out: Rose, Lily, Tulip, Car", "options": ["Rose", "Lily", "Tulip", "Car"], "correct": 3},
            {"question": "Odd one out: January, March, April, Banana", "options": ["January", "March", "April", "Banana"], "correct": 3},
        ],
        "Module 4": [
            {"question": "If PEN is coded as QFO, BOOK is", "options": ["CPPL", "CPPM", "DQQM", "BPPM"], "correct": 0},
            {"question": "If A=1, B=2, then CODE =", "options": ["25", "26", "27", "28"], "correct": 2},
            {"question": "If CAT = DBU, then DOG =", "options": ["EPH", "EOG", "DNG", "FQI"], "correct": 0},
            {"question": "If TODAY = UPEBZ, then DAY =", "options": ["EBZ", "DBX", "EBY", "FCZ"], "correct": 0},
            {"question": "If 2=6, 3=12, 4=20 then 5=", "options": ["25", "30", "35", "40"], "correct": 1},
        ],
        "Module 5": [
            {"question": "A is B's brother. B is C's mother. A is C's", "options": ["Father", "Uncle", "Brother", "Grandfather"], "correct": 1},
            {"question": "P is Q's father and R is Q's sister. P is R's", "options": ["Uncle", "Father", "Brother", "Grandfather"], "correct": 1},
            {"question": "If Ravi is son of Meena, Meena is daughter of Kamla. Kamla is Ravi's", "options": ["Mother", "Aunt", "Grandmother", "Sister"], "correct": 2},
            {"question": "My mother's brother is my", "options": ["Father", "Uncle", "Cousin", "Grandfather"], "correct": 1},
            {"question": "Sita is Ram's wife. Ram is Sita's", "options": ["Brother", "Husband", "Son", "Cousin"], "correct": 1},
        ],
        "Module 6": [
            {"question": "Facing north, turn right. You face", "options": ["East", "West", "South", "North"], "correct": 0},
            {"question": "Facing east, turn left. You face", "options": ["North", "South", "West", "East"], "correct": 0},
            {"question": "Walk 10m north then 10m east. Final direction from start", "options": ["North", "South", "North-East", "South-West"], "correct": 2},
            {"question": "Facing south, turn left. You face", "options": ["East", "West", "North", "South"], "correct": 0},
            {"question": "Facing west, turn right. You face", "options": ["North", "South", "East", "West"], "correct": 0},
        ],
        "Module 7": [
            {"question": "All roses are flowers. Some flowers fade. Conclusion:", "options": ["All roses fade", "Some roses may fade", "No roses fade", "None"], "correct": 1},
            {"question": "All cats are animals. Tom is a cat. Therefore:", "options": ["Tom is a dog", "Tom is an animal", "Tom is a bird", "Tom is a tree"], "correct": 1},
            {"question": "Some students are athletes. All athletes are fit. Therefore:", "options": ["All students are fit", "Some students are fit", "No student is fit", "None"], "correct": 1},
            {"question": "No cars are bikes. Some bikes are red. Therefore:", "options": ["Some cars are red", "No bike is red", "Some red things are bikes", "All red things are cars"], "correct": 2},
            {"question": "All A are B. All B are C. Therefore:", "options": ["All C are A", "All A are C", "No A are C", "Some A are not C"], "correct": 1},
        ],
        "Module 8": [
            {"question": "A puzzle has 3 houses and 3 colors. If House 1 is red and House 2 is blue, House 3 is", "options": ["Red", "Blue", "Green", "Cannot say"], "correct": 2},
            {"question": "In a row of 5 people, if A is left of B and right of C, order is", "options": ["A B C", "C A B", "B C A", "C B A"], "correct": 1},
            {"question": "If P is older than Q and Q older than R, oldest is", "options": ["P", "Q", "R", "Cannot say"], "correct": 0},
            {"question": "Three friends sit in a circle. If Ram is between Shyam and Mohan, Ram has", "options": ["One neighbor", "Two neighbors", "No neighbors", "Three neighbors"], "correct": 1},
            {"question": "If Monday is coded as 1 and Tuesday as 2, Friday is", "options": ["4", "5", "6", "7"], "correct": 1},
        ],
        "Module 9": [
            {"question": "Statement: x > y > z. Is x > z?", "options": ["Yes", "No", "Cannot determine", "Sometimes"], "correct": 0},
            {"question": "If p implies q and p is true, q is", "options": ["True", "False", "Uncertain", "None"], "correct": 0},
            {"question": "Is data sufficient to know age? I: Age > 18 II: Age < 30", "options": ["I only", "II only", "Both together", "Neither"], "correct": 2},
            {"question": "If all squares are rectangles, can a rectangle be a square?", "options": ["Never", "Always", "Sometimes", "Cannot say"], "correct": 2},
            {"question": "If A=B and B=C, then A=C is", "options": ["False", "True", "Maybe", "None"], "correct": 1},
        ],
        "Module 10": [
            {"question": "Complete series: 1, 1, 2, 3, 5, ?", "options": ["6", "7", "8", "9"], "correct": 2},
            {"question": "Water is to thirst as food is to", "options": ["Taste", "Hunger", "Plate", "Cook"], "correct": 1},
            {"question": "In a queue, Ram is 7th from front and 8th from end. Total people", "options": ["14", "15", "16", "17"], "correct": 0},
            {"question": "Clock at 3:00, angle between hands", "options": ["0°", "45°", "90°", "180°"], "correct": 2},
            {"question": "Arrange ascending: 0.5, 0.05, 0.005", "options": ["0.005, 0.05, 0.5", "0.05, 0.005, 0.5", "0.5, 0.05, 0.005", "0.05, 0.5, 0.005"], "correct": 0},
        ],
    },
    "General Knowledge": {
        "Module 1": [
            {"question": "What is the capital of France?", "options": ["Rome", "Paris", "Berlin", "Madrid"], "correct": 1},
            {"question": "What is the capital of India?", "options": ["Mumbai", "Chennai", "New Delhi", "Kolkata"], "correct": 2},
            {"question": "Which is the tallest mountain in the world?", "options": ["K2", "Mount Everest", "Kangchenjunga", "Makalu"], "correct": 1},
            {"question": "What is the longest river in the world?", "options": ["Amazon", "Nile", "Yangtze", "Mississippi"], "correct": 1},
            {"question": "In which country would you find the Great Pyramid of Giza?", "options": ["Greece", "Iraq", "Egypt", "Jordan"], "correct": 2},
        ],
        "Module 2": [
            {"question": "Which planet is known as the Red Planet?", "options": ["Venus", "Mars", "Jupiter", "Mercury"], "correct": 1},
            {"question": "What is the largest mammal on Earth?", "options": ["Elephant", "Blue Whale", "Giraffe", "Hippopotamus"], "correct": 1},
            {"question": "How many colors are there in a rainbow?", "options": ["Five", "Six", "Seven", "Eight"], "correct": 2},
            {"question": "What gas do plants absorb from the atmosphere?", "options": ["Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen"], "correct": 2},
            {"question": "What is the center of an atom called?", "options": ["Proton", "Electron", "Nucleus", "Cell"], "correct": 2},
        ],
        "Module 3": [
            {"question": "Who painted the Mona Lisa?", "options": ["Pablo Picasso", "Leonardo da Vinci", "Vincent van Gogh", "Michelangelo"], "correct": 1},
            {"question": "Who was the first Prime Minister of India?", "options": ["Sardar Patel", "Jawaharlal Nehru", "Lal Bahadur Shastri", "Rajendra Prasad"], "correct": 1},
            {"question": "In which year did the Titanic sink?", "options": ["1905", "1912", "1920", "1931"], "correct": 1},
            {"question": "Who invented the telephone?", "options": ["Thomas Edison", "Alexander Graham Bell", "Nikola Tesla", "James Watt"], "correct": 1},
            {"question": "Who is known as the Father of India?", "options": ["Subhas Chandra Bose", "Jawaharlal Nehru", "Mahatma Gandhi", "Bhagat Singh"], "correct": 2},
        ],
        "Module 4": [
            {"question": "How many houses are there in the Indian Parliament?", "options": ["One", "Two", "Three", "Four"], "correct": 1},
            {"question": "The lower house of Indian Parliament is called", "options": ["Rajya Sabha", "Lok Sabha", "Vidhan Sabha", "Legislative Council"], "correct": 1},
            {"question": "Who is the constitutional head of India?", "options": ["Prime Minister", "President", "Chief Justice", "Speaker"], "correct": 1},
            {"question": "Fundamental Rights in India are in", "options": ["Part I", "Part III", "Part IV", "Part V"], "correct": 1},
            {"question": "Which body conducts elections in India?", "options": ["UPSC", "Election Commission", "NITI Aayog", "Finance Commission"], "correct": 1},
        ],
        "Module 5": [
            {"question": "What is the largest ocean on Earth?", "options": ["Atlantic Ocean", "Indian Ocean", "Pacific Ocean", "Arctic Ocean"], "correct": 2},
            {"question": "Which country is both an island and a continent?", "options": ["Greenland", "Madagascar", "Australia", "Japan"], "correct": 2},
            {"question": "What is the largest desert in the world?", "options": ["Sahara", "Gobi", "Antarctic Desert", "Arabian Desert"], "correct": 2},
            {"question": "Which continent is the coldest?", "options": ["Europe", "South America", "Antarctica", "Asia"], "correct": 2},
            {"question": "What language is spoken in Brazil?", "options": ["Spanish", "Portuguese", "French", "English"], "correct": 1},
        ],
        "Module 6": [
            {"question": "Who invented the light bulb (commercially practical version)?", "options": ["Isaac Newton", "Thomas Edison", "Albert Einstein", "James Clerk Maxwell"], "correct": 1},
            {"question": "Who invented the World Wide Web?", "options": ["Bill Gates", "Tim Berners-Lee", "Steve Jobs", "Alan Turing"], "correct": 1},
            {"question": "Who invented the telephone?", "options": ["Alexander Graham Bell", "Guglielmo Marconi", "Wright Brothers", "Johannes Gutenberg"], "correct": 0},
            {"question": "Who invented the printing press?", "options": ["Johannes Gutenberg", "Galileo", "Faraday", "Pasteur"], "correct": 0},
            {"question": "Who invented the airplane?", "options": ["Wright Brothers", "Edison", "Newton", "Bell"], "correct": 0},
        ],
        "Module 7": [
            {"question": "Who is known as the Iron Man of India?", "options": ["Mahatma Gandhi", "Sardar Vallabhbhai Patel", "B. R. Ambedkar", "A. P. J. Abdul Kalam"], "correct": 1},
            {"question": "Who wrote 'Romeo and Juliet'?", "options": ["Charles Dickens", "William Shakespeare", "Leo Tolstoy", "Mark Twain"], "correct": 1},
            {"question": "Who is known as the Missile Man of India?", "options": ["Homi Bhabha", "Vikram Sarabhai", "A. P. J. Abdul Kalam", "C. V. Raman"], "correct": 2},
            {"question": "Who gave the theory of relativity?", "options": ["Einstein", "Newton", "Bohr", "Tesla"], "correct": 0},
            {"question": "Who discovered gravity (apple story)?", "options": ["Edison", "Darwin", "Isaac Newton", "Galileo"], "correct": 2},
        ],
        "Module 8": [
            {"question": "What is the national flower of India?", "options": ["Rose", "Lily", "Lotus", "Jasmine"], "correct": 2},
            {"question": "What is the national animal of India?", "options": ["Lion", "Tiger", "Elephant", "Leopard"], "correct": 1},
            {"question": "What is the national bird of India?", "options": ["Peacock", "Sparrow", "Parrot", "Eagle"], "correct": 0},
            {"question": "What is the national tree of India?", "options": ["Neem", "Banyan", "Peepal", "Mango"], "correct": 1},
            {"question": "What is the national fruit of India?", "options": ["Apple", "Banana", "Mango", "Orange"], "correct": 2},
        ],
        "Module 9": [
            {"question": "How many hearts does an octopus have?", "options": ["One", "Two", "Three", "Four"], "correct": 2},
            {"question": "What is the fastest land animal?", "options": ["Horse", "Cheetah", "Leopard", "Lion"], "correct": 1},
            {"question": "What is the human body's largest organ?", "options": ["Liver", "Heart", "Skin", "Lung"], "correct": 2},
            {"question": "What freezes at 0 degrees Celsius?", "options": ["Oil", "Alcohol", "Water", "Mercury"], "correct": 2},
            {"question": "What do bees collect to make honey?", "options": ["Pollen", "Nectar", "Leaves", "Seeds"], "correct": 1},
        ],
        "Module 10": [
            {"question": "Which bird cannot fly?", "options": ["Eagle", "Parrot", "Penguin", "Crow"], "correct": 2},
            {"question": "What is the currency of Japan?", "options": ["Won", "Dollar", "Yen", "Ruble"], "correct": 2},
            {"question": "Which character lives in a pineapple under the sea?", "options": ["Mickey Mouse", "SpongeBob SquarePants", "Tom", "Doraemon"], "correct": 1},
            {"question": "Which is the largest ocean on Earth?", "options": ["Arctic", "Atlantic", "Pacific", "Indian"], "correct": 2},
            {"question": "What is the capital of France?", "options": ["Paris", "Rome", "London", "Lisbon"], "correct": 0},
        ],
    },
}


def get_module_questions(category: str, module_name: str):
    modules = QUIZ_BANK.get(category)
    if not modules:
        return None
    return modules.get(module_name)
