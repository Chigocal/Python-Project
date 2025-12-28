#programming_dictionary = {
#	'Bug':'An error in a program that prevents the program from running as expected.',
#	'Function':'A piece of code that you can easily call over and over.',
#	'Loop':'The act of doing something over and over again.',
#}

#print(programming_dictionary['Bug'])

#capitals = {
#	'France':'Paris',
#	'Germany':'Berlin',
#}

#travel_log = {
#	'France':['Paris','Lille','Dijon'],
#	'Germany':['Stuttgart','Berlin']
##}
#print(travel_log['France'][1])

#nested_list = ['A','B',['C','D']]
#print(nested_list[2][1])

#travel_log = {
#	'France':{
#	'num_times_visited': 8,
#	'cities_visited':['Paris','Lille','Dijon']
#	},
#	'Germany':{
#	'num_times_visited':5,
#	'cities_visited': ['Stuttgart','Berlin']
#	},
#}

#print(travel_log['Germany']['cities_visited'][0])


print('Welcome to the secret auction program!🫶🏻.')
auction_dict = {}
prices = []
names = []
def auction():
	name = input('What is your name?: ').lower()
	bid = int(input('What is your bid?: $'))
	choice = input("Are there any other bidders? Type'yes'or 'no'.\n").lower()
	auction_dict[name] = bid
	
	if choice =='yes':
		print('\n'*100)
		auction()
	elif choice =='no':
		print('\n'*100)
		
		for bids in auction_dict:
			prices.append(auction_dict[bids])
		highest_bid = max(prices)
		
		for bidders in auction_dict:
			names.append(bidders)
			if auction_dict[bidders] == highest_bid:
				highest_bidder = bidders
				print(f'The winner is {highest_bidder} with a bid of  ${highest_bid}')
	else:
			print('Invalid Choice,Try again!')

auction()

