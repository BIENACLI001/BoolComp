# ite color")
# else:
#     print ("Red is your favorite color")
#
#     age= int(input ("Enter your age: "))
#
# if age >= 18:
#     print ("You are old enough to vote")
# else:
#     print ("You are not old enough tage= int(input ("Enter your age: "))
#
# # = : assignment operator. it assigns to variables . like age= 16
#
# # = = : equality operator . it gives usn true if  the left is equal to the right
# # age= 16
# # age==16  return True
# # age==17  return false
#
# if age ==16:
#     print ("You are 16 years old")
# else:
#     print ("You are not 16 years old") # else block
#
#     if age == 17:
#         print("You are 17 years old")
#         print(" Congratulation !")
#
# favorite_color = input("Enter your favorite color: ")
#
# if favorite_color == "red":
#     print("Red is your favorite color")
# else:
#     print("Red is not your favorite color")
#
# # comparison operators
# # != not equal
# # >  Greater than or equal to
# # <= less than or equal to
#
# if favorite_color != "red":
#     print("Red is not your favoro vote")
#
# # comparison operators take two things and returnn a True or False (boolean)
#
# # Logical operators . take two booleans and return a True


# SELF-GUIDED COMPONENT (20 minutes - Independent work)

print("CHALLENGE 1: GRADE CALCULATOR")
print("-" * 40)
print("Create a program that determines letter grades based on a numerical score.")
print("Grading Scale:")
print("  A: 90 or above")
print("  B: 80-89")
print("  C: 70-79")
print("  F: below 70")
print()


grade = 85
# TODO: Write an if statement to check if grade >= 90, print "You got an A!"
if grade >= 90:
    print ("You got a A !")
# TODO: Add an else statement
else:
    if grade >= 76:
        print("You got a B!")
    else:
        if grade >= 70:
            print("You got a C!")
        else:
            print("You got a F!")





# TODO: Test your code with different grade values: 95, 83, 76, 65
