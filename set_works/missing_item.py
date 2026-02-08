ware_house = {"laptop","mouse","key-board","wifi-adaptor","mic","speaker","projector"}

actual_item = {"laptop","mouse","key-board"}

# missing_items

missing_items = ware_house.difference(actual_item)

print(missing_items)