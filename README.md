## Installation

### Requirements

- Windows 10/11, 64-bit
- Compatible NI-DAQmx installation and supported DAQ hardware
- Required device drivers
- [Additional prerequisites, as applicable]

### Installing the Application

1. Download the latest Windows release from the [Releases page](../../releases).
2. Extract the downloaded ZIP archive.
3. Install the required NI-DAQmx runtime and device drivers.
4. Launch `SprayNozzleTestStand.exe`.
5. Verify the configured DAQ device and sensor calibration before operating the test stand.

### Development Installation

1. Install Python 3.12.
2. Clone the repository.
3. Create and activate a virtual environment.
4. Install dependencies using `pip install -r requirements.txt`.
5. Launch the application using `python main.py`.

**Safety:** Verify pressure limits, sensor calibration, and hardware configuration before operating the test stand. Do not run automated pressure control without confirming the system is safe for the configured setpoints.
