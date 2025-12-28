
# try:
#     file = open("a_file.txt")
#     dict = {"key":"value"}
#     print(dict["key"])
# except FileNotFoundError:
#     file = open("a_file.txt", mode="w")
#     file.write("something")
# except KeyError as error_message:
#     print(f"The key {error_message} does not exist")
# else:
#     content = file.read()
#     print(content)
# finally:
#     raise KeyError


height = float(input("Height: "))
weight = float(input("weight: "))

bmi = weight / height ** 2
print(bmi)