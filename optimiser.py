#ROUTE OPTIMISATION

def nearest_neighbour(distances):
    order = [0] # 0 is the starting point

    while len(order) < len(distances):
        current = order[-1] #where we are now
        best = None

        for place in range(len(distances)):
            if place not in order:
                if (best is None or
                        distances[current][place] < distances[current][best]):
                    best = place
        order.append(best)
    return order
