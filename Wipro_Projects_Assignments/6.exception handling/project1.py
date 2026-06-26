try:
    file_name = input("Enter the file name: ")
    item_count = 0
    free_items = 0
    total_amount = 0
    discount = 0

    with open(file_name, "r") as file:
        for line in file:
            line=line.strip()
            if line=="":    #ignore the blank line
                continue
            parts=line.split()
            if len(parts)!=2:      # Check valid format
                continue
            item_name=parts[0]
            price=parts[1]
            if item_name.lower()=="discount":
                discount=int(price)
            elif price.lower()=="free":
                free_items+=1
            else:
                item_count += 1
                total_amount += int(price)

    final_amount=total_amount-discount

    print("No of items purchased:",item_count)
    print("No of free items:",free_items)
    print("Amount to pay:",total_amount)
    print("Discount given:",discount)
    print("Final amount paid:",final_amount)

except FileNotFoundError:
    print("File not found")
except ValueError:
    print("Invalid data in file")
except Exception as e:
    print("Error:", e)