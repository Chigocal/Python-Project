print('Welcome to the tip calculator!')
bill=float(input('What was the total bill? $'))
tip=int(input('How much tip would you like to give? 10, 12,or 15?'))
people=int(input('How many people to split the bill?'))
solve =(bill+(tip/100)*bill)/people
ans= round(solve,2)
print(f'Each person should pay: ${ans}')