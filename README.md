# PhotoLine

[Stable Studionet](https://explorer-studio.genlayer.com/address/0xEb1e2b37F888200EFf3EfE375148e8a478472306) · [Contract](contract.py) · [Cases](cases.json) · [Evidence](network.json)

A tournament can know who advances even when the exact finish order is unresolved. PhotoLine takes independent pairwise statements and reports which racers qualify in every consistent ordering. Use it as an advancement check before requesting another camera angle.

## Judge interface

Use 2–9 distinct ASCII alphabetic racer names (up to 16 letters), a cut from 1 to field size minus one and 1–14 public notes of at most 100 trimmed characters. Each note must name both racers as separate words. Write one strict finish comparison per note. Ties, speculation and mid-race observations are unsupported.

Each validator reconstructs the entire ordered list of earlier/later pairs. Both names must occur in the note, and disagreement on even one pair rejects equivalence. Contradictory observations are preserved. For each reachable finisher set the contract counts legal extensions by adding one racer whose predecessors have already arrived. In an acyclic field every reachable prefix extends to a full ordering.

- CONFLICT means there is no complete ordering. Do not award a place.
- REVIEW lists everyone guaranteed to advance and everyone on the boundary.
- DECIDED means all legal orders give the same advancing set.

Split and Clear each allow two orders but only Clear fixes the cut. Dispute is a cycle. The counts are possibilities, not probabilities. Claims are supplied by the caller. The contract neither authenticates judges nor examines race footage. An integrator should pin the authorized owner and reference. The test suite cross-checks 192 cut calculations against permutation enumeration.


## Contract interface

Stable Studionet (61999) · https://studio.genlayer.com/api

`submit(ref, payload)` writes once per sender and reference. Use 1–24 ASCII letters or digits and a JSON string up to 2400 characters. An immutable record appears only after successful execution. Use a fresh reference for a revision. Read `get(owner, ref)` at latest-final. An empty string means no such record. Example for a funded genlayer-js 2.2.1 Studionet client with signing enabled:

```js
const address = "0xEb1e2b37F888200EFf3EfE375148e8a478472306"
const input = {
  "field": [
    "Ada",
    "Bo",
    "Cy"
  ],
  "cut": 2,
  "notes": [
    "Ada finished before Bo.",
    "Cy crossed the finish behind Ada."
  ]
}
const ref = crypto.randomUUID().replaceAll("-", "").slice(0, 18)
const fees = await client.estimateTransactionFees({})
const hash = await client.writeContract({
  address, functionName: "submit", args: [ref, JSON.stringify(input)],
  value: 0n, leaderOnly: false, fees
})
// After checking the receipt as in verify.mjs, use the sender's address.
const raw = await client.readContract({
  address, functionName: "get", args: [owner, ref],
  transactionHashVariant: "latest-final"
})
```

All inputs are public. Contract call value is zero. The protocol requires a test GEN consensus deposit. A finalized transaction can still fail. Require FINALIZED, SUCCESS, MAJORITY_AGREE and a matching readback before using a result.

## Reproduction

Run `python3 test.py` offline for deterministic checks using recorded observations. Run `npm ci` with Node 24 and `npm run verify` for read-only RPC checks of deployment bytes, sender, destination, receipts and finalized state. No signer is required for verification.

Source SHA-256 `e8aeda67651ea2c1c4fa1c668fc03093a87ee689bd1f1e920bb50be3f872aae9`

| Reference | Result | Explorer |
|---|---|---|
| deploy | Deployment | [0xfd1a9e16c2…](https://explorer-studio.genlayer.com/tx/0xfd1a9e16c2c135f2bf87b50a3e29b215149586844b51e4e65b70f5d34f5ee80f) |
| Split | REVIEW | [0x65b4f55c46…](https://explorer-studio.genlayer.com/tx/0x65b4f55c46f0f957d51aa3081cd44f190383516e4affac9678ae05fe334af897) |
| Clear | DECIDED | [0x9c0b761d56…](https://explorer-studio.genlayer.com/tx/0x9c0b761d56be6850e91083af65e69abeaa00813038b3e6a714b725deb35a3dda) |
| Dispute | CONFLICT | [0x7ce1b8038c…](https://explorer-studio.genlayer.com/tx/0x7ce1b8038c345381a206b9c67958392ace3df6269573b1f92462b8992b33ae08) |
