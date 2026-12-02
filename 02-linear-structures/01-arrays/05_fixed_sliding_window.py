# fixed-size sliding window: as here we are looking for the best total of chocolates in a fixed-size window of prices
def best_chocolates(prices, window_size):
    current_total = sum(prices[0:window_size])
    best_total = current_total

    print(f"Window 1: {prices[0: window_size]} = {current_total}")

    for i in range(window_size, len(prices)):
        left_chocolate = prices[i - window_size]
        right_chocolate = prices[i]

        current_total = current_total - left_chocolate + right_chocolate
        window = prices[i - window_size + 1: i + 1]
        print(f"Window: {window} = {current_total}")

        if current_total > best_total:
            best_total = current_total

    return best_total

prices = [2, 6, 4, 8, 9, 10, 3, 1, 7]
print(f"Best total: {best_chocolates(prices, 3)}")

"""
logic:
e.g., a group of 3 is needed then,
g2 total = g1 total - left removed value + right added value
g3 total = g2 total - left removed value + right added value
...
until the target is reached
"""