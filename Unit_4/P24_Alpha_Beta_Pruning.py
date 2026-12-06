game_tree = {
    "left": {"left_first": 3, "left_second": 5},
    "right": {"right_first": 2, "right_second": 9},
}


def minimax(node, maximizing, counter):
    counter[0] += 1
    if isinstance(node, int):
        return node
    values = [minimax(child, not maximizing, counter) for child in node.values()]
    return max(values) if maximizing else min(values)


def alpha_beta(node, maximizing, alpha, beta, counter):
    counter[0] += 1
    if isinstance(node, int):
        return node

    if maximizing:
        value = float("-inf")
        for child in node.values():
            value = max(value, alpha_beta(child, False, alpha, beta, counter))
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return value

    value = float("inf")
    for child in node.values():
        value = min(value, alpha_beta(child, True, alpha, beta, counter))
        beta = min(beta, value)
        if alpha >= beta:
            break
    return value


def main():
    minimax_counter = [0]
    alpha_beta_counter = [0]
    minimax_value = minimax(game_tree, True, minimax_counter)
    alpha_beta_value = alpha_beta(
        game_tree, True, float("-inf"), float("inf"), alpha_beta_counter
    )
    print("Min-Max value:", minimax_value)
    print("Min-Max nodes visited:", minimax_counter[0])
    print("Alpha-Beta value:", alpha_beta_value)
    print("Alpha-Beta nodes visited:", alpha_beta_counter[0])


if __name__ == "__main__":
    main()
