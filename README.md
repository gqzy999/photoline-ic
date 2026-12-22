# PhotoLine

[Contract](https://explorer-studio.genlayer.com/address/0x579eC925E609bfa6DEbfbD9763eAbf83309b5e84) · [Source](contract.py) · [Records](network.json)

A race organizer needs an advancing set even if the exact finish order is unknown. PhotoLine binds the organizer to a panel before any evidence arrives. No single official can publish the cut, and the organizer cannot rewrite another judge's observations.

## Panel protocol

The organizer opens a heat with 2–9 unique ASCII names, a cut below field size and 3–5 distinct addresses excluding the organizer. The first two judges each submit one bundle of 1–14 explicit finish comparisons. A reserve may add a bundle only in REVIEW. Reports are public and sequential. Each address gets one report per heat.

GenLayer independently interprets each judge's original text. Both names must be present. Equivalence compares transitive closures, so a redundant implied edge cannot change the verdict. A subset dynamic program counts compatible total orders and computes all possible sets at the cut. Only DECIDED exposes a nonempty advance(owner,ref) JSON list. REVIEW leaves the cut locked. CONFLICT means a cycle and freezes the heat. A new heat requires a fresh identifier. A missing judge or exhausted reserve panel can leave a race unresolved.

Heat demonstrates two primary submissions, an unresolved second place, and a reserve decision advancing Ada and Bo. Trial freezes after contradictory reports. Offline tests also compare 192 cut computations against exhaustive permutations.

The panel is chosen by the organizer. Addresses provide attribution, not proof of distinct humans or truthful observations. No camera feed, payouts or identity service are assumed.

## Calling the contract

Stable Studionet 61999 · https://studio.genlayer.com/api

[Examples](cases.json) are ordered triples of signer index, event reference and input. Replace the example addresses throughout when running your own sequence. A reference is unique per sender, 1–24 ASCII alphanumeric characters. Each successful write stores an immutable event. To read the latest state call current with the original creator and opening reference. Event keys use the lowercase sender address, a slash and the case-sensitive reference.

With a funded genlayer-js 2.2.1 client on Studionet:

```js
const address = "0x579eC925E609bfa6DEbfbD9763eAbf83309b5e84"
const [actor, ref, input] = cases[0]
const fees = await client.estimateTransactionFees({})
const hash = await client.writeContract({
  address, functionName: "submit", args: [ref, JSON.stringify(input)],
  value: 0n, leaderOnly: false, fees
})
// Check finality and execution before reading, as in verify.mjs.
const raw = await client.readContract({
  address, functionName: "get", args: [senderAddress, ref],
  transactionHashVariant: "latest-final"
})
```

Inputs are public. The application receives no value. Studionet charges a consensus deposit in test GEN. Use Node 24 with npm ci and npm run verify for read-only checks of deployment bytes, receipts, sender, target and finalized readbacks. Run python3 test.py for offline checks. The recorded scenarios use controlled test signers, not independent human witnesses.

[Earlier deployment](history/v1/network.json) · [Earlier source](history/v1/contract.py). Historical files refer to their own deployment.

## Studionet transactions

| Event | Outcome | Explorer |
|---|---|---|
| deploy | Deployment | [0x655f304ba8…](https://explorer-studio.genlayer.com/tx/0x655f304ba8b110296d2bbb5033c8fbbbe23c3a730d92a824c8a94083ca40750d) |
| Heat | COLLECTING | [0xf7f9311c9c…](https://explorer-studio.genlayer.com/tx/0xf7f9311c9c0c36cead7bdd326aa8507b5e106a4e001985652bbb6789ac7d6005) |
| North | COLLECTING | [0xbf11f9c4e8…](https://explorer-studio.genlayer.com/tx/0xbf11f9c4e8f494ae6db8d401f8ee31ca0ff7b7f0b1cb0c4cb76dead0aebb5258) |
| South | REVIEW | [0x2fbe4a26bd…](https://explorer-studio.genlayer.com/tx/0x2fbe4a26bdec699293f4de17b09e8713dc9eafa0e47b12045b936a137ef3dc02) |
| Reserve | DECIDED | [0x82d49cee03…](https://explorer-studio.genlayer.com/tx/0x82d49cee03dd947830d3962339837c0741e5039b0833d0161fbccce1a72ad14f) |
| Trial | COLLECTING | [0x6a47640a6a…](https://explorer-studio.genlayer.com/tx/0x6a47640a6adc0af3183516546ee912d0cdc5141544dbe956d2269bd589fcd4d1) |
| East | COLLECTING | [0x6465626827…](https://explorer-studio.genlayer.com/tx/0x646562682770eeb0941291b162167c6d4769098b6aec322cb72544ccd6bdce58) |
| West | CONFLICT | [0x8e8fc071ce…](https://explorer-studio.genlayer.com/tx/0x8e8fc071ce112e423aede343acdf5a29fc06da4ffc936daa8e604ad311c690dd) |
