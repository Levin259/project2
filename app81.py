def onetime(n):
    iteration=0
    for i in range(1, n+1):
        iteration+=1
    print("when n is", n,"iteration=", iteration)

onetime(10)
onetime(20)
onetime(42)

print("\nwith every 'n' the time taken and iteration will increase linearly ")