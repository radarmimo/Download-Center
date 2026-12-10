# RadarMIMO Download Center

The **RadarMIMO Download Center** is the central collection of RadarMIMO academic research code and educational materials.

It preserves the original academic-resource structure:

- `MATLAB/` — research implementations and simulation code
- `Short Courses/` — course materials that remain part of this collection
- `Tutorials/` — conference and technical tutorial materials
- `Talks/` — invited talks and presentations

Standalone software applications, selected MATLAB tools, and selected courses are maintained in independent GitHub repositories. They are linked below rather than duplicated in this repository.

Website: https://radarmimo.com/

## Contents

### MATLAB research code

The `MATLAB/` folder contains research implementations and simulation code associated with radar waveform design, MIMO radar, and 4D imaging.

| Resource | Research topic |
|---|---|
| `A coordinate-descent framework to design low PSL-ISL sequences` | Low-PSL/ISL sequence design |
| `Antenna_Array_and_Waveform_Design_for_ 4DImaging_mmWave_MIMO_Radar_Sensors` | Antenna-array and waveform design for 4D imaging |
| `Beampattern_Shaping_in_4D_Imaging_Automotive_MIMO_Radars` | Automotive MIMO radar beampattern shaping |
| `Designing Interference-Immune Doppler-Tolerant Waveforms for Radar Systems` | Doppler-tolerant and interference-immune waveform design |
| `Designing Sets of Binary Sequences for MIMO Radar Systems` | Binary sequence design |
| `Evolutionary_Approaches_for_4D_Radar_Beampattern_Shaping_in_Spectrally_Dense_Environment` | Evolutionary 4D radar beampattern optimization |
| `Generalized waveform design for sidelobe reduction in MIMO radar systems` | Generalized MIMO waveform sidelobe reduction |

Each MATLAB project folder retains its original name and project-specific instructions. Consult the README/readme file inside the relevant folder for requirements, usage instructions, and publication details.

### Short courses

The `Short Courses/` folder retains the following course materials:

- **ERAD 2024 – Advanced Waveform Design and Optimization Techniques**

The following courses are maintained in independent repositories:

- [Radar Signal Processing Mastery](https://github.com/radarmimo/Radar-Signal-Processing-Mastery) — IEEE SPS 2024.
- [Radar Waveform Optimization Mastery](https://github.com/radarmimo/Radar-Waveform-Optimization-Mastery) — EuMW 2024.

### Tutorials

The `Tutorials/` folder contains materials for:

- **EUSIPCO 2022**
- **IRS 2020**
- **RadarConf 2020**

### Talks

The `Talks/` folder contains materials associated with:

- **Radar2020.ir**
- **Radar2021.ir**
- **Radar2024.ir**

## Independent software and tool repositories

These projects have their own codebases, dependencies, documentation, and release cycles:

- [TI mmWave Radar Studio](https://github.com/radarmimo/TI-mmWave-Radar-Studio) — Python application for configuring and working with TI mmWave radar sensors.
- [Radar Vital Signs](https://github.com/radarmimo/Radar-Vital-Signs) — Python-based radar vital-sign processing application.
- [USRP Spectrum Analyzer](https://github.com/radarmimo/USRP-Spectrum-Analyzer) — Qt/C++ spectrum-analyzer application based on USRP hardware.
- [SISO Waveform Optimization GUI](https://github.com/radarmimo/SISO-Waveform-Optimization-GUI) — MATLAB GUI for radar waveform optimization.

## How to use this collection

Browse the folders directly on GitHub or clone the repository:

```bash
git clone https://github.com/radarmimo/Download-Center.git
cd Download-Center
```

Open the relevant project folder and follow its README/readme instructions. Some MATLAB projects may require additional MATLAB toolboxes; consult the individual project documentation.

## Publications and attribution

When a MATLAB project is associated with a scientific publication, cite that publication when using the corresponding methods or code in academic work. Bibliographic information is provided in the project documentation. For the 4D-imaging projects, related research outputs are distinguished from the primary publication associated with the code.

Please acknowledge RadarMIMO and the credited project authors when using or redistributing materials, in accordance with the licence.

## Licence

Unless a file or component carries a separate notice expressly retained by its rights holder, the materials in this repository are provided under the **RadarMIMO Academic and Research Licence, Version 1.0**, in the root `LICENSE` file.

This is a custom licence for academic, educational, and non-commercial research use. Commercial use requires separate written permission. It is not an OSI-approved open-source licence.

## Contact

For questions about the materials or commercial licensing, visit [RadarMIMO](https://radarmimo.com/).
