# jpm website

Run `./site/build` and `./tests/site` from the jpm checkout on Linux with
the Jihoop revision pinned in `jihoop.lock`. Serve `out/site/dist` at the root of a local static server.
The Pages workflow publishes the same directory under `/jpm/`.

The build queries the checkout's registry in both languages with an isolated
prefix. Each Linux archive includes jpm, the registry, and a private compiler
and standard library built from the Jihoop revision in `jihoop.lock`.
Only the generated install.sh contains archive digests. Run that installer
again to upgrade. It leaves previous versions under `share/jpm/releases`.

The rabbit mark and fonts are shared with the Jihoop projects. Font licenses
are in `public/assets`. The parcel illustration is part of this project.
