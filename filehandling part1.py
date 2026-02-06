f = open("data.txt", "r")

print(f.read())      # Read entire file

f.seek(0)
print(f.readline()) # Read one line

f.seek(0)
print(f.readlines())# Read all lines as list

f.close()
