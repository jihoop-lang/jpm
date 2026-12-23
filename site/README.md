# jpm website

Run `jbuild test site` from the jpm checkout on Linux. Serve
`out/site/preview` at the root of a local static server. The preview links
to the published installer and checksums. Only the Pages workflow builds
both installer archives and publishes `out/site/dist` under `/jpm/`.

The build queries the checkout's registry in both languages with an isolated
prefix. Each Linux archive includes jpm, the registry, the pinned jbuild
from the setup action, and a private compiler and standard library built
from the Jihoop revision in `jihoop.lock`.
Only the generated install.sh contains archive digests. Run that installer
again to upgrade. It leaves previous versions under `share/jpm/releases`.

The rabbit mark and fonts are shared with the Jihoop projects. Font licenses
are in `public/assets`. The parcel illustration is part of this project.
