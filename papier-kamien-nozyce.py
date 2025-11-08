import sys
import random

print("Witam w grze papier kamiec nozyce")
wins = 0 
losses = 0 
ties = 0


while True:
    print('%s Zwyciestwa, %s Przegrane %s Remisy' % (wins,losses,ties))
    while True:
        print("Podaj swój wybór k = kamień, p = papier, n = nozyce w- wyjscie")
        wybor = input()
        if wybor == 'w':
            sys.exit()
        if wybor == 'k' or wybor== 'p' or wybor =='n':
            break
        print("wpisz litere k,p,n ")
    if wybor == 'k':
            print("Kamien kontra..")
    elif wybor == 'p':
            print("Papier kontra:")
    elif wybor == 'n':
            print("Nozyzce kontra:")    
        
        #wybor komputera

    wybor_komputera= random.randint(1,3)
    if wybor_komputera== 1:
         computermove="k"
         print("Kamien")
    elif wybor_komputera==2:
            computermove="p"
            print("Papier")
    elif wybor_komputera==3:
            print("Nozyce")
            computermove="n"
        
        #kto wygral

    if computermove == wybor:
         print("Remis")
         ties = 1 + ties
    elif computermove=="k" and wybor=='n':
         print("Przegrales")
         losses= losses + 1
    elif computermove=="k" and wybor=='p':
        print("Wygrales")
        wins= wins + 1
    elif computermove=="n" and  wybor=='k':
        print("Wygrales")
        wins= wins + 1
    elif computermove=="n" and  wybor=='p':
        print("Przegrales")
        losses= losses + 1  
    elif computermove=="p" and  wybor=='k':
        print("Przegrales")
        losses= losses + 1  
    elif computermove=="p" and  wybor=='n':
        print("wygrales")
        wins= wins + 1
        
         

    
    

    

              
