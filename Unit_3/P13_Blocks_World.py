def has_cycle(on_relations):
    next_block = {top: bottom for top, bottom in on_relations}
    for block in next_block:
        visited = set()
        current = block
        while current in next_block:
            if current in visited:
                return True
            visited.add(current)
            current = next_block[current]
    return False


def is_valid_state(blocks, on_relations, clear_blocks, table_blocks):
    block_set = set(blocks)
    on_relations = list(on_relations)
    clear_blocks = set(clear_blocks)
    table_blocks = set(table_blocks)

    if len(block_set) != len(blocks):
        return False
    if not clear_blocks <= block_set or not table_blocks <= block_set:
        return False
    if any(top not in block_set or bottom not in block_set or top == bottom
           for top, bottom in on_relations):
        return False

    top_blocks = [top for top, _ in on_relations]
    bottom_blocks = [bottom for _, bottom in on_relations]
    if len(top_blocks) != len(set(top_blocks)):
        return False
    if len(bottom_blocks) != len(set(bottom_blocks)):
        return False
    if set(top_blocks) & table_blocks:
        return False
    if set(top_blocks) | table_blocks != block_set:
        return False
    if clear_blocks != block_set - set(bottom_blocks):
        return False
    return not has_cycle(on_relations)


def main():
    blocks = ["a", "b", "c"]
    valid_state = is_valid_state(
        blocks,
        [("a", "b"), ("b", "c")],
        {"a"},
        {"c"},
    )
    invalid_state = is_valid_state(
        blocks,
        [("a", "b"), ("b", "a")],
        {"c"},
        {"c"},
    )
    print("Valid stacking state:", valid_state)
    print("Invalid stacking state:", invalid_state)


if __name__ == "__main__":
    main()
