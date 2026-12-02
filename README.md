# Checkers Engine Ceheng

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=checkers-engine-ceheng)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zp1206849221-sketch/checkers-engine-ceheng/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=checkers-engine-ceheng)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zp1206849221-sketch/checkers-engine-ceheng/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=checkers-engine-ceheng)

An English draughts engine in a single Python file (`main.py`, 3,845 bytes as committed, stdlib only, reads no other file). Bitboard move generation over the 32 dark squares, negamax alpha-beta with a transposition table, killer/history move ordering, capture extensions (captures are compulsory), and iterative deepening under a fixed node budget — never a clock — so games replay move-for-move. The 40-plies-without-a-capture and 400-ply draws are modelled in the search.

The committed file carries the engine as a zlib-compressed, base85-encoded payload (the bounty rules explicitly allow this; the payload and the unpacker both count toward the 4 KB cap) which unpacks and runs itself.

Local practice trials (24 games each against the kit's adaptive house ladder): 3 won / 17 drawn / 4 lost, 3 won / 16 drawn / 5 lost, and 5 won / 14 drawn / 5 lost, playing mostly at the ladder's depth-8 to nodes-125k levels (ratings 1235–1385), using about 165–185 of the 360 seconds of trial thinking clock per trial.
