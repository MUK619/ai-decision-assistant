def get_input(question):
    while True:
        ans = input(question).strip().lower()
        if ans in ['yes', 'no']:
            return ans
        else:
            print("Please enter answer in yes or no only.")

print("=== Data Analyst Career Decision Tree ===")

skills = get_input("Do you know SQL and Excel? (yes/no): ")

if skills == "no":
    print("Build these basic skills first: Learn SQL and Excel.")
else:
    project = get_input("Have you completed any projects? (yes/no): ")

    if project == "no":
        print("Create at least one practical data analysis project.")
    else:
        resume = get_input("Do you have a resume ready? (yes/no): ")

        if resume == "no":
            print("Build a professional resume first.")
        else:
            print("You are ready to apply for Data Analyst jobs.")