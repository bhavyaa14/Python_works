orders = ["tea","dosa","tea","ghee-roast","tea","coffee","tea","idly","dosa"]

# {"tea":3,"dosa":2....}

order_count = {o:orders.count(o)for o in orders}

print(order_count)