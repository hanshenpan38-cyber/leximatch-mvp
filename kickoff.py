import json

# 1. Ask for user input
project_title = input("What is your project title? ")
project_signal = input("What is your main signal? ")
expected_output = input("What do you want the webpage to generate? ")

# 2. Organize the input as structured data
project_data = {
    "title": project_title,
    "signal": project_signal,
    "expected_output": expected_output,
    "prototype_stage": "week2 kickoff"
}

# 3. Write a JSON file
with open("project_data.json", "w", encoding="utf-8") as json_file:
    json.dump(project_data, json_file, ensure_ascii=False, indent=4)

# 4. Write a TXT file
with open("project_summary.txt", "w", encoding="utf-8") as txt_file:
    txt_file.write("Project Title: " + project_title + "\n")
    txt_file.write("Main Signal: " + project_signal + "\n")
    txt_file.write("Expected Web Output: " + expected_output + "\n")

print("Done. Your JSON and TXT files have been generated.")