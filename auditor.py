def check_token(ttl_seconds):
    valid = ttl_seconds > 0
    return {"valid": valid, "ttl": ttl_seconds}

if __name__ == "__main__":
    assert check_token(60)["valid"] is True
    assert check_token(0)["valid"] is False
    assert check_token(-5)["valid"] is False
    print("All token TTL security assertions passed!")
