def calculate_average(*args):
    if not args:
        return 0.00
    average = sum(args) / len(args)
    return round(average, 2)

# Example usage
if __name__ == "__main__":
    # Input as space-separated numbers
    input_values = input()  # Example: 2 5
    numbers = list(map(float, input_values.split()))

    avg = calculate_average(*numbers)
    print(f"{avg:.2f}")
