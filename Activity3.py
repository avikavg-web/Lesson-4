math = int(input("What did you get on your math exam?"))
science = int(input("What did you get on your science exam?"))
english = int(input("What did you get on your english exam?"))
SS = int(input("What did you get on your social studies quiz?"))

avgmark = math + science + english + SS
avgmarkper = (avgmark / 400)*100

print("Your average percent score was", avgmarkper)