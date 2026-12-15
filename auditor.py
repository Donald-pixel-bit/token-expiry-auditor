def is_token_valid(ttl_seconds):
    return ttl_seconds > 0

if __name__ == "__main__":
    assert is_token_valid(60) is True
    print("Token audit baseline passed!")
