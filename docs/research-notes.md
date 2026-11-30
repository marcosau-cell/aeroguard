# AEROGUARD - Research Notes

## Research 001 - NASA C-MAPSS Dataset

### Objective

Understand the NASA C-MAPSS dataset and select
an appropriate subset for the initial prototype.

### Research Findings

- The dataset contains simulated turbofan engine data.
- Four subsets are available: FD001, FD002, FD003 and FD004.
- FD001 contains 100 training engines and 100 test engines.
- FD001 has one operating condition and one fault mode.
- FD004 has six operating conditions and two fault modes.
- HPC stands for High-Pressure Compressor.
- FD001 focuses on HPC degradation.

### Technical Decision

FD001 was selected as the initial dataset because
it has fewer operating conditions and fault modes.

This reduces the initial experimental complexity
and allows a gradual learning process.

### Initial Hypothesis

Sensor measurements may contain patterns
associated with progressive engine degradation.

This hypothesis has not yet been tested.

### Limitations

- The dataset contains simulated data.
- No real aircraft are being monitored.
- No predictive models have been developed or validated.
- The project has no operational aviation validity.

### Source

NASA C-MAPSS Dataset — Original README.

### Next Research Topics

- Turbofan engine operation
- High-pressure compressor
- Engine sensors
- Operational cycles
- Dataset structure
- Data quality and validation