questions=[["who is akshaya?","actor","student","multitalented","dancer",3]]
for question in questions:
    print(question[0])
    print(f"1.{question[1]}")
    print(f"2.{question[2]}")
    print(f"3.{question[3]}")
    print(f"4.{question[4]}")
    a=input("enter ur answer")
    if(question[5]==int(a)):
        print("correct answer")
    else:
        print(f"incrct,corrct ans is {question[5]}")
        print("btr luck next time")
        break
