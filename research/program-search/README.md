# Program search for the compressed rules

A research record, not part of the decoder. A cloud AI session wrote this program to search the sample files for the compressed rules. The sources are copied from that session's report.

**Read before running.** It compiles C, generates and executes machine code in memory, starts compiled programs, and writes decoded values (not images) and work files under this folder. Run it only in a throwaway container. Nobody has rerun this copy, and it has been scanned for network and system calls but not reviewed line by line.

It needs gcc, Python 3, x86-64 Linux and 4 cores, and took about 100 minutes. Put the eleven files of [Zenodo record 23700343](https://zenodo.org/records/23700343) (`*.ORF`, CC0) in `data/zenodo/`, and raw.pixls.us ids 1993, 1995, 1997 (CC0, saved as `1993.ORF`, `1995.ORI`, `1997.ORI`) in `data/rpu/`, then:

```sh
sh run_all.sh
```

## What it reported

Rules whose values match `decoder/orf_decode.py` on 26 compressed files, 12 of them not used by the search ([record](https://github.com/radialmonster/orf-cleanroom/issues/1414#issuecomment-7979885115)).

## Limits

The AI that wrote it chose what could be searched (candidate conditions, neighbours, shapes of the carried value) and logged a memory of this format before searching. It also read the basic record of the session that asked it to continue, against its instructions. See [PROVENANCE.md](../../PROVENANCE.md). `LOG.md` is its own summary of the run.
