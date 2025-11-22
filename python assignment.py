guest = ["Irini","Albert","Stercy","Bless"]
for persons in guest:
    print(f"Dear {persons}, you have been invited to a dinner")
    cannot_make_it = "Stercy"
    print(f"\n Unfortunately,{cannot_make_it} can't make the dinner")
    guest [2] = " Brice"
    for person in guest:
        print(f"Dear {persons}, you have been invited to a dinner.")
    guest=["irini","albert","stercy","bless"]
    print("Good news!i found a bigger dinner table" )
    guest.insert(0,"grace")
    guest.insert(2, "jude")
    guest.append("grace")
    for persons in guest:
        print(f"Dear{persons}, you have been invited to a dinner")
        places=["korea","france","USA","dubai","canada"]
        print("original:",places)
        print("still original:",places)
        print("Alphabetical:",sorted (places))
        print("reverse alphabetical:",sorted(places,reverse=True))
        print("still original:",places)
        places.reverse()
        print("back to original",places)
        places.sort()
        print("sorted:",places)
        places.sort(reverse=True)
        print("sorted reverse:",places)


