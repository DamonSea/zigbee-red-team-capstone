# GNU Radio flow graphs

`transceiver_oqpsk.grc` is the IEEE 802.15.4 OQPSK transceiver flow graph used in the project. It receives on the ADALM-Pluto SDR, runs the OQPSK PHY, and feeds decoded frames to the Wireshark connector and a pcap file for analysis. It also holds the Seq Strobe block that builds the data flood, which increments the MAC sequence number on every frame and recomputes the FCS so each frame is accepted as new.

![GNU Radio flow graph](transceiver_flowgraph.png)

Open the .grc in GNU Radio Companion 3.10 to view or run it.
