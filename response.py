from validator_collection import checkers

def main():
    print(validate(input("What's your email address: ")))

def validate(s):
    #is_email returns Ture if valid, else False
    if checkers.is_email(s):
        return "Valid"
    else:
        return "Invalid"

if __name__ == "__main__":
    main()
#Alt program. Uses 8 lines instead of 13
# import validators
# def main():
#     if validators.email(input("What's your email address? ")):
#         print("Valid")
#     else:
#         print("Invalid")

# if __name__ == "__main__":
#     main()
