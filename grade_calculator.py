marks=int(input("enter your marks "))

if marks <0 or marks>100:
  print("Invalid marks")
elif marks>=80:
  print("Grade A")
elif marks>=65:
  print("Grade B")
elif marks>=35:
  print("Grade C")
else:
  print("You Failed")
