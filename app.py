import json

from sns_publisher import publish_to_sns    
def main():
    while True:
        try:
            op1 = int(input("Enter first number: "))
            op2 = int(input("Enter second number: "))
        except  KeyboardInterrupt:
            print("\nbye")
            break
        except ValueError:
            print("Invalid input. Please enter valid integers.")
            continue
        message = json.dumps({"op1": op1, "op2": op2})
        publish_to_sns( message)
if __name__ == "__main__":    main()        