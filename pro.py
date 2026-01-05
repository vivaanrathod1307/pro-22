def square_odd_even(start, end):
    squares = []
    even_squares = []
    odd_squares = []

    # find squares
    for num in range(start, end + 1):
        sq = num * num
        squares.append(sq)

        # filter even and odd squares
        if sq % 2 == 0:
            even_squares.append(sq)
        else:
            odd_squares.append(sq)

    # print results
    print("All square values:", squares)
    print("Even square values:", even_squares)
    print("Odd square values:", odd_squares)


# ---- Main part of the program ----
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

square_odd_even(start, end)
