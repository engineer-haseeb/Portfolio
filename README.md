# Abdul Haseeb Soomro

**MS Computer Science · Southwest University of Science and Technology · Expected June 2027**

I study how vehicles share limited wireless bandwidth and roadside computing capacity. One question guides my work: when a server is overloaded, which tasks should it accept, and which should run elsewhere?

I hold a bachelor's degree in Electrical Engineering from FAST-NUCES Karachi. I am seeking funded PhD opportunities starting in Fall 2027 in mobile edge computing, wireless networks and multi-agent learning.

[LinkedIn](https://www.linkedin.com/in/abdul-haseeb-soomro-ahs7/) · [Google Scholar](https://scholar.google.com/citations?user=1nBhSbAAAAAJ&hl=en) · [Paper](https://imcs.org.my/2imcs2026-50-58/) · [LA-MEC research code](https://github.com/engineer-haseeb/A-MEC-Computation-Offloading) · [Experiment](simulate.py) · [Portfolio website source](index.html)

## Research

**Master’s thesis in progress — Vehicular edge computing.** I am studying how admission control, server selection and resource allocation interact as vehicles move and workloads change. I am interested in policies that account for both communication and computation queues.

**Published work — Learning automata.** My co-author and I studied how individual users can adapt offloading decisions through probabilistic rewards and penalties.

A. H. Soomro and H. M. Younis (2026). Learning automata for dynamic multi-user computation offloading in mobile edge computing: A linear reward-penalty approach. Information Management and Computer Science, 9(2), 50–58. [Read or download the paper](https://imcs.org.my/2imcs2026-50-58/) · [BibTeX](publication.bib)

## Can a shorter queue hide lost work?

I use a small, deterministic example to illustrate why I track rejected tasks alongside backlog. Both policies see 270 tasks over 80 slots. One server processes up to four unit tasks per slot. The bounded policy admits at most enough work to reach 16 tasks **before** service.

| Admission rule | Completed | Rejected | Peak backlog | Mean backlog |
|---|---:|---:|---:|---:|
| [Accept all](unrestricted.csv) | 270 | 0 | 64 | 24.24 |
| [Cap at 16](bounded.csv) | 206 | 64 | 12 | 4.13 |

The cap lowered peak backlog from 64 to 12, but 64 tasks never entered the queue. Both queues ended empty. A useful next experiment would route rejected tasks to local processors and measure deadline misses and energy use.

This is an independent teaching example using a synthetic trace. It omits mobility, radio links and heterogeneous task sizes. It does not reproduce the paper or establish long-run queue stability.

### Reproduce the comparison

Use Python 3.9 or newer from this directory. No third-party packages are required.

```sh
python -m unittest -v
python simulate.py
```

The script regenerates the two CSV files. Open [index.html](index.html) locally to change the admission cap and service rate. The page uses the same workload and a separate JavaScript implementation.

## Methods and tools

Python, numerical simulation, learning automata, Lyapunov optimization, multi-agent reinforcement learning and graph-based learning.
