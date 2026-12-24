# jpm website

Run `jbuild test site` from the jpm checkout on Linux. Serve
`out/site/preview` at the root of a local static server. The preview links
to the published installer, archives and checksums. Only the Pages workflow
builds all four archives and publishes `out/site/dist` under `/jpm/`.

The English and Korean instructions in `home.html` have direct links at
`#linux`, `#macos` and `#windows`. The build uses `jpm --version` for archive
names in both links and commands. Keep the examples in both READMEs in
sync with the copy buttons.

Each archive includes jpm, the registry, the pinned jbuild from the setup
action, and a compiler, standard library and offline documentation from the
Jihoop revision in `jihoop.lock`. The generated Linux installer embeds the
two Linux digests. Run it again to upgrade. It leaves previous versions
under `share/jpm/releases`. On macOS and Windows, verify the archive with
`SHA256SUMS` before extracting it.

The rabbit mark and fonts are shared with the Jihoop projects. Font licenses
are in `public/assets`. The parcel illustration is part of this project.
