# Concurrency & Parallelism

Concurrent design allows programs to overlap I/O waits cleanly and distribute CPU-bound computations across multiple cores. These implementations examine synchronization correctness alongside measurable runtime trade-offs.

## Key Concepts

- High-resolution execution timing and comparative benchmarking
- Multithreading with `threading.Thread` and shared-state locking
- Thread synchronization and avoiding race conditions
- Multiprocessing, process isolation, and CPU-core parallelism
- Process pools and inter-process communication mechanisms

## Practical Focus

Measuring single-threaded versus concurrent execution across I/O and CPU workloads while keeping shared resources deterministic and race-free.

<!-- implementations:start -->
<!-- implementations:end -->

[Back to README](../README.md) · [Learning Roadmap](../ROADMAP.md) · [Engineering Progress](../PROGRESS.md)
