def allowance(window, rendered, requested):
    if min(window, rendered, requested) < 0 or rendered > window:
        return None
    return min(window - rendered, requested)


if __name__ == "__main__":
    assert allowance(100,91,20) == 9
    assert allowance(100,101,5) is None
    assert allowance(100,50,5) == 5
    print("All examples passed")
