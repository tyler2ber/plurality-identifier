
groups = [] # contains: {name: ?, total: ?, percent: ?}


# GROUPS
with open("files/data.csv", "r") as file:

    file_content = file.read()

    filecontent_split = file_content.split("\n")
    filecontent_split = filecontent_split[1:len(filecontent_split)]

    for item in filecontent_split:

        name = item.split(",")[0] # name
        total = int(item.split(",")[1]) # total
        percent = -1

        groups.append({"name": name, "total": total, "percent": percent})

groups_total = 0
for group in groups:
    groups_total += group["total"]
for group in groups:
    group["percent"] = round((group["total"] / groups_total) * 100) # percent


print("\n---- PLURALITY IDENTIFIER ---\n")

# GROUPS: THE MOST
group_with_most = ["-1", -1] # contains: [name, total]
for group in groups:
    if group_with_most[0] == "-1" or group["total"] >= group_with_most[1]:
        group_with_most = [group["name"], group["total"]]
group_with_most_percent = round(group_with_most[1]/groups_total*100)
print(f"group_with_most: {group_with_most[0]} w/ {group_with_most[1]:,} at {group_with_most_percent}%")
# GROUPS: THE MAJORITY
if group_with_most_percent > 50:
    print(f"====> MAJORITY FOUND! {group_with_most[0]} w/ {group_with_most[1]:,} at {group_with_most_percent}%\n")
else:
    # GROUPS: THE PLURALITY
    print("====> no majority found...")
    group_with_plurality = ["-1", -1] # contains: [name, percent]
    for group in groups:
        if group_with_plurality[0] == "-1" or group["percent"] >= group_with_plurality[1]:
            group_with_plurality = [group["name"], group["percent"]]
    print(f"====> plurality: {group_with_plurality[0]}'s {group_with_plurality[1]}% vs. {[othergroup['percent'] for othergroup in groups if othergroup['name'] != group_with_plurality[0]]}\n")