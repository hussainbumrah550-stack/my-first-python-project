print('>>>>>>>>WELCOME>>>>>>>>')
print("KAUN BANEGA CAROR PATI ME APKA SUDAWADAT HY")
print(">>>>>>CHALYE SHRU KRTE HAI")

Question= [
    "who was the founder of facebook ?",
    "who was the name of First Islamic battle ?",
    "which game is most popular in 2k26 ?",
    "why are childern to play a any sport ?",
    "The capital of Canada is ?"
]

option = [
    "A . jef bezoz  B .Steve jobs  C .Mark zukerbug D .sheru", 
    "A . Al Ahzab  B .Badar  C .UHD D .Hunain", 
    "A . MW4  B .RDR 3  C .GTA 6 D .CYBERTRUNK", 
    "A . FOR ENJOY  B .FOR PASSION  C .FOR ACTIVE & HEALTHY D .FOR WASTE", 
    "A . OTTAWA  B .TORENTO  C .BERLIN D .ROME"   
]

Answer = ["C","B","C","C","A"]

price = [25000, 50000 , 75000 , 100000, 150000]

money = 0

print("APKE SCREEN PE PEHLE SAWAL DEKHE")

#SAWAL-1 
print("\nsawal 1 APKE SCREEN PE 25000 HAZAR RUPE KE LEYAH")
print(Question[0])
print(option[0])
ans  = input("ENTER THE ANSWER A/B/C/D :")
if ans =="C" or ans =='c':
  print("CONGURALTION YOU WIN 25000 NOW MOVE TO NEXT QUESTION.")
  money = 25000
else :
    print("BETTER LUCK NEXT TYM ")
    print("NOW YOU WIN ONLY",money )
    exit()
    
# SAWAL-2 
print("\nsawal 1 APKE SCREEN PE 50000 HAZAR RUPE KE LEYAH")
print(Question[1])
print(option[1])
ans  = input("ENTER THE ANSWER A/B/C/D :")
if ans =="B" or ans =='b':
  print("CONGURALTION YOU WIN 50000 NOW MOVE TO NEXT QUESTION.")
  money = 50000
else :
    print("BETTER LUCK NEXT TYM ")
    print("NOW YOU WIN ONLY",money )
    exit()

# SAWAL-3
print("\nsawal 1 APKE SCREEN PE 75000 , HAZAR RUPE KE LEYAH")
print(Question[2])
print(option[2])
ans  =input("ENTER THE ANSWER A/B/C/D:")
if ans =="C" or ans =='c':
  print("CONGURALTION YOU WIN 75000 ,NOW MOVE TO NEXT QUESTION.")
  money = 75000
else :
    print("BETTER LUCK NEXT TYM ")
    print("NOW YOU WIN ONLY",money )
    exit()

# SAWAL-4
print("\nsawal 4 APKE SCREEN PE 100000 HAZAR RUPE KE LEYAH")
print(Question[3])
print(option[3])
ans  = input("ENTER THE ANSWER A/B/C/D :")
if ans =="C" or ans =='c':
  print("CONGURALTION YOU WIN 100000 NOW MOVE TO NEXT QUESTION.")
  money = 100000
else :
    print("BETTER LUCK NEXT TYM ")
    print("NOW YOU WIN ONLY",money )
    exit()

# SAWAL-5
print("\nsawal 5 APKE SCREEN PE 150000 HAZAR RUPE KE LEYAH")
print(Question[4])
print(option[4])
ans  = input("ENTER THE ANSWER A/B/C/D :")
if ans =="A" or ans =='a':
  print("CONGURALTION YOU WIN 150000 NOW MOVE TO NEXT QUESTION.")
  money =150000
else :
    print("BETTER LUCK NEXT TYM ")
    print("NOW YOU WIN ONLY",money )
    exit()
    
print("----------------------------------")
print("----------------------------------")
print(">>>>>>>>>>>>>>>>")
print("YOU WIN KAUN BANEGA CAROR PATI")
print("NOW YOU WIN 150000 RUPEES")
print("YOU HAVE TO HOME SUCCESSFULL",money ,"RUPEES")

    
