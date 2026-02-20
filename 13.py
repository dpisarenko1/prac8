def lucky_ticket(ticket):
    #checking the parity of the ticket length
    if len(ticket) % 2 != 0:
        return False
    sum_first = sum(int(i) for i in ticket[:len(ticket)//2])
    sum_second = sum(int(i) for i in ticket[len(ticket)//2:])
    #checking the equality of the sums of the halves
    if sum_first != sum_second:
        return False
    return True

count = 0
#checking whether a ticket is lucky or not and displaying its number
while True:
    our_ticket = input()
    count += 1
    if lucky_ticket(our_ticket):
        print(count)
        break