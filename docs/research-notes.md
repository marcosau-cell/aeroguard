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

## Research 002 — Turbofan Engine Fundamentals

### Objective

Understand the main components of a turbofan
engine and their relationship with sensor data.

### Findings

- The fan moves air through the engine core
  and the bypass duct.

- The compressor increases air pressure
  before combustion.

- The combustion chamber releases energy
  by burning fuel with compressed air.

- The turbine extracts energy from hot gases
  to drive the compressors and fan.

- HPC degradation may affect multiple
  engine sensor measurements.

### Research Hypothesis

Analyzing multiple sensor variables may help
identify patterns associated with engine degradation.

This hypothesis has not yet been tested.

### Source

NASA Glenn Research Center — Turbofan Engine.

https://www.grc.nasa.gov/www/k-12/airplane/aturbf.html

### Next Steps

- Understand engine sensor measurements.
- Identify the variables in the FD001 dataset.
- Explore relationships between sensor readings.


## Research 003 — Dataset Structure and Operational Cycles

### Objective

Understand the NASA C-MAPSS FD001 dataset,
its simulation methodology, operational cycles,
and the relationship between training data,
test data, and remaining useful life.

### Dataset Characteristics

- 100 training engines.
- 100 independent test engines.
- 20,631 training records.
- 13,096 test records.
- 26 columns per record.
- 3 operational settings.
- 21 sensor measurement variables.
- One operating condition.
- One fault mode: HPC degradation.

### Operational Cycles

Each row represents a measurement snapshot
during a simulated operational cycle.

The original research describes a scenario
where one representative measurement snapshot
is collected per flight.

These cycles represent successive simulated
engine usage rather than complete flight
route simulations.

The dataset does not provide flight distances,
flight durations, or complete flight trajectories.

Therefore, operational cycles will be used
as the project's primary time unit.

### Simulation Methodology

The dataset was generated using a computational
turbofan engine simulation.

The methodology includes:

- Virtual engine modeling.
- Different initial levels of engine wear.
- Simulation of engine operating conditions.
- Progressive changes in component efficiency
  and flow parameters.
- Collection of simulated sensor measurements.
- Introduction of measurement noise.
- Simulation until a defined failure criterion.

The 21 sensor variables represent measurements,
not 21 independent physical tests.

### Training Dataset

File: train_FD001.txt

The training dataset contains complete
run-to-failure trajectories.

Each engine is monitored until it reaches
the simulated failure criterion.

These complete histories allow us to calculate
the true remaining useful life at each cycle
and prepare labeled training data.

### Test Dataset

File: test_FD001.txt

The test dataset contains incomplete engine
trajectories that end before simulated failure.

The objective is to estimate how many
operational cycles remain after the last
observed cycle.

Training and test engines are independent.

Engine identifiers are reused across the
two datasets and do not represent the same
physical or simulated engine unit.

### Remaining Useful Life (RUL)

RUL represents the number of operational
cycles remaining before a defined
end-of-life condition.

For complete training trajectories:

RUL = final cycle - current cycle

### Verified Training Example

Dataset: train_FD001.txt
Engine ID: 1

- Final cycle: 192
- Current cycle: 150
- Remaining useful life: 42 cycles

Calculation:

RUL = 192 - 150 = 42

### Verified Test Example

Dataset: test_FD001.txt
Engine ID: 1

- Last observed cycle: 31
- True remaining useful life: 112 cycles
- Implied final cycle: 143

The true RUL is provided separately in
RUL_FD001.txt.

This engine is different from engine 1
in the training dataset.

### Supervised Learning

The future machine learning model will use
sensor measurements and calculated RUL labels
from the training dataset to learn relationships
associated with engine degradation.

After training, the model will estimate
the remaining useful life of independent
test engines.

Predictions will be compared against the
true RUL values provided by NASA.

### Data Leakage Prevention

Test RUL values must be reserved for
final model evaluation.

They must not be used during model training,
feature selection, or hyperparameter tuning.

Training and validation procedures must
preserve engine-level separation and prevent
the use of unavailable future information.

### Technical Decisions

- Use operational cycles as the time unit.
- Preserve the original raw data.
- Separate training and test datasets.
- Identify engines using their dataset,
  split, and engine identifier.
- Validate data before model training.
- Prioritize lightweight analytical models.
- Evaluate predictions using measurable errors.
- Document assumptions and limitations.

### Limitations

- All engine measurements are simulated.
- No real aircraft are being monitored.
- Cycle durations and distances are unspecified.
- No predictive model has been trained yet.
- Simulated failure criteria must not be treated
  as operational aviation safety thresholds.
- Results have no operational aviation validity.

### Sources

NASA C-MAPSS Dataset:

- Original README
- train_FD001.txt
- test_FD001.txt
- RUL_FD001.txt

Saxena, A., Goebel, K., Simon, D.,
and Eklund, N. (2008).

Damage Propagation Modeling for Aircraft
Engine Run-to-Failure Simulation.

Section V — Application Scenario.

https://doi.org/10.1109/PHM.2008.4711414

### Next Steps

- Learn Python fundamentals.
- Understand variables, lists, and loops.
- Read text files programmatically.
- Explore the Pandas library.
- Assign dataset column names.
- Validate data integrity.
- Perform exploratory data analysis.
- Calculate training RUL values.
- Prepare data for machine learning.