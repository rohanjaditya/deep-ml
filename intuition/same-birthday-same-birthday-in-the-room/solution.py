def chance_shared(people, days):
    # people: how many people are in the room
    # days: how many equally likely birthdays there are (365 on Earth)
    # return the chance, from 0 to 1, that at least two of them share a birthday
    from functools import reduce
    return 1 - reduce(lambda a, b: a*b, range(days, days-people, -1), 1) / days ** people
