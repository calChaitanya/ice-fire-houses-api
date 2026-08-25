from pathlib import Path

from api_client import get_all_data


OUTPUT_FILE = Path("output/houses.txt")


def process_houses():
    """
    Fetch all houses, sort them alphabetically
    and write house name and region to a text file.
    """

    houses = get_all_data("houses")

    if not houses:
        print("No house data was retrieved.")
        return

    house_data = []

    for house in houses:
        name = house.get("name", "Unknown")
        region = house.get("region", "Unknown")

        house_data.append((name, region))

    # Sort houses alphabetically by house name
    house_data.sort(key=lambda item: item[0].lower())

    # Create output directory if it doesn't exist
    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        for name, region in house_data:
            file.write(
                f"{name} - {region}\n"
            )

    print("=" * 50)
    print("Q1 COMPLETED SUCCESSFULLY")
    print("=" * 50)
    print(f"Total houses: {len(house_data)}")
    print(f"Output file: {OUTPUT_FILE}")


if __name__ == "__main__":
    process_houses()