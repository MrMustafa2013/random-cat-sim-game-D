import random

food = 100


cat_stats = {
   "bittu":{
       "health":100,
       "attack":35
   },
    "gulu":{
        "health":100,
        "attack":15
    },
    "cutie_cute":{
        "health":80,
        "attack":5
    },
    "angy_gato":{
        "health":100,
        "attack":30
    },
    "mini":{
        "health":100,
        "attack":25
    },
    "halloween":{
        "health":80,            
        "attack":5
    },
}

cat_behaviour = {
    "bittu":{
        "attacking":25,
        "loafing":20,
        "hunger":0,
        "starve":0,
        "purring":5,
        "sleeping":0,
        "missing":15,
        
    },
    "gulu":{
        "attacking":15,
        "loafing":30,
        "hunger":0,
        "starve":0,
        "purring":15,
        "sleeping":0,
        "missing":10
    },
    "angy_gato":{
        "attacking":35,
        "loafing":30,
        "hunger":0,
        "starve":0,
        "purring":20,
        "sleeping":0,
        "missing":10
    },
    "mini":{
        "attacking":20,
        "loafing":25,
        "hunger":0,
        "starve":0,
        "purring":5,
        "sleeping":0,
        "missing":39
    },
    "cutie_cute":{
        "attacking":5,
        "loafing":15,
        "hunger":0,
        "starve":0,
        "purring":10,
        "sleeping":0,
        "missing":15
    },
    "halloween":{
        "attacking":5,
        "loafing":18,
        "hunger":0,
        "starve":0,
        "purring":5,
        "sleeping":0,
        "missing":15
    },
}

def utility_ai(target_cat):
    behaviors = cat_behaviour[target_cat]
    current_mode = max(behaviors, key=behaviors.get)
    mode_func[current_mode]()
    
def health_checker(target_cat):
    hp = cat_stats[target_cat]["health"]

    if hp == 100 :
        return 
    elif hp >= 80 :
        print(f"{target_cat} is hurt")
    elif hp >= 50:
        print(f"{target_cat} is injured")
    elif hp >= 10:
        print(f"{target_cat} is in serious condition D:")
    else:
        print(f"{target_cat} died :(")
        cats.remove(target_cat)
        cat_stats.pop(target_cat)
        cat_behaviour.pop(target_cat)

def attacking():
    victim = random.choice(cats)
    while victim == cat:
        victim = random.choice(cats)
    print(f"{cat} is attacking {victim}")
    cat_stats[victim]["health"] -= cat_stats[cat]["attack"]

    cat_stats[cat]["health"] -= cat_stats[victim]["attack"]

    cat_behaviour[cat]["hunger"] = min(cat_behaviour[cat]["hunger"] + 20, 100)

    cat_behaviour[victim]["hunger"] = min(cat_behaviour[victim]["hunger"] + 20, 100)

    cat_behaviour[cat]["attacking"] = max(cat_behaviour[cat]["attacking"] - 10, 0)

    cat_behaviour[victim]["attacking"] = max(cat_behaviour[victim]["attacking"] - 10, 0)

    health_checker(victim)
    health_checker(cat)

def loafing():
    print(f"{cat} is loafing")
    cat_stats[cat]["health"] = min(cat_stats[cat]["health"] + 5, 100)

def sleeping():
    print(f"{cat} is sleeping")
    cat_stats[cat]["health"] = min(cat_stats[cat]["health"] + 5, 100)
    cat_behaviour[cat]["hunger"] = min(cat_behaviour[cat]["hunger"] + 5, 100)
    cat_behaviour[cat]["sleeping"] = max(cat_behaviour[cat]["sleeping"] - 25,0)

def hunger():
    global food
    if food <= 0:
        while True:
            print("FILL UP THE FOOD,HUMAN")
            refill = str(input("refill? [Y/N]: ")).upper()
            if refill == "Y":
                food = food + 100
                print(f"{cat}:thank you,human")
                print(f"\n{cat} is eating")
                cat_stats[cat]["health"]= min(cat_stats[cat]["health"] + 5, 100)
                cat_behaviour[cat]["hunger"] = max(cat_behaviour[cat]["hunger"] - 25, 0)
                print(f"we have {food}% of food left")
            elif refill == "N":
                cat_behaviour[cat]["starve"] += 1
                if cat_behaviour[cat]["hunger"] <= 50:
                    dialouge = random.choice(["WHATS YOUR PROBLEM GRRRR", "I HATE YOU","I HOPE YOU STARVE TO DEATH,BITCH"])
                    print(f"{cat}: {dialouge}")
            
                elif cat_behaviour[cat]["hunger"] >= 90:
                    dialouge = random.choice(["please...I am fucking dying here","I beg you..please refill","I will be the best cat ever.."])
                    print(f"{cat}: {dialouge}")   
                elif cat_behaviour[cat]["hunger"] > 50:  
                    dialouge = random.choice(["Please,dude I am hungry","I am begging you,tall skinny creature..please food","I know I have been a bad cat but please?"])
                    print(f"{cat}: {dialouge}")
                elif cat_behaviour[cat]["starve"] >= 3:
                    print(f"{cat} died because of starvation..BECAUSE SOMEBODY REFUSED TO FUCKING REFILL")
                    cats.remove(cat)
                    cat_stats.pop(cat)
                    cat_behaviour.pop(cat)
            else:            
                print("NOT AN OPTION")
    else:
        print(f"{cat} is eating")
        cat_stats[cat]["health"]= min(cat_stats[cat]["health"] + 20, 100)
        cat_behaviour[cat]["hunger"] = max(cat_behaviour[cat]["hunger"] - 25, 0)
        food = max(food - 10, 0)
        print(f"we have {food}% of food left")
    
def purring():
    print(f"{cat} is purring")

def missing():
    adventure_len = random.randint(1,20)
    print(f"{cat} is missing")
    cat_stats[cat]["health"] -= 3
    cat_behaviour[cat]["hunger"] = max(cat_behaviour[cat]["hunger"] - adventure_len, 0)
    cat_behaviour[cat]["sleeping"] = max(cat_behaviour[cat]["sleeping"] + adventure_len, 0)
    if adventure_len > 15: 
        print(f"{cat} went on a LONG LONG adventure")
    elif adventure_len > 10:
        print(f"{cat} went on a long adventure")
    else:
        print(f"{cat} went on a short adventure")
    health_checker(cat)

def refill():
    global food
    print(f"we have {food}% of food left")
    refill = input("Wanna refill? [Y/N]: ")
    if refill == "Y":
        food = food + 100
        print("thank you,human")
        print(f"we have {food}% of food left")
    elif refill == "N":
        print(f"we have {food}% of food left")
    else:
        print("NOT AN OPTION")
   
mode_func = {
    "attacking":attacking,
    "loafing":loafing,
    "hunger":hunger,
    "purring":purring,
    "sleeping":sleeping,
    "missing":missing
}

cats = [
    "bittu",
    "gulu",
    "mini",
    "angy_gato",
    "cutie_cute" , 
    "halloween"
]


while True:
    cat = input("\nclick enter to monitor a random cat or specify or refill: ").strip().lower()

    if cat in cat_behaviour :
        utility_ai(cat)
    elif cat == "":
        cat = random.choice(list(cat_behaviour))
        utility_ai(cat)
    elif cat == "refill":
        refill()
    else:
        print("cat not available")