
groups = {}

with open("files/data.csv", "r") as file:

    file_content = file.read()

    filecontent_split = file_content.split("\n")
    filecontent_split = filecontent_split[1:len(filecontent_split)]
    for item in filecontent_split:
        groups[item.split(",")[0]] = item.split(",")[1] # groups += "name: total"


print("\n---- PLURALITY IDENTIFIER ---\n")

group_with_most = "-1"
total = 0
for group in groups:
    print(f"{group}: {groups[group]}")
    if group_with_most == "-1" or groups[group] > groups[group_with_most]:
        group_with_most = group
    total += int(groups[group])

print(f"\ngroup_with_most: {group_with_most} w/ {int(groups[group_with_most]):,} at {round((int(groups[group_with_most])/total)*100)}%\n")