from scapy.all import *
from collections import defaultdict

packets = rdpcap("lab_capture.pcapng")

stats = defaultdict(lambda: {"bytes": 0, "count": 0, "times": []})

for p in packets:
    if IP in p:
        src, dst = p[IP].src, p[IP].dst

        if TCP in p:
            proto = "TCP"
        elif UDP in p:
            proto = "UDP"
        elif ICMP in p:
            proto = "ICMP"
        else:
            proto = "OTHER"

        key = (src, dst, proto)

        stats[key]["bytes"] += len(p)
        stats[key]["count"] += 1
        stats[key]["times"].append(p.time)

max_pair = max(stats.items(), key=lambda x: x[1]["bytes"])
print("Pair with maximum bytes:", max_pair[0], max_pair[1]["bytes"])

print("\nAverage inter-packet time:")
for k, v in stats.items():
    if len(v["times"]) > 1:
        avg = sum(
            v["times"][i + 1] - v["times"][i]
            for i in range(len(v["times"]) - 1)
        ) / (len(v["times"]) - 1)

        print(k, "→", avg)

print("\nTotal packets per pair and protocol:")
for k, v in stats.items():
    print(k, "→", v["count"])
