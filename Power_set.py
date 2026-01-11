def power_set(my_set):
    n = len(my_set)
    power_set_size = 1 << n
    
    print("Power Set:")
    power_set = []
    for counter in range(power_set_size):
        subset  = []
        for j in range(n):
            if counter & (1 << j):
                subset.append(my_set[j])
        power_set.append(subset)
    return power_set

my_set = ['a','b','c','d','e','f','g','h','i','j','k','l','m']
print(power_set(my_set))
print(f"The size of power set is: {len(power_set(my_set))}")