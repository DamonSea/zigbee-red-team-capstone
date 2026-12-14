# GNU Radio flow graphs

## Transceiver and data flood

`transceiver_oqpsk.grc` is the IEEE 802.15.4 OQPSK transceiver flow graph used in the project. It receives on the ADALM-Pluto SDR, runs the OQPSK PHY, and feeds decoded frames to the Wireshark connector and a pcap file for analysis. It also holds the Seq Strobe block that builds the data flood, which increments the MAC sequence number on every frame and recomputes the FCS so each frame is accepted as new.

![Transceiver and data flood flow graph](transceiver_flowgraph.png)

Open the .grc in GNU Radio Companion 3.10 to view or run it.

## PHY jammer

`jammer.grc` is a Fast Noise Source generating Gaussian noise straight into the PlutoSDR Sink, tuned to the target channel at 2.475 GHz. Running two of these from separate SDRs placed at the router produced the 82 percent throughput drop.

![PHY jammer flow graph](jammer_flowgraph.png)

Open the .grc in GNU Radio Companion 3.10 to view or run it.
