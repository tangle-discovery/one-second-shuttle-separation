# Local record

Initial hypotheses
Sat Dec 26 12:32:58 UTC 2026
5e2b25d3e52e9a20bb7e50634600b6555a18cb7ecbfc8fd660564d09313b90e5  source/prior.md

Interim files only. No public hash, no opening. K5 remains outstanding.
Sat Dec 26 12:49:43 UTC 2026
d5637fb5f23c29c17a31985746b19f491e09d910b64bf555be29cfeeb9fcbd76  forecasts/K1.csv
12797960c658c7ae2f622a96dba2eeffb83beb7c17d38d42ff9a9bea5d673860  forecasts/K3.csv
a03324a57e5ed3e0f7755f676685fd6de9ae23e1d1313dfd22ac5950e7a7ff48  forecasts/K4.csv

Second local record. Flight parameters added. All outcomes remain sealed. No public link or opening time on file.
Sat Dec 26 13:10:04 UTC 2026
52b4fe745a1974defa3e631599cd02165180d364d87e67cc15891ab264b9f21f  source/parameters.json
c056d05ceeec0621c48ca51542963f044171fbe34523e62495ebc9b2148daf68  source/motion.cpp
238249fdd4d4301bd62c2872b335860129e33bcee21291f2793040a102be6e92  source/path.py
e3c09a810975e9a09969d2ce36f25137eba7f82d6510ef5db9fbe2994ef7bedd  source/maps.py
2eae5cbfc774d71fdbf7c8b953cd61da96d640eaa861ac67fe2194ead460dd5b  data/ia111.csv
7c7d2284edd41a7e39db371dd2f3d099fcf9b86b3aea63e7f4b2e10355d9f399  data/ia142.csv
c61e0c49177e6cccab1348d9f859614bc8b4076278927d06a817d7d27ee17005  forecasts/K1.csv
843fb6d79a28b16afbe0e67ca593e0f8cbcf578a21a71009c6a3a24c90664757  forecasts/K3.csv
81631bc737de722e1a98f5158cb2550ae88da1bb47e6cabe169bf0a921734b6b  forecasts/K4.csv
747cad6730fb810d75216d93530d0a69df6a28bebe65853c8b5bbf5e3d2a3874  forecasts/K5.csv

## Correction on 26 December at 13:50 UTC

The entries at 13:10 identify the frozen inputs under forecasts/locked/ by basename. The copies of the four predictions under forecasts/ have their original bytes. K5 used a misread figure 4 clearance of 1.39 inches. The corrected calculation uses 1.88. The change came from a second reading of open pages. No prediction was replaced. Rebuilds now write to recalculated/ to prevent an accidental overwrite.

f237a36493989d455df713b5bb555a4e42cf8658078e8b2e914d3c1fdf43c61f  source/parameters.json
