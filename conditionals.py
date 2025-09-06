def main():
    score = 0
    first = input("What's the capital of the United States? ").strip().lower()
    if first == "washington":
        score += 1
        print("Correct!")
    else:
        print("Not quite.")

    second = input("How many countries are in the world? ").strip().lower()
    if second == "195":
        score += 1
        print("Correct!")
    else:
        print("Not quite.")

    third = input("What is the largest ocean in the world? ").strip().lower()
    if third == "pacific ocean":
        score += 1
        print("Correct!")
    else:
        print("Not quite.")

    print(f"Your score is: {score} out of 3.")
    
main()