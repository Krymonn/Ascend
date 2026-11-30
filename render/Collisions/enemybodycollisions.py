from player import playercache
from player import stats
from enemies.enemies import enemies

def enemyBodyCol(player, enemycolliders):
    for i in range(len(enemycolliders)):
        if(player.colliderect(enemycolliders[i])):
            defense = (stats.Player.defense+20)/20
            if playercache.cache.ticktime>(1000/playercache.cache.hitspertick):
                playercache.cache.ticktime=0
                playercache.cache.damagethistick += enemies.enemies[i].bodyDamage   
                stats.Player.health -= enemies.enemies[i].bodyDamage/defense  
            elif(playercache.cache.damagethistick<enemies.enemies[i].bodyDamage):
                playercache.cache.damagethistick += enemies.enemies[i].bodyDamage - playercache.cache.damagethistick
                stats.Player.health -= enemies.enemies[i].bodyDamage - playercache.cache.damagethistick/defense  

        
        
