
def get_input(question,options):
    while True:
        ans = input(question).lower()
        if ans in options:
            return ans
        else:
            print(f"Please enter one of these : {options}")

print("AI Agent is started...")

mood  = get_input("how was your mood today :",["good","bad"])
productivity = get_input("were you productive today :",["yes","no"])
energy = get_input("what was your energy level :",["high","low"])

score = 0

if mood == "good":
    score+=1
if productivity == "yes":
    score+=1
if energy == "high":
    score+=1

print("\n Result :\n") 

if score == 3:
    print("magnificent day ! you perfom very well today")
elif score ==2:
    print("good day !you are doing nice")
elif score == 1:
    print("ordinary day ! you should work on yourself")
else:
    print("Low day you need  proper rest and improvement")            

print(f'day score : {score}/3')            