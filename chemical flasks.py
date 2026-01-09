from bstacks import BoundedStack
from bqueue import BoundedQueue

Chemical_Units = 3

def display(flasks):
    max_flasks_per_row = 4
    max_items_per_flask = 4
    
    print("\033c")  # ANSI escape command to clear the screen
    
    print("\033[0;37mMagical Flask Game\033[0m")  # ANSI escape command for white color
    print("\033[0;37mSelect Source Flask: \033[0m", end="")  # ANSI escape command for white color
    print("\033[0;31m", end="")  # ANSI escape command for red color
    source_flask = input()
    print("\033[0m", end="")  # Reset color
    
    print("\033[0;37mSelect Destination Flask: \033[0m", end="")  # ANSI escape command for white color
    print("\033[0;32m", end="")  # ANSI escape command for green color
    destination_flask = input()
    print("\033[0m", end="")  # Reset color
    
    print()  # Empty line after inputs
    
    for i in range(max_items_per_flask - 1, -1, -1):  # Iterate from max_items_per_flask - 1 to 0
        for j in range(max_flasks_per_row):
            if j < len(flasks):
                if check_items_same(flasks[j]):
                    print("+--+", end="  ")
                elif len(flasks[j].stack) - 1 - i >= 0:
                    print("|" + flasks[j].stack[-(len(flasks[j].stack) - i)] + "| ", end=" ")  # Print the last item first
                else:
                    print("|" + "  " + "| ", end=" ")
            else:
                print("|"+ "  "+ "|", end=" ")
        print()
    
    for i in range(max_flasks_per_row):
        if i == 0 or i == 1 or i == 2:
            print("+--+", end="  ") 
        else:
            print("+--+", end="\n") 
    for i in range(max_flasks_per_row):
        if i < len(flasks):
            if i == 0:
                print(f"  {i + 1}", end="")
            else:
                print(f"     {i + 1}", end="")
        else:
            print("     ", end="")
    print("\n")
    
def check_for_win(flasks):
    matching_flasks = 0
    
    for flask in flasks:
        if len(flask.stack) == 3:
            items = flask.stack[:3]  # Get the top 3 items
            if all(item == items[0] for item in items):  # Check if all items match
                matching_flasks += 1
    
    return matching_flasks

def check_items_same(flask):
    lenflask = flask.size
    if lenflask == 3:
        first_item = flask[0]
        return True if all(item == first_item for item in flask) else False

    
def main():
    
    with open("text.txt", "r") as file:
        number = file.readline()
        numflasks, numchems = int(number[0]), int(number[2])
        file = file.readlines()
        
        flasks = [BoundedStack(4) for _ in range(numflasks)]
        chemicals_queue = BoundedQueue(4)
        
        for line in file:
            line = line.strip()
            if line[1] == 'F':
                num, flask_num = int(line[0]), int(line[2])
                flask_num -= 1
                for _ in range(num):
                    chemical = chemicals_queue.dequeue()
                    if chemical:
                        flasks[flask_num].push(chemical)
                    else:
                        break
            else:
                chemical = line 
                if not chemicals_queue.isFull():
                    chemicals_queue.enqueue(chemical)
        display(flasks)
                    
            
        win = False    
        while not win:
            source_flask1 = input("Enter source_flask: ")
            if source_flask1.lower() == 'exit':
                break           
            if not source_flask1.isdigit():
                print("Invalid input. Try again.")
                continue
                
            destination_flask1 = input("Enter destination flask: ")
            if destination_flask1.lower() == 'exit':
                break
            if not destination_flask1.isdigit():
                print("Invalid input. Try again.")
                continue    
            
            source_flask = int(source_flask1) - 1
            destination_flask = int(destination_flask1) - 1
            
            
            if source_flask < 0 or source_flask > numflasks:
                print("Invalid input. Try again.")
                continue
            if destination_flask < 0 or destination_flask > numflasks:
                print("Invalid input. Try again.")
                continue
            if flasks[source_flask].isEmpty():
                print("Cannot pour from that flask. Try again.")
                continue
            if flasks[destination_flask].isFull():
                print("Cannot pour into that flask. Try again.")
                continue            
                    
            if source_flask >= 0 and source_flask <= numflasks and destination_flask > 0 and destination_flask <= numflasks:
                if check_items_same(flasks[destination_flask]):
                    print("Cannot pour into this flask. Try again.")
                    continue                
                item = flasks[source_flask].pop()
                flasks[destination_flask].push(item)
                display(flasks)
            
            match = check_for_win(flasks)
            if match == 3:
                print("Congratulations! Three items in a flask match. You win!")
                win = True
                
        
        
if __name__ == "__main__":
        main()  
