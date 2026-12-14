# Zigbee Wireless Red Team Capstone

A sanctioned red team assessment of a Zigbee wireless network, built for the Cyber 440 senior capstone at Penn State Abington. The work ran in a closed lab on our own equipment under faculty supervision. The class split into red and blue teams to attack and defend the network, and this repo covers my red team work, moving from passive reconnaissance to active disruption with a software defined radio.

## Overview

Over the project the team went from finding the target network to denying its communication. We captured and decoded live traffic, rebuilt valid 802.15.4 frames from a software defined radio, and ran both a data flood and a physical layer jamming attack. The jam cut the live link by 82 percent.

## Objective and scope

The goal was to measure how well a Zigbee network holds up against a realistic attacker and to hand the findings to the blue team so they could build defenses. Everything ran in a closed lab on our own coordinator, router, and radios, with no connection to any outside network.

## Lab environment

The target was a Zigbee 3.0 network on IEEE 802.15.4 in the 2.4 GHz band, running on channel 25 at 2.475 GHz. It used a coordinator to manage the network and a router that exchanged data with it.

## Tools

- ADALM-Pluto software defined radio for receiving and transmitting on the 802.15.4 band
- GNU Radio for building the receive and attack flow graphs
- Wireshark for decoding captured frames
- XCTU for configuring the XBee radios and running throughput tests
- Python for frame construction and checksum logic

## What we did

### Reconnaissance and SIGINT

We started passive. Using the Pluto SDR we scanned the candidate channels and found the network on channel 25. We captured the live traffic in GNU Radio and decoded it in Wireshark, then read the PAN ID, the coordinator address, and the device roles straight out of the packet fields. None of this needed a key, since that addressing data travels in the clear.

### Packet analysis

Every 802.15.4 frame carries the same structure, a frame control field, a sequence number, the PAN ID and addresses, the payload, and a frame check sequence at the end. We studied the layout closely enough to rebuild frames from the SDR and confirm they matched the real ones, which proved we could speak the protocol correctly.

### Data flood attack

We built valid frames from the SDR with incrementing sequence numbers and correct checksums and injected them onto the channel. The XBee accepted and acknowledged every frame, since it could not tell ours from legitimate traffic. Flooding the channel cut the live link throughput by about 14 percent, capped by serial and protocol limits on a single radio.

![Data flood throughput, clean baseline on top and the degraded rate during the flood below](results/flood_throughput.png)

### PHY jamming attack

For the physical layer attack we transmitted Gaussian noise from the SDR, then scaled up to two radios placed right at the router. This dropped the live link from 8.15 Kbps down to 1.46 Kbps, an 82 percent reduction, with the instantaneous rate repeatedly hitting zero. It never reached a clean zero because Zigbee spreads its signal with DSSS, giving it about 9 dB of processing gain, so a thin trickle always survived.

![Throughput under two jammers, dropping near zero](results/jam_throughput.png)

Together the flood and the jam are the opening moves of a Killer Bee style coordinator takeover, where the real coordinator is knocked offline and the orphaned routers can be lured onto a spoofed one.

## Results

Throughput was measured with the XCTU throughput tool against a clean baseline.

| Attack | Setup | Baseline | During attack | Reduction |
| --- | --- | --- | --- | --- |
| Data flood | Single SDR | clean link | about 14 percent lower | ~14 percent |
| PHY jamming | Two SDRs | 8.15 Kbps | 1.46 Kbps | 82 percent |

## Challenges and problem solving

The single SDR flood took real trial and error before it worked.

- At first only the first packet got through, because the MAC layer filters duplicates by sequence number. We incremented the sequence number on every frame so each one looked unique.
- Frames with wrong checksums were dropped, so we recomputed the frame check sequence for each frame after changing the sequence number.
- We tuned the transmit timing to find the firing rate that did the most damage without choking the flow graph.
- We padded frames to the maximum 127 bytes so each one took up more airtime.
- We tried running several injectors at once, but they stepped on each other with repeat sequence numbers, so we went back to a single clean stream.
- The single radio capped near 14 percent, which is why we moved to two SDR jamming for the bigger result.

## Repository layout

- `src/` reference Python for the 802.15.4 frame check sequence and frame building
- `flowgraphs/` GNU Radio flow graphs for the receiver and the jammer
- `results/` throughput captures from the XCTU tool

## Skills demonstrated

- Wireless protocol analysis on IEEE 802.15.4 and Zigbee
- Software defined radio capture and transmission with the ADALM-Pluto and GNU Radio
- Packet decoding and field analysis in Wireshark
- Building and validating protocol frames, including checksum logic in Python
- Measuring and documenting attack impact against a baseline
- Working on a red team alongside a blue team in a structured, supervised exercise

## Responsible use

This was controlled lab work on our own equipment, run for a university course under faculty supervision. It is shared to document the security research and should not be used against any network you do not own or have permission to test.
