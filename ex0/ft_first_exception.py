def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    test_data = ["25", "abc"]
    print("=== Garden Temperature ===")
    for data in test_data:
        try:
            print(f"Input data is '{data}'")
            print(f"Temperature is now {input_temperature(data)}°C")
        except Exception as e:
            print(f"Caught input_temperature error: {e}")
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
