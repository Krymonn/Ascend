

def sprint(dt):
    from player.playercache import cache
    if cache.regainingSprint and cache.sprinttime<cache.sprintmax: #if odnawia sie sprint i ilosc jest mniejsza od maksa
        cache.sprinttime += dt
    elif cache.sprinting==False and cache.regainingSprint==False: # if nie sprintuje i nie odnawia sprintu
        cache.sprintpause+=dt
    elif cache.regainingSprint and cache.sprinttime>cache.sprintmax: # if odnawia sprint i sprint jest wiekszy od sprintmad
        cache.sprinttime=cache.sprintmax
    elif cache.sprinting: # if sprintuje
        cache.sprinttime -= dt*1.7
    if cache.sprinttime<=0 and cache.sprinting: # if sprint < i sprintuje
        cache.sprinting=False
        cache.sprinttime=0
    if cache.sprintpause >= cache.sprintpausetime and cache.regainingSprint==False: # jezeli sprintpause jest osiagniete i sprint = 0
        cache.regainingSprint=True