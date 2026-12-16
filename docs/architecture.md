# TachyonPulse Architecture

## Overview

TachyonPulse is a Python profiling library designed
to measure asynchronous and thread-based execution.

## Core Components

1. ProfileEvent: Stores profiling measurements.
2. Clock: Provides monotonic timing utilities.
3. EventCollector: Stores profiling events safely.
4. AsyncProfiler: Measures asynchronous execution.
5. ThreadProfiler: Measures synchronous execution.
6. Metrics: Calculates latency statistics.
7. Exporter: Exports events as JSON Lines.

## Data Flow

Application
    |
    v
Profiler
    |
    v
Event Collector
    |
    v
Metrics
    |
    v
JSONL Export