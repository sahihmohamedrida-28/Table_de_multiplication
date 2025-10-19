with open("Table_de_multiplication.txt", "w") as file:
    for i in range(1, 11):
        file.write(f"La table de multiplication de {i}:\n")
        for j in range(1, 11):
            result = i * j
            file.write(f"{i} * {j} = {result}\n")
        file.write("\n")