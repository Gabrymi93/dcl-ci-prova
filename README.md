# dcl-ci-prova

Repository di prova per la CI di data-explorer (U-02, platform-prototype#4,
commento 7465686231). Nessun segreto, nessuna credenziale, nessun dato.

Prove (una run ciascuna):

- T1: `integration` non necessario (skipped): soddisfa il check obbligatorio?
- T2: `integration` eseguito e verde; `npm rebuild` nel namespace senza rete.
- T3: `classify` fallisce: la PR resta bloccata?
- T4: PR da fork: `integration` rosso prima del checkout; SHA dei check e del checkout.
- T5: il maintainer spinge lo stesso commit su `ci/fork-pr-<n>` e avvia il workflow:
  il nuovo `integration` sblocca la PR da fork?

`ci-test/scenario` sceglie l'esito di `classify`: `skip`, `run` o `fail`.
