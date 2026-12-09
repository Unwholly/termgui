class TCPSegment:
    def __init__(self):
        self.saddress = 0 # 32-bit
        self.daddress = 0 # 32-bit
        self.tcplength = 0 # 16-bit, measure of the combined length, in bytes, of the below fields (including data)

        self.sport = 0 # 16-bit
        self.dport = 0 # 16-bit

        self.seqnum = 0 # 32-bit sequence number
        self.acknum = 0 # 32-bit acknowledgement number (when ACK is set)

        self.doffset = 0 # 4-bit size (*16 bits) of TCP header. Currently always 7 (112 bits, 14 bytes)
        self.rsrvd = 0 # 4 bits, should always be 0, and ignored.
        
        # flags
        self.ACK = 0
        self.SYN = 0
        self.RST = 0
        self.FIN = 0
        # other 4 flags are set to 0

        # self.checksum = 0 # 16-bit

        self.data = []

    