import alchemy


def ft_alembic_4() -> None:
    print("=== Alembic 4 ===")
    print("Accessing the alchemy module using 'import alchemy'")
    print(f"Testing create_water: {alchemy.create_air()}")
    print("Now show that not all functions can be reached")
    print("This will raise an exception!")
    try:
        print(f"{alchemy.create_earth()}")
    except Exception as e:
        print(f"Testing the hidden create_earth: {e}")


if __name__ == "__main__":
    ft_alembic_4()
