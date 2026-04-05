from scapy.all import * import matplotlib.pyplot as plt 
 
packets = rdpcap("lab_capture.pcapng") 
 
# Graph 1: All Packets 
plt.hist([p.time for p in packets], bins=50) 
plt.title("All Packets over Time") 
plt.xlabel("Time") 
plt.ylabel("Packets") 
plt.show() 
 
# Graph 2: TCP Traffic 
tcp_packets = [p for p in packets if TCP in p] 
plt.hist([p.time for p in tcp_packets], bins=50) 
plt.title("TCP Traffic") plt.show() 
 
# Graph 3: UDP Traffic 
udp_packets = [p for p in packets if UDP in p] 
plt.hist([p.time for p in udp_packets], bins=50) 
plt.title("UDP Traffic") plt.show() 
 
# Graph 4: HTTP/HTTPS Traffic http_packets = [ p for p in packets if TCP in p and (p[TCP].sport in [80,443] or p[TCP].dport in [80,443]) ] 
plt.hist([p.time for p in http_packets], bins=50) 
plt.title("HTTP/HTTPS Traffic") 
plt.show() 
 
# Graph 5: ICMP Traffic 
icmp_packets = [p for p in packets if ICMP in p] 
plt.hist([p.time for p in icmp_packets], bins=50) 
plt.title("ICMP Traffic") 
plt.show() 
 
 
