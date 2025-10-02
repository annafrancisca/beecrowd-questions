i = 0

while i <= 2:
    for j in range(1, 4):
        jfinal = j + i
        #formata removendo o .0 se tiver
        i_str = f"{i:.1f}".replace('.0', '') #formata c 1 casa decimal
        j_str = f"{jfinal:.1f}".replace('.0', '')
        print(f"I={i_str} J={j_str}") # tira o .0 se tiver
    i += 0.2