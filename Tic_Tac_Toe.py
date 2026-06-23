board=[" "," "," "," "," "," "," "," "," "]

t=0
player=input("select x or o: ")
while t < (len(board)):

    print(board[0:3])
    print(board[3:6])
    print(board[6:9])
    t=t+1

    position=int(input("choose position from 0-8: "))
    
    if board[position]==" ":
        board[position]=player
    else:
        if board[position]!=" ":
            print(f"{position} is taken")
            t=t-1
            if player=="x":
                player="o"
            else:
                player="x"
    if player=="x":
        player="o"
    else:
        player="x"
    if board[0]==board[1]==board[2] !=" ":
        print(f"{board[0]} wins!")
        break
    elif board[3]==board[4]==board[5] !=" ":
        print(f"{board[3]} wins!")
        break
    elif board[6]==board[7]==board[8] !=" ":
        print(f"{board[6]} wins!")
        break
    elif board[0]==board[4]==board[8] !=" ":
        print(f"{board[0]} wins!")
        break
    elif board[0]==board[3]==board[6] !=" ":
        print(f"{board[0]} wins!")
        break
    elif board[1]==board[4]==board[7] !=" ":
        print(f"{board[1]} wins!")
        break
    elif board[2]==board[5]==board[8] !=" ":
        print(f"{board[2]} wins!")
        break
    elif board[2]==board[4]==board[6] !=" ":
        print(f"{board[2]} wins!")
        break



print(board[0:3])
print(board[3:6])
print(board[6:9])