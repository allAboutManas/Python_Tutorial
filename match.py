color = input("Enter the colour:")


match color:
    case "green":
        print("Go")
    case "yellow":
        print("wait and see")
    case "Green":
        print("Go")
    case _:
        print("you've entered the wrong colorg")           