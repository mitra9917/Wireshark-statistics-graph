from scapy.all import * 
 
packets = rdpcap("lab_capture.pcapng") 
 
total_packets = len(packets) 
total_data_size = sum(len(p) for p in packets) 
header_size = sum(len(p) - len(p.payload) for p in packets) 
 
print("Total number of packets:", total_packets) print("Size of data (bytes):", total_data_size) print("Size of headers (bytes):", header_size) 
 
