# Build notes — Melody in Frame

Melody source: SYMPHONY Prelude derives the 8 notes from the wallet
address alone (keccak256 of the address bytes, mapped onto the
C-major pentatonic scale). For the Agentic Wallet
0x5892606Efb9D8cAd0dDd7CFBD37e1e4C842CaCD4 (holder of kiowayyy.ai):
A5 E4 A5 C4 D4 G5 A4 D5 with beats 0.5 1 0.5 1 0.5 0.5 0.5 1.

Registration: register() on PreludeRegistry
0xeA2FC84d8B87cB8CbCd27bda65761625BB7dB678 (BSC), tx
0x3c839fec13c3fc7ba8e3a49b0920faf642da4faca21b45764c839ecdf38050ad —
Prelude Pass #550, so the Melody No. shown is 550.

Design: a framed Your Melody card — staff with true-pitch note heads
and flags for the half-beat notes, large note names and beat labels
under the staff, Melody No. large beneath. Pure PIL, deterministic:
two runs byte-identical (sha256 checked), 1024x768, ~40 KB.
