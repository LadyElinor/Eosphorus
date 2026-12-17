# Exercise · The reply after the backup

A service copies its ledger after sequence 10. The copy records authority generation 4. A client then sends one exact request and loses the reply. The service fails. Its operator restores the copy, advances authority to generation 5 and finds no entry for that request.

Consider two possible histories:

- **A:** no post-cut request reached the service;
- **B:** the generation-4 request was accepted at sequence 11, but that record was not in the copied prefix.

The restored copy, including its archive digest, is identical in A and B.

## Questions

1. Does absence from the copy prove history A?
2. Does advancing to generation 5 prove history A?
3. May a generation-4 credential be used after restoration?
4. Which fields would a later receipt need to bind before it could settle this request's historical disposition?
5. If acceptance is established, what further evidence would show delivery or remedy?

## A bounded answer

The copy alone proves neither A nor B. Advancing the generation retires old authority; it does not decide the past. Keep the request unresolved. Reconcile it against an authenticated receipt bound to the service instance, a sequence after 10, generation 4 and the exact request. Do not treat that receipt as a new permission to act.

The Python exercise can be run with:

```sh
python3 -m unittest tests.test_recovery_horizon -v
```

The example assumes the supplied recovery point and authentication result are trustworthy. It does not model replicated logs, power-loss durability, operator compromise or a real transport.
