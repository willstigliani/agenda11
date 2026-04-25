from colorama import Fore, Back, Style, init

#Set colorama to automatically turn off styling at the end of every print() statement
init(autoreset=True)

#Definition of the warning levels, corresponding colors and messages
warning_levels = [
    (1, Fore.RED, "critical" ),
    (2, Fore.YELLOW, "low" ),
    (3, Fore.GREEN, "medium" ), 
    (4, Fore.CYAN, "high" ), 
    (5, Fore.BLUE, "very high" ), 
]

#Ask user to input the level of alert
level = int(input("Digite o nível de alerta: "))

#Check the level of alert and print the corresponding color and message
for l, c, m in warning_levels:
    if l == level:
        print(f"{c} The reservatory level is {m}")
        break

#If the level is not valid, print the message
else:
    print("The informed level is not valid")