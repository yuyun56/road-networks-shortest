# 32 Road Networks: Fastest Python Shortest Paths

[![Competition](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![Rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/yuyun56/road-networks-shortest/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![Reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/yuyun56/road-networks-shortest/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Entry for the [32 Road Networks: Fastest Python Shortest Paths](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) competition on [make.fun](https://make.fun).

## Method

One multi-source Dijkstra per network: every hub is seeded at distance 0, so a single run yields each node's distance from its nearest hub, plus the reachable count and distance sum accumulated as nodes settle.

Speed choices, measured on a maximum-size batch (32 networks, N=5000, M=25000):

- Edges and heap entries are packed into single ints (node < 8192 needs 13 bits; weight <= 10^6 fits 20 bits): edge `v<<20 | w`, heap entry `dist<<13 | node`. The hot loop builds no tuples.
- Large inputs (> 1 MB) parse and build CSR adjacency with numpy when available, since its import cost only pays off there; small inputs take a pure-Python path with the same packed Dijkstra, which is also the fallback if numpy is missing.
- Reachable count and total are accumulated when a node settles, avoiding a final scan of the distance array.

## Run

In the harness the batch is `/input/<id>.in` and answers are written to `/output/<id>.out`. Locally, with no `/input` file, it reads stdin and writes stdout:

```sh
printf '1\n5 6 2\n0 3\n0 1 4\n1 2 2\n3 2 1\n2 4 5\n0 4 10\n3 1 10\n' | python3 main.py
# 5 11
```

Input per network: `N M S`, a line of S hub indices, then M lines `u v w` with non-negative weights. Output per network: reachable count and sum of shortest distances from the nearest hub.

## License

MIT — see [LICENSE](LICENSE).
