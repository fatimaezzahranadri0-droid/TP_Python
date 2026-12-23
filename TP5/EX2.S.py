ID = ["EQ001", "EQ002", "EQ003", "EQ002",
      "EQ004", "EQ001", "EQ005", "EQ003"]

ensemble = set(ID)

print(ensemble)
print(len(ensemble))

print(len(ID))
print(len(ensemble))

for x in ensemble:
    if ID.count(x) > 1:
        print(x)