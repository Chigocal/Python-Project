import pandas

# data = pandas.read_csv("/Users/user/Documents/Coding/Python Project/day_25/2. weather_data.csv")
# print(type(data))
# print(data["temp"])

# data_dict = data.to_dict()

# temp_list = data["temp"].to_list()
# print(data["temp"].mean())
# print(data["temp"].max())

# Get Data in Row
# print(data[data.day == "Monday"])

# print(data[data.temp == data.temp.max()])

# monday = data[data.day == "Monday"]
# monday_temp = monday.temp[0]
# print((monday_temp*9/5 )+32)

# Create a DataFrame feom scratch
# data_dict = {
#     "students": ["Amy", "James", "Angela"],
#     "scores": [76, 56, 65]
# }
# data = pandas.DataFrame(data_dict)
# data.to_csv("./day_25/new_data.csv")

data = pandas.read_csv("/Users/user/Documents/Coding/Python Project/day_25/4. 2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
count_gray = len(data[data["Primary Fur Color"] == "Gray"])
count_black = len(data[data["Primary Fur Color"] == "Black"])
count_red = len(data[data["Primary Fur Color"] == "Cinnamon"])


squirrel_dict = {
    "Fur Color": ["grey", "red", 'black'],
    "Count": [count_gray, count_red, count_black]
}

squirrel_file = pandas.DataFrame(squirrel_dict)
squirrel_file.to_csv("./day_25/squirrel_count.csv")