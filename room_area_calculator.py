
def calculate_area(length, width):
    """Calculate room area in square meters."""
    return length * width


def main():
    rooms = []

    print("=== ROOM AREA CALCULATOR ===")
    print("Enter room dimensions in meters.")
    print("Type 'done' to finish.\n")

    while True:
        name = input("Room name: ").strip()

        if name.lower() == "done":
            break

        if not name:
            print("Please enter a room name.")
            continue

        try:
            length = float(
                input("Length (m): ").replace(",", ".")
            )
            width = float(
                input("Width (m): ").replace(",", ".")
            )

            if length <= 0 or width <= 0:
                print("Dimensions must be positive.\n")
                continue

            area = calculate_area(length, width)

            rooms.append({
                "name": name,
                "length": length,
                "width": width,
                "area": area
            })

            print(f"Area: {area:.2f} m²\n")

        except ValueError:
            print("Please enter valid numbers.\n")

    if not rooms:
        print("No rooms entered.")
        return

    print("\n=== ROOM SCHEDULE ===")
    print(f"{'Room':<20} {'Area (m²)':>12}")
    print("-" * 34)

    total_area = 0

    for room in rooms:
        print(
            f"{room['name']:<20} "
            f"{room['area']:>12.2f}"
        )
        total_area += room["area"]

    print("-" * 34)
    print(f"{'TOTAL':<20} {total_area:>12.2f} m²")


if __name__ == "__main__":
    main()
