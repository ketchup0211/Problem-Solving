def solution(money):
    COST_ICE_AMERICANO = 5500
    
    return [money//COST_ICE_AMERICANO, money % COST_ICE_AMERICANO]