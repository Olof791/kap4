from random import randint
b = int(input("Hur många simhopp ska hända?"))
for i in range(1, b+1):
    svårighetsgrad = randint(1, 10)
    print(f"Simhoppets svårighets grad var en {svårighetsgrad}a")
    poäng = []
    domare_1_poäng = randint(1, 5)
    poäng.append(domare_1_poäng)
    domare_2_poäng = randint(1, 5)
    poäng.append(domare_2_poäng)
    domare_3_poäng = randint(1, 5)
    poäng.append(domare_3_poäng)
    domare_4_poäng = randint(1, 5)
    poäng.append(domare_4_poäng)
    domare_5_poäng = randint(1, 5)
    poäng.append(domare_5_poäng)
    poäng.remove(max(poäng))
    poäng.remove(min(poäng))
    print(f"Domarnas poäng var{poäng}")
    totala_poäng = sum(poäng)
    slutgiltiga_poäng = totala_poäng / 3 * svårighetsgrad
    print(f"Poänget för hoppet var {slutgiltiga_poäng}")
    print()
    
