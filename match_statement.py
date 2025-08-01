value = "b"

match value:
    case "a":
        print("Option A")
    case "b":
        print("Option B")
    case "c":
        print("Option C")
    case _:
        print("Unknown option")
