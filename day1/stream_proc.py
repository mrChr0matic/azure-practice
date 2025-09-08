import time

def read_stream(filename="stream_orders.txt"):
    with open(filename, "r") as f:
        # move to end of file
        f.seek(0,2)
        while True:
            line = f.readline()
            if not line:
                time.sleep(1)  # wait for new data
                continue
            yield line.strip()

print("Listening to stream...")
for order in read_stream():
    order_id, ts, cust, amt = order.split(",")
    print(f"Real-time order: {cust} bought worth ${amt} at {ts}")
